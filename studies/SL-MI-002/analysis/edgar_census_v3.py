#!/usr/bin/env python3
"""
SL-MI-002 data-blind EDGAR event census, v3 (correction 003.3a). Supersedes edgar_census_v2.py (kept unedited).

Correction vs v2:
  003.3a  EDGAR submissions-JSON acceptanceDateTime is TRUE UTC (the 'Z' is literal). v2 wrongly read it as US
          Eastern. Falsified by v2's own per-run index-header check on the first real run (0/10 match; JSON - header
          = +4h on EDT dates, +5h on EST dates). v3 converts UTC -> US Eastern with the US DST rule
          (second Sunday of March 02:00 local -> first Sunday of November 02:00 local), stdlib only, no tz database.
All v2 behaviour (MI-G08 calendar/fill/exit, MI-G10 dedup/inclusion/check) is otherwise unchanged.

Reads ONLY SEC EDGAR filing metadata. Retrieves NO market prices or outcomes. Stdlib only.
Run with `python -B` (no bytecode). See CORRECTION_003-3a_timestamp_basis.md for exact commands.
"""
import argparse, collections, datetime as dt, hashlib, json, re, sys, time, urllib.request
from pathlib import Path

sys.dont_write_bytecode = True

SEC_TICKERS = "https://www.sec.gov/files/company_tickers.json"
SUBMISSIONS = "https://data.sec.gov/submissions/CIK{cik:010d}.json"
SUB_PAGE = "https://data.sec.gov/submissions/{name}"
INDEX_HEADERS = "https://www.sec.gov/Archives/edgar/data/{cik}/{acc_nodash}/{acc}-index-headers.html"

# ---- NYSE calendar, VERIFIED range only (nyse.com/markets/hours-calendars, read 2026-11-28 UTC) ----
CAL_VERIFIED = (dt.date(2025, 11, 1), dt.date(2026, 12, 31))
HOLIDAYS = {dt.date.fromisoformat(d) for d in [
    "2025-11-27", "2025-12-25",
    "2026-01-01", "2026-01-19", "2026-02-16", "2026-04-03", "2026-05-25", "2026-06-19",
    "2026-07-03", "2026-09-07", "2026-11-26", "2026-12-25"]}
EARLY_CLOSE = {dt.date.fromisoformat(d) for d in ["2025-11-28", "2025-12-24", "2026-11-27", "2026-12-24"]}
OPEN = dt.time(9, 30)
BAR = dt.timedelta(minutes=5)

EARNINGS = {"2.02"}
OTHER_MATERIAL = {"1.01", "1.02", "1.03", "1.05", "2.01", "2.03", "2.04", "2.05", "2.06", "3.01", "3.02",
                  "3.03", "4.01", "4.02", "5.01", "5.02", "5.03"}
VOLUNTARY = {"7.01", "8.01"}
QUALIFYING = {"2.02", "5.02"}
LAG = dt.timedelta(minutes=60)
REPEAT_SESSIONS = 2          # same CIK + same qualifying item within this many sessions -> repeat candidate


class CalendarRangeError(ValueError):
    pass


def _check(d):
    if not (CAL_VERIFIED[0] <= d <= CAL_VERIFIED[1]):
        raise CalendarRangeError(f"{d} outside verified NYSE calendar range {CAL_VERIFIED}")


def is_session(d):
    _check(d)
    return d.weekday() < 5 and d not in HOLIDAYS


def close_time(d):
    return dt.time(13, 0) if d in EARLY_CLOSE else dt.time(16, 0)


def next_session(d):
    d += dt.timedelta(days=1)
    while not is_session(d):
        d += dt.timedelta(days=1)
    return d


def ceil_bar(t: dt.datetime):
    m = t.replace(second=0, microsecond=0)
    if m < t:
        m += dt.timedelta(minutes=1)
    rem = m.minute % 5
    return m + dt.timedelta(minutes=(5 - rem) % 5)


def fill_and_exit(acc_et: dt.datetime):
    """F = first regular-session bar start >= acc + 60 min, with bar start <= close - 5 min; else next open.
    X = regular close of the next trading session after F's session. Returns (F, X) naive ET datetimes."""
    t = acc_et + LAG
    d = t.date()
    if is_session(d):
        start = max(ceil_bar(t), dt.datetime.combine(d, OPEN))
        last = dt.datetime.combine(d, close_time(d)) - BAR
        if start <= last:
            F = start
        else:
            n = next_session(d); F = dt.datetime.combine(n, OPEN)
    else:
        n = next_session(d); F = dt.datetime.combine(n, OPEN)
    xd = next_session(F.date())
    return F, dt.datetime.combine(xd, close_time(xd))


def timing(acc_et: dt.datetime):
    d, t = acc_et.date(), acc_et.time()
    if not is_session(d): return "non_trading_day"
    if t < OPEN: return "pre_market"
    if t < close_time(d): return "regular"
    return "post_market"


def category(items):
    s = set(items)
    if s & EARNINGS: return "earnings"
    if s & OTHER_MATERIAL: return "other_material"
    if s & VOLUNTARY: return "voluntary_other"
    return "routine"


def _nth_sunday(year, month, n):
    d = dt.date(year, month, 1)
    d += dt.timedelta(days=(6 - d.weekday()) % 7)          # first Sunday
    return d + dt.timedelta(weeks=n - 1)


def utc_to_et(u: dt.datetime) -> dt.datetime:
    """Naive UTC -> naive US Eastern. DST from 2nd Sun Mar 07:00 UTC to 1st Sun Nov 06:00 UTC."""
    start = dt.datetime.combine(_nth_sunday(u.year, 3, 2), dt.time(7, 0))
    end = dt.datetime.combine(_nth_sunday(u.year, 11, 1), dt.time(6, 0))
    return u - dt.timedelta(hours=4 if start <= u < end else 5)


def parse_acceptance(s):
    # EDGAR submissions JSON: "2026-11-12T13:52:41.000Z" is UTC (v2 assumption falsified, correction 003.3a).
    # Converted to US Eastern; verified per run against index headers (verify_sample).
    return utc_to_et(dt.datetime.strptime(s[:19], "%Y-%m-%dT%H:%M:%S"))


def get(url, ua, retries=4):
    for a in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept-Encoding": "identity"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read()
        except Exception as e:
            print(f"  fetch failed ({a+1}/{retries}) {url}: {e}", file=sys.stderr); time.sleep(2 ** a)
    raise RuntimeError(f"could not fetch {url}")


def retrieve(cik, ua, raw_dir, start, fetch=get):
    """All filing rows for a CIK from 'recent' + older pages that reach into the window. Raw bytes saved."""
    hashes = {}
    blob = fetch(SUBMISSIONS.format(cik=cik), ua)
    fn = f"CIK{cik:010d}.json"; (raw_dir / fn).write_bytes(blob); hashes[fn] = hashlib.sha256(blob).hexdigest()
    j = json.loads(blob)
    blocks = [j["filings"]["recent"]]
    for f in j["filings"].get("files", []):
        if f.get("filingTo", "9999-12-31") >= str(start - dt.timedelta(days=7)):
            b = fetch(SUB_PAGE.format(name=f["name"]), ua)
            (raw_dir / f["name"]).write_bytes(b); hashes[f["name"]] = hashlib.sha256(b).hexdigest()
            blocks.append(json.loads(b)); time.sleep(0.15)
    rows = []
    for b in blocks:
        for i in range(len(b["form"])):
            rows.append({k: b[k][i] for k in ("form", "filingDate", "acceptanceDateTime", "accessionNumber", "items")})
    return j.get("name", ""), rows, hashes


def build(universe_ciks, ua, start, end, raw_dir, fetch=get):
    """Returns (company_events, stats). company_event = one (CIK, accession) 8-K in window by acceptance date."""
    stats = collections.Counter()
    raw_hashes, names = {}, {}
    seen_acc_global = collections.defaultdict(set)     # accession -> CIKs
    events = []
    for cik, tks in sorted(universe_ciks.items()):
        name, rows, h = retrieve(cik, ua, raw_dir, start, fetch)
        names[cik] = name; raw_hashes.update(h)
        seen_local = set()
        for r in rows:
            if r["form"] not in ("8-K", "8-K/A"):
                continue
            acc_no = r["accessionNumber"]
            if acc_no in seen_local:
                stats["duplicate_retrieval_rows_removed"] += 1; continue
            seen_local.add(acc_no)
            acc = parse_acceptance(r["acceptanceDateTime"])
            if not (start <= acc.date() <= end):
                if start <= dt.date.fromisoformat(r["filingDate"]) <= end:
                    stats["excluded_filingdate_in_but_acceptance_out"] += 1
                continue
            if r["filingDate"] != acc.date().isoformat():
                stats["filingdate_differs_from_acceptance_date"] += 1
            items = [x.strip() for x in r["items"].split(",") if x.strip()]
            if r["form"] == "8-K/A":
                stats["amendments_8KA"] += 1
                if set(items) & QUALIFYING: stats["amendments_8KA_with_qualifying_item"] += 1
                continue
            seen_acc_global[acc_no].add(cik)
            F, X = fill_and_exit(acc)
            events.append({"cik": cik, "tickers": tks, "accession": acc_no, "acceptance_et": acc.isoformat(),
                           "filing_date": r["filingDate"], "items": items, "category": category(items),
                           "qualifying": bool(set(items) & QUALIFYING), "timing": timing(acc),
                           "fill_et": F.isoformat(), "exit_et": X.isoformat(), "repeat_candidate": False})
        time.sleep(0.15)
    stats["distinct_8k_filings"] = len(seen_acc_global)
    stats["company_8k_events"] = len(events)
    stats["filings_shared_by_2plus_universe_ciks"] = sum(1 for v in seen_acc_global.values() if len(v) > 1)
    # repeated-underlying-event candidates: same CIK, shared qualifying item, within REPEAT_SESSIONS sessions
    q = sorted((e for e in events if e["qualifying"]), key=lambda e: (e["cik"], e["acceptance_et"]))
    for a, b in zip(q, q[1:]):
        if a["cik"] != b["cik"] or not (set(a["items"]) & set(b["items"]) & QUALIFYING):
            continue
        d, n = dt.date.fromisoformat(a["acceptance_et"][:10]), 0
        bd = dt.date.fromisoformat(b["acceptance_et"][:10])
        while d < bd and n <= REPEAT_SESSIONS:
            d = next_session(d); n += 1
        if n <= REPEAT_SESSIONS:
            b["repeat_candidate"] = True; stats["repeat_candidates_flagged"] += 1
    return events, stats, raw_hashes, names


def verify_sample(events, ua, k, fetch=get):
    """Compare JSON acceptance (as ET) with index-header ACCEPTANCE-DATETIME for a deterministic sample."""
    pick = sorted(events, key=lambda e: hashlib.sha256(e["accession"].encode()).hexdigest())[:k]
    res = {"checked": 0, "match": 0, "mismatch": [], "unfetchable": []}
    for e in pick:
        url = INDEX_HEADERS.format(cik=e["cik"], acc_nodash=e["accession"].replace("-", ""), acc=e["accession"])
        try:
            html = fetch(url, ua).decode("latin-1")
        except Exception as ex:
            res["unfetchable"].append({"accession": e["accession"], "error": str(ex)[:120]}); continue
        m = re.search(r"ACCEPTANCE-DATETIME>\s*(\d{14})", html)
        if not m:
            res["unfetchable"].append({"accession": e["accession"], "error": "no ACCEPTANCE-DATETIME"}); continue
        hdr = dt.datetime.strptime(m.group(1), "%Y%m%d%H%M%S").isoformat()
        res["checked"] += 1
        if hdr == e["acceptance_et"]: res["match"] += 1
        else: res["mismatch"].append({"accession": e["accession"], "json": e["acceptance_et"], "header": hdr})
        time.sleep(0.15)
    res["verdict"] = ("CONSISTENT" if res["checked"] and not res["mismatch"] else
                      "INCONSISTENT" if res["mismatch"] else "UNVERIFIED")
    return res


def summarize(name, events, stats, unmapped, ciks):
    q = [e for e in events if e["qualifying"]]
    C = lambda es, key: dict(collections.Counter(e[key] for e in es))
    by_fill = collections.Counter(e["fill_et"][:10] for e in q)
    overlap = 0
    for cik in {e["cik"] for e in q}:
        es = sorted((e for e in q if e["cik"] == cik), key=lambda e: e["fill_et"])
        overlap += sum(1 for a, b in zip(es, es[1:]) if b["fill_et"] <= a["exit_et"])
    sess = collections.Counter()
    for e in q:
        d = dt.date.fromisoformat(e["fill_et"][:10]); x = dt.date.fromisoformat(e["exit_et"][:10])
        while d <= x:
            if is_session(d): sess[d] += 1
            d += dt.timedelta(days=1)
    return {"universe": name, "distinct_ciks": len(ciks), "unmapped_tickers": unmapped,
            "share_class_collapses": {str(k): v for k, v in ciks.items() if len(v) > 1},
            "dedup_and_inclusion": dict(stats),
            "company_8k_events_by_category": C(events, "category"),
            "qualifying_company_events": len(q),
            "qualifying_by_item": {"2.02": sum("2.02" in e["items"] for e in q),
                                   "5.02": sum("5.02" in e["items"] for e in q),
                                   "both": sum({"2.02", "5.02"} <= set(e["items"]) for e in q)},
            "qualifying_by_timing": C(q, "timing"),
            "qualifying_repeat_candidates": sum(e["repeat_candidate"] for e in q),
            "fill_sessions_with_2plus_qualifying": sum(1 for v in by_fill.values() if v >= 2),
            "max_qualifying_same_fill_session": max(by_fill.values(), default=0),
            "same_company_overlapping_windows": overlap,
            "max_concurrent_open_windows_any_session": max(sess.values(), default=0)}


def main(argv=None, fetch=get):
    ap = argparse.ArgumentParser()
    ap.add_argument("--ua", required=True)
    ap.add_argument("--universe", action="append", required=True, help="name=path")
    ap.add_argument("--start", default="2025-11-28"); ap.add_argument("--end", default="2026-11-27")
    ap.add_argument("--verify-sample", type=int, default=5)
    ap.add_argument("--out", default="census_out")
    a = ap.parse_args(argv)
    start, end = dt.date.fromisoformat(a.start), dt.date.fromisoformat(a.end)
    _check(start); _check(end)
    last_needed = end
    for _ in range(4): last_needed = next_session(last_needed)        # exits beyond window must be in range
    out = Path(a.out) / dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    raw = out / "raw"; raw.mkdir(parents=True, exist_ok=True)
    tb = fetch(SEC_TICKERS, a.ua); (raw / "company_tickers.json").write_bytes(tb)
    tmap = {v["ticker"].upper(): int(v["cik_str"]) for v in json.loads(tb).values()}
    report = {"script": "edgar_census_v3.py", "acceptance_json_basis": "UTC, converted to US Eastern", "run_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
              "window_by_acceptance_date_et": [str(start), str(end)], "qualifying_rule": sorted(QUALIFYING),
              "fill_rule": "first regular 5-min bar start >= acceptance+60min and <= close-5min; else next open",
              "exit_rule": "regular close of next trading session after fill session",
              "calendar": {"source": "nyse.com/markets/hours-calendars (read 2026-11-28)", "verified_range": [str(x) for x in CAL_VERIFIED],
                           "holidays": sorted(map(str, HOLIDAYS)), "early_close_1300": sorted(map(str, EARLY_CLOSE))},
              "market_data_retrieved": False, "universes": [], "raw_sha256": {}}
    hashes_all = {"company_tickers.json": hashlib.sha256(tb).hexdigest()}
    for spec in a.universe:
        name, path = spec.split("=", 1)
        txt = Path(path).read_bytes()
        tickers = [l.split("#")[0].strip() for l in txt.decode().splitlines() if l.split("#")[0].strip()]
        ciks, unmapped = {}, []
        for t in tickers:
            k = t.upper().replace(".", "-")
            (ciks.setdefault(tmap[k], []).append(t)) if k in tmap else unmapped.append(t)
        print(f"[{name}] {len(tickers)} tickers -> {len(ciks)} CIKs ...")
        events, stats, h, _ = build(ciks, a.ua, start, end, raw, fetch)
        hashes_all.update(h)
        s = summarize(name, events, stats, unmapped, ciks)
        s["universe_file_sha256"] = hashlib.sha256(txt).hexdigest()
        s["acceptance_time_convention_check"] = verify_sample(events, a.ua, a.verify_sample, fetch)
        report["universes"].append(s)
        with open(out / f"events_{name}.csv", "w", newline="\n") as f:
            f.write("cik,tickers,accession,acceptance_et,filing_date,timing,category,qualifying,repeat_candidate,items,fill_et,exit_et\n")
            for e in sorted(events, key=lambda e: e["acceptance_et"]):
                f.write(f'{e["cik"]},{"|".join(e["tickers"])},{e["accession"]},{e["acceptance_et"]},{e["filing_date"]},'
                        f'{e["timing"]},{e["category"]},{e["qualifying"]},{e["repeat_candidate"]},{"|".join(e["items"])},'
                        f'{e["fill_et"]},{e["exit_et"]}\n')
    report["raw_sha256"] = hashes_all
    (out / "census_report.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({u["universe"]: {k: u[k] for k in ("qualifying_company_events", "qualifying_by_item",
                      "acceptance_time_convention_check")} for u in report["universes"]}, indent=2, default=str))
    print(f"\nWritten to {out}  (commit census_report.json and events_*.csv; raw/ stays local, hashed in report)")
    return out


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
SL-MI-002 data-blind EDGAR event census (Strike 003.2 §4).

Counts qualifying 8-K disclosures for one or more frozen universes over a historical window.
Uses ONLY SEC EDGAR filing metadata (data.sec.gov). Retrieves NO market prices or outcomes.

Reports per universe: events by category (earnings / other material / voluntary-other / routine),
amendments (8-K/A), same-company same-day duplicates, session timing (pre/regular/post/non-trading),
same-day clustering across companies, and overlapping decision windows under the pilot rule
(fill = first regular session at or after acceptance + 60 min; hold through the next session's close).

Stdlib only. SEC requires a descriptive User-Agent with contact email (set --ua).
Usage:
  python edgar_census.py --ua "Sentinel Labs research you@example.com" \
      --universe top20=universe_top20.txt --universe sp100=universe_sp100.txt \
      --start 2025-11-28 --end 2026-11-27 --out census_out
Universe files: one ticker per line ('#' comments allowed). Tickers map to CIKs via SEC company_tickers.json.
"""
import argparse, collections, datetime as dt, hashlib, json, sys, time, urllib.request
from pathlib import Path

SEC_TICKERS = "https://www.sec.gov/files/company_tickers.json"
SUBMISSIONS = "https://data.sec.gov/submissions/CIK{cik:010d}.json"
SUB_PAGE = "https://data.sec.gov/submissions/{name}"

# ASSUMED: NYSE full-day closures; verify against the exchange calendar before relying on session mapping.
HOLIDAYS = {dt.date.fromisoformat(d) for d in [
    "2025-01-01", "2025-01-09", "2025-01-20", "2025-02-17", "2025-04-18", "2025-05-26", "2025-06-19",
    "2025-07-04", "2025-09-01", "2025-11-27", "2025-12-25",
    "2026-01-01", "2026-01-19", "2026-02-16", "2026-04-03", "2026-05-25", "2026-06-19", "2026-07-03",
    "2026-09-07", "2026-11-26", "2026-12-25"]}

EARNINGS = {"2.02"}
OTHER_MATERIAL = {"1.01", "1.02", "1.03", "1.05", "2.01", "2.03", "2.04", "2.05", "2.06", "3.01", "3.02",
                  "3.03", "4.01", "4.02", "5.01", "5.02", "5.03"}
VOLUNTARY = {"7.01", "8.01"}
QUALIFYING = {"2.02", "5.02"}          # memo §2.1 rule; founder may widen
LAG_MIN = 60                            # pilot assessment allowance before the fill bar


def get(url, ua, retries=4):
    for a in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept-Encoding": "identity"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read()
        except Exception as e:
            print(f"  fetch failed ({a+1}/{retries}) {url}: {e}", file=sys.stderr); time.sleep(2 ** a)
    raise RuntimeError(f"could not fetch {url}")


def is_session(d): return d.weekday() < 5 and d not in HOLIDAYS


def next_session(d):
    d += dt.timedelta(days=1)
    while not is_session(d): d += dt.timedelta(days=1)
    return d


def timing(acc_et: dt.datetime):
    d, t = acc_et.date(), acc_et.time()
    if not is_session(d): return "non_trading_day"
    if t < dt.time(9, 30): return "pre_market"
    if t < dt.time(16, 0): return "regular"
    return "post_market"


def window(acc_et: dt.datetime):
    """Pilot rule: fill at first regular-session time >= acc + LAG; hold through next session's close."""
    t = acc_et + dt.timedelta(minutes=LAG_MIN)
    d = t.date()
    if is_session(d) and dt.time(9, 30) <= t.time() < dt.time(15, 55):
        fill = d
    elif is_session(d) and t.time() < dt.time(9, 30):
        fill = d
    else:
        fill = next_session(d)
    return fill, next_session(fill)


def category(items):
    s = set(items)
    if s & EARNINGS: return "earnings"
    if s & OTHER_MATERIAL: return "other_material"
    if s & VOLUNTARY: return "voluntary_other"
    return "routine"


def parse_acceptance(s):
    # EDGAR submissions JSON writes e.g. "2026-11-12T08:52:41.000Z". The values are US Eastern despite
    # the 'Z' (checked against EDGAR index headers: NVDA 0001045810-26-000082 accepted 08:52:41 ET).
    return dt.datetime.strptime(s[:19], "%Y-%m-%dT%H:%M:%S")


def filings_for(cik, ua, raw_dir, start):
    blob = get(SUBMISSIONS.format(cik=cik), ua)
    (raw_dir / f"CIK{cik:010d}.json").write_bytes(blob)
    j = json.loads(blob)
    blocks = [j["filings"]["recent"]]
    for f in j["filings"].get("files", []):          # older pages, only if they reach back into the window
        if f.get("filingTo", "9999") >= str(start):
            b = get(SUB_PAGE.format(name=f["name"]), ua); (raw_dir / f["name"]).write_bytes(b)
            blocks.append(json.loads(b)); time.sleep(0.15)
    out = []
    for b in blocks:
        n = len(b["form"])
        for i in range(n):
            out.append({k: b[k][i] for k in ("form", "filingDate", "acceptanceDateTime", "accessionNumber", "items")})
    return j.get("name", ""), out


def census(name, tickers, tmap, ua, start, end, raw_dir):
    ciks, unmapped = {}, []
    for t in tickers:
        k = t.upper().replace(".", "-")
        if k in tmap: ciks.setdefault(tmap[k], []).append(t)
        else: unmapped.append(t)
    events, amendments, per_company = [], 0, {}
    for cik, tks in sorted(ciks.items()):
        cname, fl = filings_for(cik, ua, raw_dir, start)
        n_company = 0
        for f in fl:
            if f["form"] not in ("8-K", "8-K/A"): continue
            fd = dt.date.fromisoformat(f["filingDate"])
            if not (start <= fd <= end): continue
            if f["form"] == "8-K/A": amendments += 1; continue          # amendments counted, not events
            items = [x.strip() for x in f["items"].split(",") if x.strip()]
            acc = parse_acceptance(f["acceptanceDateTime"])
            fill, exitd = window(acc)
            events.append({"cik": cik, "tickers": tks, "company": cname, "accession": f["accessionNumber"],
                           "acceptance_et": acc.isoformat(), "items": items, "category": category(items),
                           "qualifying": bool(set(items) & QUALIFYING), "timing": timing(acc),
                           "fill_session": str(fill), "exit_session": str(exitd)})
            n_company += 1
        per_company[cik] = {"tickers": tks, "company": cname, "8k_events": n_company}
        time.sleep(0.15)                                                 # stay well under SEC's 10 req/s
    return summarize(name, events, amendments, per_company, unmapped, ciks, tickers), events


def summarize(name, ev, amendments, per_company, unmapped, ciks, tickers):
    q = [e for e in ev if e["qualifying"]]
    def counts(es, key): return dict(collections.Counter(e[key] for e in es))
    same_day = collections.Counter((e["cik"], e["acceptance_et"][:10]) for e in ev)
    dup_same_day = sum(c - 1 for c in same_day.values() if c > 1)
    by_fill = collections.Counter(e["fill_session"] for e in q)
    # overlapping windows within a company: next qualifying event fills on/before previous exit
    overlap_same_co = 0
    for cik in {e["cik"] for e in q}:
        es = sorted((e for e in q if e["cik"] == cik), key=lambda e: e["acceptance_et"])
        overlap_same_co += sum(1 for a, b in zip(es, es[1:]) if b["fill_session"] <= a["exit_session"])
    # cross-company concurrency: qualifying events whose holding windows share any session
    sessions = collections.Counter()
    for e in q:
        for s in {e["fill_session"], e["exit_session"]}: sessions[s] += 1
    conc = [v for v in sessions.values()]
    return {"universe": name, "tickers_in_file": len(tickers), "distinct_ciks": len(ciks),
            "unmapped_tickers": unmapped,
            "share_class_collapses": {str(k): v for k, v in ciks.items() if len(v) > 1},
            "8k_events_total": len(ev), "8k_amendments_excluded": amendments,
            "same_company_same_day_extra_filings": dup_same_day,
            "by_category": counts(ev, "category"),
            "qualifying_events (2.02 or 5.02)": len(q),
            "qualifying_by_category": counts(q, "category"),
            "qualifying_by_item": {"2.02": sum("2.02" in e["items"] for e in q),
                                   "5.02": sum("5.02" in e["items"] for e in q),
                                   "both": sum({"2.02", "5.02"} <= set(e["items"]) for e in q)},
            "qualifying_by_timing": counts(q, "timing"),
            "qualifying_fill_sessions_with_2plus_events": sum(1 for v in by_fill.values() if v >= 2),
            "max_qualifying_events_same_fill_session": max(by_fill.values(), default=0),
            "same_company_overlapping_windows": overlap_same_co,
            "max_concurrent_qualifying_windows_any_session": max(conc, default=0),
            "companies_with_zero_8k": [v["tickers"] for v in per_company.values() if v["8k_events"] == 0]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ua", required=True, help='e.g. "Sentinel Labs research you@example.com"')
    ap.add_argument("--universe", action="append", required=True, help="name=path/to/tickers.txt")
    ap.add_argument("--start", default="2025-11-28"); ap.add_argument("--end", default="2026-11-27")
    ap.add_argument("--out", default="census_out")
    a = ap.parse_args()
    start, end = dt.date.fromisoformat(a.start), dt.date.fromisoformat(a.end)
    out = Path(a.out) / dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    raw = out / "raw"; raw.mkdir(parents=True, exist_ok=True)
    tb = get(SEC_TICKERS, a.ua); (raw / "company_tickers.json").write_bytes(tb)
    tmap = {v["ticker"].upper(): int(v["cik_str"]) for v in json.loads(tb).values()}
    report = {"run_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
              "window": [str(start), str(end)], "qualifying_rule": sorted(QUALIFYING), "lag_minutes": LAG_MIN,
              "acceptance_time_basis": "US Eastern (EDGAR JSON 'Z' suffix is not UTC)",
              "holiday_calendar": "ASSUMED, hardcoded; verify", "market_data_retrieved": False,
              "universes": []}
    for spec in a.universe:
        name, path = spec.split("=", 1)
        txt = Path(path).read_bytes()
        tickers = [l.split("#")[0].strip() for l in txt.decode().splitlines() if l.split("#")[0].strip()]
        print(f"[{name}] {len(tickers)} tickers ...")
        s, ev = census(name, tickers, tmap, a.ua, start, end, raw)
        s["universe_file_sha256"] = hashlib.sha256(txt).hexdigest()
        report["universes"].append(s)
        with open(out / f"events_{name}.csv", "w", newline="\n") as f:
            f.write("cik,tickers,accession,acceptance_et,timing,category,qualifying,items,fill_session,exit_session\n")
            for e in sorted(ev, key=lambda e: e["acceptance_et"]):
                f.write(f'{e["cik"]},{"|".join(e["tickers"])},{e["accession"]},{e["acceptance_et"]},{e["timing"]},'
                        f'{e["category"]},{e["qualifying"]},{"|".join(e["items"])},{e["fill_session"]},{e["exit_session"]}\n')
        # self-check of the acceptance-time basis, if NVDA's Nov 11 2026 8-K is in range
        for e in ev:
            if e["accession"] == "0001045810-26-000082":
                report["acceptance_tz_check"] = "PASS" if e["acceptance_et"].endswith("08:52:41") else f"FAIL {e['acceptance_et']}"
    (out / "census_report.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
    print(f"\nWritten to {out}. Raw SEC files are public-domain government data; the report contains no market data.")


if __name__ == "__main__":
    main()

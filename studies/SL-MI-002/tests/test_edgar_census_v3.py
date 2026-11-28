"""Synthetic regression tests for edgar_census_v3.py (correction 003.3a + MI-G08 calendar/fill, MI-G10 dedup/inclusion/timestamps).
Run:  python -B test_edgar_census_v2.py      (no network; no bytecode; also pytest-compatible)"""
import sys, json, tempfile, importlib.util, datetime as dt
from pathlib import Path
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("c3", HERE.parent / "analysis" / "edgar_census_v3.py")
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
c.time.sleep = lambda *_: None
D = dt.datetime
RESULTS = []


def check(name, got, want):
    ok = got == want
    RESULTS.append((("PASS" if ok else "FAIL"), name, str(got), str(want)))
    assert ok, f"{name}: got {got}, want {want}"


def F(*a): return c.fill_and_exit(D(*a))[0]
def X(*a): return c.fill_and_exit(D(*a))[1]


# ---------------- MI-G08: calendar, fill, exit ----------------
def test_g08_early_close_reported_cases():
    check("G08 Nov27-2026 12:10 -> fill Nov30 09:30", F(2026, 11, 27, 12, 10), D(2026, 11, 30, 9, 30))
    check("G08 Nov27-2026 13:05 -> fill Nov30 09:30", F(2026, 11, 27, 13, 5), D(2026, 11, 30, 9, 30))

def test_g08_last_eligible_bar_early_close():
    check("G08 early close: acc 11:55 -> last bar 12:55 same day", F(2026, 11, 27, 11, 55), D(2026, 11, 27, 12, 55))
    check("G08 early close: acc 11:55:01 -> next session", F(2026, 11, 27, 11, 55, 1), D(2026, 11, 30, 9, 30))
    check("G08 early close exit = next session (Mon) 16:00", X(2026, 11, 27, 11, 55), D(2026, 11, 30, 16, 0))

def test_g08_last_eligible_bar_normal_close():
    check("G08 normal: acc 14:55 -> bar 15:55 same day", F(2026, 11, 24, 14, 55), D(2026, 11, 24, 15, 55))
    check("G08 normal: acc 14:55:30 -> next session", F(2026, 11, 24, 14, 55, 30), D(2026, 11, 25, 9, 30))
    check("G08 normal: bar rounding 10:02 -> 11:05", F(2026, 11, 24, 10, 2), D(2026, 11, 24, 11, 5))
    check("G08 normal: exact bar 10:00 -> 11:00", F(2026, 11, 24, 10, 0), D(2026, 11, 24, 11, 0))

def test_g08_premarket_and_e02():
    check("G08 pre-market 07:00 -> 09:30 same day", F(2026, 11, 24, 7, 0), D(2026, 11, 24, 9, 30))
    check("G08 E02 08:52:41 -> 09:55", F(2026, 11, 12, 8, 52, 41), D(2026, 11, 12, 9, 55))
    check("G08 post-market 16:20 -> next 09:30", F(2026, 11, 17, 16, 20), D(2026, 11, 18, 9, 30))

def test_g08_weekend_holiday_exit():
    check("G08 Saturday -> Monday 09:30", F(2026, 11, 21, 10, 0), D(2026, 11, 23, 9, 30))
    check("G08 Thanksgiving Nov26-2026 -> Nov27 09:30", F(2026, 11, 26, 10, 0), D(2026, 11, 27, 9, 30))
    check("G08 fill Nov25 -> exit Nov27 13:00 (early close)", X(2026, 11, 25, 10, 0), D(2026, 11, 27, 13, 0))
    check("G08 Dec24-2025 12:00 -> Dec26 09:30", F(2025, 12, 24, 12, 0), D(2025, 12, 26, 9, 30))
    check("G08 Juneteenth 2026 Jun19 -> Jun22", F(2026, 6, 19, 8, 0), D(2026, 6, 22, 9, 30))

def test_g08_timing_buckets():
    check("G08 timing early-close 13:30 = post_market", c.timing(D(2026, 11, 27, 13, 30)), "post_market")
    check("G08 timing early-close 12:59 = regular", c.timing(D(2026, 11, 27, 12, 59)), "regular")
    check("G08 timing holiday = non_trading_day", c.timing(D(2026, 11, 26, 12, 0)), "non_trading_day")

def test_g08_outside_verified_range_raises():
    try:
        c.fill_and_exit(D(2025, 7, 2, 12, 0)); got = "no error"
    except c.CalendarRangeError:
        got = "CalendarRangeError"
    check("G08 date outside verified calendar raises", got, "CalendarRangeError")


# ---------------- MI-G10: dedup, inclusion, timestamps ----------------
def sub(rows, files=()):
    keys = ["form", "filingDate", "acceptanceDateTime", "accessionNumber", "items"]
    return {"name": "X", "filings": {"recent": {k: [r[i] for r in rows] for i, k in enumerate(keys)},
                                     "files": [{"name": f, "filingTo": "2026-01-31"} for f in files]}}

A = sub([["8-K", "2026-11-12", "2026-11-12T13:52:41.000Z", "0001045810-26-000082", "5.02,9.01"],
         ["8-K", "2026-11-13", "2026-11-13T14:00:00.000Z", "acc-repeat", "5.02"],          # repeat candidate
         ["8-K", "2026-11-30", "2026-11-27T23:00:00.000Z", "acc-late-file", "2.02"],       # filed next bus. day
         ["8-K", "2025-11-28", "2025-11-26T23:00:00.000Z", "acc-before", "2.02"],          # filingDate in, acc out
         ["8-K/A", "2026-11-20", "2026-11-20T15:00:00.000Z", "acc-amend", "5.02"],
         ["8-K", "2026-11-18", "2026-11-18T15:00:00.000Z", "acc-shared", "8.01"]],
        files=["CIK0000000001-submissions-001.json"])
A_OLD = {"form": ["8-K"], "filingDate": ["2026-11-12"], "acceptanceDateTime": ["2026-11-12T13:52:41.000Z"],
         "accessionNumber": ["0001045810-26-000082"], "items": ["5.02,9.01"]}          # duplicate retrieval
B = sub([["8-K", "2026-11-18", "2026-11-18T15:00:00.000Z", "acc-shared", "8.01"]])     # same filing, 2nd CIK
HDR = {"0001045810-26-000082": "20261112085241", "acc-repeat": "20261113090000", "acc-late-file": "20261127180000",
       "acc-shared": "20261118100000"}


def fake_fetch_factory(mismatch=None):
    def f(url, ua, retries=4):
        if "company_tickers" in url:
            return json.dumps({"0": {"cik_str": 1, "ticker": "AAA"}, "1": {"cik_str": 2, "ticker": "BBB"}}).encode()
        if "submissions-001" in url: return json.dumps(A_OLD).encode()
        if "CIK0000000001.json" in url: return json.dumps(A).encode()
        if "CIK0000000002.json" in url: return json.dumps(B).encode()
        if "index-headers" in url:
            acc = url.rsplit("/", 1)[1].replace("-index-headers.html", "")
            v = (mismatch or {}).get(acc, HDR.get(acc))
            if v is None: raise RuntimeError("404")
            return f"<ACCEPTANCE-DATETIME>{v}\n".encode()
        raise RuntimeError(url)
    return f


def run(mismatch=None):
    tmp = Path(tempfile.mkdtemp()); u = tmp / "u.txt"; u.write_text("AAA\nBBB\n")
    out = c.main(["--ua", "t t@t", "--universe", f"u={u}", "--out", str(tmp / "o"), "--verify-sample", "10"],
                 fetch=fake_fetch_factory(mismatch))
    return json.loads((out / "census_report.json").read_text())["universes"][0]

def test_g10_dedup_and_inclusion():
    u = run(); s = u["dedup_and_inclusion"]
    check("G10 duplicate retrieval row removed", s.get("duplicate_retrieval_rows_removed"), 1)
    check("G10 distinct 8-K filings (shared counted once)", s.get("distinct_8k_filings"), 4)
    check("G10 company 8-K events (shared counted per CIK)", s.get("company_8k_events"), 5)
    check("G10 shared filing across 2 CIKs", s.get("filings_shared_by_2plus_universe_ciks"), 1)
    check("G10 8-K/A excluded as amendment", s.get("amendments_8KA"), 1)
    check("G10 8-K/A with qualifying item counted", s.get("amendments_8KA_with_qualifying_item"), 1)
    check("G10 inclusion by acceptance date: late-filed included", s.get("filingdate_differs_from_acceptance_date"), 1)
    check("G10 filingDate in but acceptance out -> excluded", s.get("excluded_filingdate_in_but_acceptance_out"), 1)
    check("G10 repeat-underlying-event candidate flagged", u["qualifying_repeat_candidates"], 1)
    check("G10 qualifying events", u["qualifying_company_events"], 3)

def test_g10_timestamp_convention_consistent():
    v = run()["acceptance_time_convention_check"]
    check("G10 timestamp check verdict", v["verdict"], "CONSISTENT")
    check("G10 timestamp check count", (v["checked"], v["match"]), (5, 5))

def test_g10_timestamp_convention_mismatch_reported():
    v = run(mismatch={"acc-repeat": "20261113140000"})["acceptance_time_convention_check"]
    check("G10 mismatch -> INCONSISTENT", v["verdict"], "INCONSISTENT")
    check("G10 mismatch listed", [m["accession"] for m in v["mismatch"]], ["acc-repeat"])



# ---------------- 003.3a: UTC -> ET conversion, real vectors from the first live run ----------------
REAL = [  # (JSON acceptanceDateTime as served by SEC, ACCEPTANCE-DATETIME from index headers), run 2026-11-28T04:30Z
    ("0001403161-26-000121", "2026-09-23T20:06:31.000Z", "2026-09-23T16:06:31"),
    ("0001652044-26-000066", "2026-07-22T20:01:36.000Z", "2026-07-22T16:01:36"),
    ("0000723125-25-000044", "2025-12-17T21:03:26.000Z", "2025-12-17T16:03:26"),
    ("0001730168-26-000039", "2026-04-21T20:37:02.000Z", "2026-04-21T16:37:02"),
    ("0000104169-26-000095", "2026-05-21T10:59:53.000Z", "2026-05-21T06:59:53"),
    ("0001104659-26-067509", "2026-05-28T20:15:25.000Z", "2026-05-28T16:15:25"),
    ("0001104659-26-098904", "2026-08-20T10:00:40.000Z", "2026-08-20T06:00:40"),
    ("0000064803-26-000097", "2026-08-05T10:32:06.000Z", "2026-08-05T06:32:06"),
    ("0001104659-26-127163", "2026-11-13T21:48:24.000Z", "2026-11-13T16:48:24"),
    ("0001193125-26-033730", "2026-02-02T21:23:46.000Z", "2026-02-02T16:23:46"),
]

def test_c3a_real_vectors_match_index_headers():
    for acc, js, hdr in REAL:
        check(f"C3a real vector {acc}", c.parse_acceptance(js).isoformat(), hdr)

def test_c3a_dst_boundaries():
    p = lambda s: c.parse_acceptance(s).isoformat()
    check("C3a 2026-03-08 06:59Z -> 01:59 EST", p("2026-03-08T06:59:59.000Z"), "2026-03-08T01:59:59")
    check("C3a 2026-03-08 07:00Z -> 03:00 EDT", p("2026-03-08T07:00:00.000Z"), "2026-03-08T03:00:00")
    check("C3a 2026-11-01 05:59Z -> 01:59 EDT", p("2026-11-01T05:59:59.000Z"), "2026-11-01T01:59:59")
    check("C3a 2026-11-01 06:00Z -> 01:00 EST", p("2026-11-01T06:00:00.000Z"), "2026-11-01T01:00:00")
    check("C3a E02 NVDA 13:52:41Z -> 08:52:41 ET", p("2026-11-12T13:52:41.000Z"), "2026-11-12T08:52:41")
    check("C3a evening UTC rolls ET date back", p("2026-11-28T01:30:00.000Z"), "2026-11-27T20:30:00")

if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for t in tests: t()
    lines = [f"{r[0]}  {r[1]}" for r in RESULTS]
    summary = f"{sum(r[0]=='PASS' for r in RESULTS)}/{len(RESULTS)} checks passed across {len(tests)} tests"
    print("\n".join(lines) + "\n" + summary)

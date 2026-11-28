# Correction 003.3a: EDGAR JSON acceptance timestamps are UTC

**Author:** Claude | **Date:** 2026-11-27 ET | **Activation:** NONE
**Originals preserved, unedited:** `edgar_census.py`, `edgar_census_v2.py`, `tests/test_edgar_census_v2.py`, `AMENDMENT_003-2.md`, `AMENDMENT_003-3.md`.

## 1. What was falsified [OBS]

The first live census run (edgar_census_v2.py, founder's machine, output stamped 20261128T043030Z) failed its own timestamp-convention check in **both** universes: **0 of 10 sampled accessions matched** the EDGAR index-header `ACCEPTANCE-DATETIME`.

| Accession | JSON (as served) | Index header (ET) | JSON − header |
|---|---|---|---|
| 0001403161-26-000121 | 2026-09-23 20:06:31 | 16:06:31 | +4 h (EDT) |
| 0001652044-26-000066 | 2026-07-22 20:01:36 | 16:01:36 | +4 h |
| 0000723125-25-000044 | 2025-12-17 21:03:26 | 16:03:26 | **+5 h (EST)** |
| 0001730168-26-000039 | 2026-04-21 20:37:02 | 16:37:02 | +4 h |
| 0000104169-26-000095 | 2026-05-21 10:59:53 | 06:59:53 | +4 h |
| 0001104659-26-067509 | 2026-05-28 20:15:25 | 16:15:25 | +4 h |
| 0001104659-26-098904 | 2026-08-20 10:00:40 | 06:00:40 | +4 h |
| 0000064803-26-000097 | 2026-08-05 10:32:06 | 06:32:06 | +4 h |
| 0001104659-26-127163 | 2026-11-13 21:48:24 | 16:48:24 | **+5 h** |
| 0001193125-26-033730 | 2026-02-02 21:23:46 | 16:23:46 | **+5 h** |

The offset is exactly the US Eastern UTC offset on each date. **Conclusion [DER]: the "Z" in submissions-JSON `acceptanceDateTime` is literal UTC.** v1 and v2 read it as Eastern time, which was wrong.

## 2. Prior claims this corrects

- `AMENDMENT_003-2.md` §3.1 labelled "EDGAR JSON reports it in US Eastern despite a 'Z' suffix" as **[OBS]**. **That label was wrong.** The JSON value had never been observed; only the index-header value had (Strike 002). The claim was an unverified inference, and it is false.
- The parsing comments in `edgar_census.py` and `edgar_census_v2.py` repeat the same false claim. Those files stay unedited as originals.
- **Unaffected:** Strike 002 / C001 EDGAR times (E02 08:52:41 ET, E06 08:57:54 ET) were read from **index headers**, and they stand.

**Why the offline tests missed it [DER]:** the mocked SEC responses encoded the same wrong assumption, so test and code agreed with each other. Only the independent oracle, the real index headers fetched at run time, could expose it. This is the CI-005 pattern: self-consistency is not correctness. The per-run check was added in Strike 003.3 for exactly this purpose, and it worked.

## 3. Disposition of live run 1 (v2, 20261128T043030Z)

- **INVALID** for every timing-derived statistic: timing buckets, fill and exit sessions, same-session clustering, overlap, concurrency. For example, the 06:59 ET pre-market filing above was classed as regular session.
- Window inclusion is also wrong for filings accepted between 19:00 and 24:00 ET (EDT 20:00) on the window's boundary dates.
- **Its counts are not to be used** (Amendment 003.3 §6 stop rule). It is retained locally as a failed-run record.
- The run used a placeholder User-Agent. A paste error had appended the founder's contact address to `--out`, so the local output folder is named after that address. **That folder name must not be committed.**

## 4. Fix: `analysis/edgar_census_v3.py`

- Parses JSON acceptance as UTC and converts it to US Eastern with the US DST rule: second Sunday of March, 07:00 UTC, to first Sunday of November, 06:00 UTC. Stdlib only; no tz database needed on Windows.
- Everything below the parsing function is byte-identical to v2 apart from the report's version label.
- The per-run index-header check is kept.
- **Regression:** `tests/test_edgar_census_v3.py`, **51/51 checks pass across 12 tests** [COMP]:
  - the 35 v2 checks, with fixtures re-expressed in UTC;
  - **the 10 real vectors above**;
  - 4 DST-boundary checks;
  - the E02 vector;
  - evening-UTC date roll-back.

## 5. Re-run commands (PowerShell, from `studies\SL-MI-002`)

1. Rename the run-1 output folder (the one starting `census` and ending in the contact address) to `census_run1_v2_INVALID_local`. Keep it local and never commit it.
2. Run the tests, then the census as **one line**, with the contact set through an environment variable so it is never pasted into the command:

```powershell
$env:SEC_UA = "Sentinel Labs research <your contact email>"   # set once per window
python -B tests\test_edgar_census_v3.py                       # expect 51/51
python -B analysis\edgar_census_v3.py --ua "$env:SEC_UA" --universe top20=universes\DRAFT_universe_top20.txt --universe sp100=universes\DRAFT_universe_sp100.txt --start 2025-11-28 --end 2026-11-27 --verify-sample 5 --out census
```

Accept the run only if both universes report `"verdict": "CONSISTENT"`. Send `census_report.json` for review before committing.

# SL-MI-002 Amendment 003.3: bounded closure and empirical readiness

**Dispatch:** SITF Strike 003.3 | **Author:** Claude | **Date:** 2026-11-27 ET | **Activation:** NONE

**Originals preserved, unedited:** `edgar_census.py`, `PROSPECTIVE_RECORD_TEMPLATE_v2.json` (PIR-2), `AMENDMENT_003-2.md`. Corrections live only in the files listed here. Comparator design is not reopened.

## 1. Finding disposition

| Finding | Status | Where |
|---|---|---|
| MI-G01 circular commitment timing | **Corrected.** The deadline (= F) is computed from EDGAR acceptance alone, in the event-clock artifact, before any intelligence exists. Push evidence moves to a separate later artifact. | `templates_pir3/1_EVENT_CLOCK.json`, `3_COMMITMENT_EVIDENCE.json` |
| MI-G02 identical baseline | Closed at design level (003.2) | — |
| MI-G03 probability mappings | Closed at design level (003.2) | — |
| MI-G04 power for paired Brier differentials | Target withdrawn (003.2 §3.5). **Confirmatory-only, deferred** (§5) | — |
| MI-G05 abstention / missed / missing / unavailable | **Corrected.** Mutually exclusive dispositions with M-only fallback | §4 |
| MI-G06 dedup vs repeats vs overlap vs dependence | Census part **corrected** (MI-G10); inference part **deferred** (§5) | `edgar_census_v2.py` |
| MI-G07 mutually exclusive verdicts | **Deferred** (§5), with one known defect named | — |
| MI-G08 early closes, 15:55 boundary | **Corrected and regression-tested.** v1 defect reproduced | `edgar_census_v2.py`, `tests/` |
| MI-G09 PIR-2 holds evidence that can't exist at commitment | **Corrected.** Four immutable, hash-linked artifacts | `templates_pir3/` |
| MI-G10 accession dedup, inclusion date, timestamp convention | **Corrected and regression-tested** | `edgar_census_v2.py`, `tests/` |
| MI-G11 lifecycle ≠ timely forecast; one-event placebo | **Corrected.** Two separate verdicts; placebo not computed for MI-M0 | §4 |
| Housekeeping: `__pycache__/*.pyc` committed in f998138 | **Removed** from the index; `.gitignore` added | `.gitignore` |

## 2. Corrected census script (`analysis/edgar_census_v2.py`)

**Calendar (MI-G08).**
- The NYSE calendar was read from nyse.com/markets/hours-calendars on 2026-11-28. Its verified range is **2025-11-01 → 2026-12-31**.
- Holidays: 2025-11-27, 2025-12-25, and the ten 2026 holidays.
- **Early closes at 13:00 ET:** 2025-11-28, 2025-12-24, 2026-11-27, 2026-12-24.
- Any date outside the verified range **raises an error** instead of guessing.

**Fill and exit (MI-G08).**
- F is the first regular-session 5-minute bar **starting** at or after acceptance + 60 min, while that start is ≤ close − 5 min. The last eligible bar is 15:55 on a normal day and 12:55 on an early-close day. Otherwise F is the next session's 09:30.
- X is the close of the next session after F's session, at 13:00 on early-close days.
- This now matches the written rule.

**Dedup and inclusion (MI-G10).**
- **Duplicate retrieval** (the same accession on two submissions pages) is removed and counted.
- **Shared filings:** one accession under two or more universe CIKs is counted once as a *filing* and once per company as a *company event*.
- **Repeated-underlying-event candidates** are flagged, not merged: the same CIK and the same qualifying item within 2 sessions.
- 8-K/A amendments are counted separately and excluded from events.
- **Inclusion uses the acceptance date (ET)**, not the filing date. Filings whose filing date differs from the acceptance date are counted; so are filings excluded because their filing date falls in the window but their acceptance does not.
- **Timestamp convention verified per run:** JSON acceptance (read as ET) is compared with `ACCEPTANCE-DATETIME` in the index headers for a deterministic sample (default 5 per universe). The run reports CONSISTENT / INCONSISTENT / UNVERIFIED and lists any mismatches.

**Data blindness:** SEC metadata only, `market_data_retrieved: false`. Raw SEC files stay local and are hashed in the report.

## 3. Synthetic regression results (`tests/REGRESSION_RESULTS_003-3.txt`)

- **35/35 checks pass across 10 tests.** [COMP] Run with `python -B`, no network.
- Coverage: the two reported early-close cases; the last eligible bar ±1 second, both early and normal close; bar rounding; pre-market (including E02's 08:52:41 → 09:55); post-market; weekend; Thanksgiving; the Dec 24 / 25 2025 pair; Juneteenth; exit onto an early-close day; timing buckets on an early-close day; out-of-range rejection; every dedup and inclusion counter; timestamp-check pass and mismatch paths.
- **v1 defect confirmed.** v1 maps 12:10 and 13:05 on 2026-11-27 to Nov 27 (correct: Nov 30). It maps 14:55 on 2026-11-24 to Nov 25: the 15:55 bar is wrongly excluded (correct: Nov 24 at 15:55).

## 4. MI-M0 disposition rules (MI-G05, MI-G11)

Assign exactly one disposition, taking the **first rule that applies, in order**:

| # | Disposition | Condition | Scoring consequence |
|---|---|---|---|
| 1 | VOID_PROCESS_FAILURE | Any artifact changed after push, a hash-link mismatch, or a clock not derived mechanically | Nothing scored |
| 2 | INELIGIBLE | Event fails the frozen rule | Nothing scored |
| 3 | UNSCORABLE_MARKET_DATA | M's inputs (bars before F) or the F→X outcome bars are unavailable | Nothing scored; recorded |
| 4 | M_ONLY_NOT_ASSESSED | No intelligence commitment exists | M scored; M+I := M |
| 5 | M_ONLY_LATE | Commitment pushed **at or after F**, or server-side push evidence unavailable | M scored; M+I := M; the late intelligence is kept, **descriptive only, never scored as a forecast** |
| 6 | TIMELY_INACTIVE | Pushed before F, and abstain = true or confidence < 0.60 | M+I := M; I's probability scored descriptively |
| 7 | TIMELY_ACTIVE | Pushed before F, not abstaining, confidence ≥ 0.60 | M+I := I |

The table separates deliberate abstention (6), missed deadline (5), missing assessment (4) and unavailable market data (3).

**Two separate verdicts, never merged:**
- **Lifecycle complete:** artifacts 1, 2 (if any), 3 (if 2 exists) and 4 exist, hash-linked, with disposition 4–7.
- **Timely prospective forecast:** disposition 6 or 7 only.

A missed deadline therefore gives *lifecycle complete = yes, timely forecast = no*. That is a retained feasibility outcome, not a successful forecast.

**Placebo:** not computed for MI-M0. One event has no inferential value. The M+P code path may be smoke-tested only on synthetic data, and the smoke test is not reported as a result.

**What MI-M0 cannot establish:** paired-loss variance, activation fraction or event dependence. Those need many events (§5).

## 5. Remaining confirmatory-only findings (deferred; they don't block the census or MI-M0)

- **MI-G04:** power from the empirical paired-Brier-differential variance, activation fraction and event dependence. This needs many events; MI-M0 contributes nothing to it.
- **MI-G06 (inference part):** how dependence enters inference, e.g. date clustering and overlapping windows. The census now reports the inputs: same-session fills, same-company overlaps, maximum concurrent windows.
- **MI-G07:** mutually exclusive verdict definitions. **Known defect in METHODOLOGY_MEMO §6:** a CI can lie inside ±0.010 *and* exclude 0, so "equivalence" and "improvement" can both fire. A mutually exclusive verdict scheme must replace it before any confirmatory run. Not fixed here (deferred per dispatch).

## 6. Exact commands (after Founder authorization; not on the experiment machine)

PowerShell, from a clone of `Sentinel_SITF` with patches 0001–0004 applied:

```powershell
git am 0001-*.patch 0002-*.patch 0003-*.patch 0004-*.patch    # skip any already applied
cd studies\SL-MI-002
python -B tests\test_edgar_census_v2.py                         # expect: 35/35 checks passed
python -B analysis\edgar_census_v2.py `
  --ua "Sentinel Labs research <your email>" `
  --universe top20=universes\DRAFT_universe_top20.txt `
  --universe sp100=universes\DRAFT_universe_sp100.txt `
  --start 2025-11-28 --end 2026-11-27 --verify-sample 5 `
  --out census
git add census\*\census_report.json census\*\events_*.csv
git commit -m "SL-MI-002: EDGAR census run (data-blind)"
```

- Python 3.10+, stdlib only, no installs. Run time is a few minutes.
- `census\*\raw\` stays local through `.gitignore`; its hashes are in the report.
- If the timestamp check says **INCONSISTENT**, stop and send the mismatch list before using the counts.
- The window end is limited by the verified calendar: exits must fall on or before 2026-12-31.

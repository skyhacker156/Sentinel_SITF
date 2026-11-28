# SL-MI-002 Amendment 003.2: reconciliation, comparators, census, MI-M0

**Dispatch:** SITF Strike 003.2 | **Author:** Claude | **Date:** 2026-11-27 ET | **Activation:** NONE
**Amends** `METHODOLOGY_MEMO.md` (commit 1db7345):
- **§2.3** comparators: replaced by §3 below.
- **§3** costs: the extended-hours tier is dropped for the pilot.
- **§6** sample target: withdrawn, see §3.5.

Nothing else in the memo is reopened.
Labels: [OBS] [COMP] [DER] [ASM] [COND] [UNV], as in the memo.

---

## 1. Reconciliation of MI-G01 – MI-G07: **BLOCKED**

The seven Strike 003.1 findings were **not supplied to Claude** in this conversation. A search of past chats did not find them. I have therefore reconciled nothing against them. I won't infer their content from Strike 003.2's wording, since that would fabricate a reconciliation.
**Needed:** the Strike 003.1 text, or GPT's MI-G01–G07 list. Additions A–D of Strike 003.2 are addressed below on their own terms.

Gemini's independent findings are also outstanding (per the dispatch). The design below is still a single-model proposal.

---

## 2. Amended prospective record template

Template: `PROSPECTIVE_RECORD_TEMPLATE_v2.json` (schema `SITF-PIR-2`; supersedes PIR-1, which stays in the repo unedited). Changes:

| Change | Reason |
|---|---|
| New `awareness` block (event fact, time, filing items) separate from `content` (the filing text and the interpretation) | Addition A: awareness and content are different information sets |
| `market_only_at_same_clock`: M's inputs and p_M captured at the same fill opportunity F | Addition A: M gets the identical event clock |
| `deadline` block: F, deadline rule, actual commit time, `met` flag | Predetermined deadline (MI-M0) |
| `status`: ASSESSED / MISSED_DEADLINE / DATA_UNAVAILABLE / NOT_ASSESSED, plus reason | Misses and failures recorded explicitly |
| `probability_up` stored alongside lean and confidence | Removes mapping ambiguity at scoring |
| `pilot_flag: "MI-M0 - EXCLUDED FROM CONFIRMATORY INFERENCE"` | Strike 003.2 §5 |
| Placebo fields **not** in the record | M+P is computed at scoring time from committed records, never authored |

---

## 3. Comparator and probability-mapping definitions

### 3.1 Shared event clock and decision mechanics (Addition C; pilot)
- **t_disc:** EDGAR acceptance time. [OBS: EDGAR JSON reports it in US Eastern despite a "Z" suffix; checked against the index header for NVDA 0001045810-26-000082]
- **Fill opportunity F:** the open of the first **regular-session** 5-minute bar starting at or after t_disc + 60 min. If that time is after 15:55 ET or on a non-trading day, F is the open of the next session.
- **Exit X:** the regular-session close of the next trading session after F's session.
- **Identical for every comparator:** one opportunity per event (at F), long or flat, hold to X, fill at the bar open, **5 bp per side**, no extended-hours fills. Extended-hours bars may be used as **inputs** only where acquired and licence-permitted.
- **Outcome:** y = 1[AR(F→X) > 0], AR = r − β·r_SPY, with β from 60 prior daily sessions.

### 3.2 Information sets (Addition A)

| Comparator | Market bars completed before F | Awareness (that a filing occurred, when, which items) | Content (filing text, its interpretation) |
|---|---|---|---|
| **M** | ✓ | ✓ | ✗ |
| **I** | ✗ | ✓ | ✓ |
| **M+I** | ✓ | ✓ | ✓ |
| **M+P** | ✓ | ✓ | permuted (another event's I output) |

Awareness is given to M, so **any value from merely noticing an event is credited to the baseline, not to intelligence.** [DER] The M+I − M difference can then arise only from content.

### 3.3 Probability mappings
- **M (market-only, trend + initial reaction):**
  - Cell variables: s = 1[SMA20 > SMA50] on 5-minute bars completed before F; ρ = sign of AR from the last regular close before t_disc to the last bar completed before F (0 if no bars, i.e. no extended-hours data for a pre-market filing); k = event category (earnings / 5.02).
  - p_M = (u + 10)/(n + 20) per (s, ρ, k) cell, where u = number of positive outcomes and n = events in the cell. This is Beta(10,10) shrinkage toward 0.5, which tempers small cells.
  - Estimated **once** on a historical calibration set (census-window events), then frozen by hash.
  - [COND] Calibration needs market outcomes. It is a **separate, later step** from the data-blind census. M uses no language model, so it carries no LLM contamination risk. [DER]
  - **Pilot fallback:** p_M = 0.5 in every cell, flagged `UNCALIBRATED`.
- **I (intelligence-only):** the record gives a forced lean ℓ ∈ {+1, −1}, a confidence q ∈ [0.50, 0.99] and an abstain flag; p_I = q if ℓ = +1, else 1 − q. **Active** iff not abstaining and q ≥ 0.60.
- **M+I (nested):** p_{M+I} = p_I when I is active, otherwise p_M. On inactive events M+I ≡ M exactly, so the M+I − M difference is confined to I's activations. [DER] Log-odds pooling (logit p_M + logit p_I) is set aside as DORMANT. It assumes M and I carry conditionally independent evidence, which redundancy would violate.
- **M+P (content-shuffled placebo, diagnostic):** identical to M+I except that each active event's (ℓ, q) is replaced by that of another **active** event.
  - Permutation within strata of category × disclosure timing (pre-market / regular / post-market or non-trading). **The activation set and activation times are preserved.**
  - 10,000 permutations. Positions, turnover (entries and exits) and costs are **recomputed in each permutation.**
  - Exchangeability assumption [ASM]: under H0, I's outputs are exchangeable across active events within a stratum. Stratification protects against base-rate differences between event types and timings. It fails if I's confidence tracks volatility within a stratum; that is checked descriptively by correlating q with pre-event σ.
- **Decisions:** for M, I, M+I and M+P, long iff p ≥ 0.60, else flat. **D:** long F→X. **E:** flat.

### 3.4 Measurement hierarchy (Addition D)
1. **Primary (predictive):** Δ = mean over all admissible events of [BS(p_M) − BS(p_{M+I})]. Inactive events contribute exactly 0.
2. **Diagnostic:** the position of the observed Δ in M+P's permutation distribution (the content effect vs the activation effect). Not yet a hypothesis test.
3. **Descriptive (economic):** mean net hypothetical return of M+I − M, and against D and E, after costs. **Labelled HYPOTHETICAL**: no realised P&L, losses avoided or unexecuted gains.

Predictive improvement is **not** taken as economic advantage. The two are reported separately.

### 3.5 Correction to my earlier sample-size claim
The memo's "n ≈ 194" was a **hit-rate** calculation. It is not endpoint-specific to Δ, so under Strike 003.2 §6 it is **withdrawn as a target.** [DER] Because Δ is non-zero only on active events, the real requirement is n_total ≈ n_active,req / a, where:
- a is the activation fraction;
- n_active,req depends on the variance of per-event Brier differentials.

Neither a nor that variance is known. a comes from the pilot (and later records); the event rate comes from the census. **No confirmatory target is set until both exist.**

---

## 4. Data-blind census procedure

- **Script:** `analysis/edgar_census.py` (stdlib only). It reads **only** SEC EDGAR filing metadata (data.sec.gov). It retrieves **no prices and no outcomes**, and the report states `market_data_retrieved: false`.
- **Universes (drafts, not frozen):**
  - `universes/DRAFT_universe_top20.txt`: 20 names transcribed from companiesmarketcap.com, which shows no as-of date. It includes SPCX and ANT, recent listings whose SEC ticker mapping is unverified.
  - `universes/DRAFT_universe_sp100.txt`: 101 lines transcribed from Wikipedia, data "as of September 21, 2026", so it may be stale. Both Alphabet classes collapse to one CIK.
- **Window:** trailing 12 months, 2025-11-28 → 2026-11-27 (parameter).
- **What it reports per universe:**
  - 8-K counts by category: earnings (2.02) / other material (1.x, 2.01, 2.03–2.06, 3.x, 4.x, 5.01–5.03) / voluntary (7.01, 8.01) / routine.
  - Qualifying events (2.02 or 5.02) by item and by disclosure timing.
  - 8-K/A amendments (excluded from events, counted).
  - Same-company same-day extra filings.
  - Sessions with 2+ qualifying fills, and the maximum per session.
  - Same-company overlapping windows.
  - Maximum concurrent qualifying windows in any session.
  - Unmapped tickers and share-class collapses.
- **Outputs:** `census_report.json`, `events_<universe>.csv`, and the raw SEC JSON. That is public-domain government data, so it is safe to commit.
- **Self-check:** confirms the Eastern-time basis using NVDA's Nov 12 2026 8-K (08:52:41).
- **Assumption:** the NYSE holiday list for 2025–2026 is hardcoded [ASM]; verify before relying on session mapping.
- **Tested** offline against simulated SEC responses: amendments, duplicates, share-class collapse, unmapped tickers, the timing buckets, and window-overlap and holiday roll-forward cases. All pass. [COMP]

**Result: NOT EXECUTED REMOTELY.**
- Claude's shell cannot reach data.sec.gov.
- The web reader loaded NVDA's submissions JSON but could not align its parallel arrays reliably, and it truncated the file at 100k characters.
- Model-transcribed counts would not be admissible.

**Run on any non-experiment machine:**
```
python edgar_census.py --ua "Sentinel Labs research <your email>" --universe top20=universes/DRAFT_universe_top20.txt --universe sp100=universes/DRAFT_universe_sp100.txt
```
Run time is a few minutes (about 120 SEC requests, paced under SEC's 10 requests per second).

---

## 5. MI-M0 feasibility acceptance criteria

MI-M0 = the **first qualifying filing** (2.02 or 5.02) by a frozen-universe company accepted after the founder's authorization timestamp. **Excluded from confirmatory inference.** Each criterion is PASS / FAIL / NOT-APPLICABLE-with-reason. Every outcome, including failure, is recorded and committed.

| # | Criterion | PASS means |
|---|---|---|
| M0-1 | Mechanical eligibility | The event is identified by the rule from EDGAR metadata alone, with its accession number and acceptance time recorded; no discretion in selection |
| M0-2 | Contemporaneous receipt | The filing text is fetched before F; the receipt time is logged in UTC; SHA-256 of the fetched text recorded |
| M0-3 | Predetermined deadline | The record is pushed to the public repo **before F**; GitHub's server push time is ≤ F. Missing it is still a valid outcome, logged as MISSED_DEADLINE, and the remaining steps proceed |
| M0-4 | Immutable commitment | The record's hash matches at scoring time; no edits in the git history; OpenTimestamps proof submitted (upgrade status recorded) |
| M0-5 | Reproducible market-only comparator | p_M and M's decision recomputed from frozen inputs by a script that does not import interpretation code; two independent runs give byte-identical output |
| M0-6 | Outcome acquisition and scoring | Bars for F→X acquired with a manifest (provider, hash, coverage); y, Brier scores for M and M+I, and positions for all comparators computed; the M+P step demonstrated (with n = 1 it can only show that the plumbing works) |
| M0-7 | Failures recorded | Every miss, error, unavailable item and deviation is listed in `outcomes/<id>.json`; none is silently dropped |

**MI-M0 succeeds as a feasibility test if M0-1, M0-2, M0-4, M0-5, M0-6 and M0-7 pass.** M0-3 is reported either way, because whether the founder-paced workflow can make the deadline is itself the measurement. [DER] It says nothing about H0, H1 or H2.

---

## 6. Remaining data dependencies and Founder decisions

**Dependencies**

| Item | Status |
|---|---|
| Census execution (SEC metadata) | Script ready; needs a run on a non-experiment machine |
| 5-minute regular-session bars and daily bars for the universe | BLOCKED (Strike 002); pull script exists; licence question for Yahoo outstanding |
| M calibration set (historical outcomes) | Not started; follows census and data acquisition |
| GitHub push access from Claude's session | Not linked; founder pushes patches |
| NYSE holiday calendar | ASSUMED; verify |
| MI-G01–G07 and Gemini's review | Not received |

**Founder decisions**
1. Supply the Strike 003.1 findings (MI-G01–G07) for reconciliation.
2. Freeze the universe: top-20 or S&P 100, after the census.
3. Confirm the qualifying rule (2.02 + 5.02) or widen it, e.g. to other material items.
4. Confirm the pilot parameters: 60-minute assessment allowance, θ = 0.60, Beta(10,10) shrinkage, hold to next session's close.
5. Authorise the census run and set the MI-M0 authorization timestamp.
6. Data source for scoring bars: Yahoo (licence call), Marilux trial, or other.
7. Whether MI-M0 may proceed with an uncalibrated M (p_M = 0.5).

**Stopping rule observed:** no further theoretical expansion. Next is the census, then MI-M0, subject to your authorization.

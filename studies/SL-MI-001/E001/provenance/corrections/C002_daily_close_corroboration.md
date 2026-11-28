# C002: Daily-close reconciliation (75 observations)

**Original:** `originals/SL-MI-001-E001_daily_closes.csv`, SHA-256 `1961be859340385c22e0ed9357e4b0011bede8f1383a1fae9f53ad90791e25ee` (15 sessions × 5 tickers = 75). Unmodified.
**Status table:** `C002_daily_close_status.csv` (75 rows + header), SHA-256 `02bb726fa15fd398137bbef3ae2c4f1e7805ca0a334f8239326fcc82224d8f21`.
**COMPUTED by:** `analysis/c002_build_status.py <original.csv> <out.csv>`. The script asserts the original's hash and reads values from it, so nothing is retyped.

## Result

| Status | Count | Meaning |
|---|---:|---|
| VERIFIED (independent provider file) | **0** | No independent provider dataset could be retrieved (see `data/ACQUISITION_REGISTER.md`) |
| CORROBORATED_SECONDARY | **17** | Exact match with a dated value in independent reporting that names its own price source (Nasdaq / Yahoo / Massive) |
| CONFLICT | **0** | No mismatch found |
| UNVERIFIED | **58** | No independent value found |

- **NVDA: all 15 closes** match secondary reporting exactly. The Nov 27 match (150.49, Digrin) is weak because Digrin does not label it as a dated daily close. StatMuse shows a "latest price" of 150.60, probably a post-close or extended-hours print; not a conflict with the regular close.
- **AMD and AVGO, Nov 16 only** (504.28, 333.40), per FourWeekMBA citing Nasdaq.
- **SPY, QCOM, and the other AMD/AVGO sessions:** UNVERIFIED.

**Dispatch requirement "reconcile all 75 against an independent provider": NOT MET. BLOCKED** on data access. Corroboration is not provider verification. The full reconciliation should be rerun automatically once a provider file is acquired.

## Nov 23 NVDA opening price: $167.03 vs $167.04

- Original record: **167.04**.
- Gotrade's Nov 23 session table (Yahoo Finance prices, closes cross-checked against Nasdaq.com): open **167.04**, prior close 125.53, close 165.05, range 156.93–171.50, volume 782.6M.
- Source of **167.03**: not identified in this session. Whoever reported it should name the provider.
- **Status: UNRESOLVED.** Likely cause: different "open" definitions, i.e. the Nasdaq Official Opening Price (opening cross) versus first consolidated trade versus first 1-minute bar open. Rule for the replay: **pin one definition per field and record which one is used.** Do not average the two.

## Other price points corroborated

- Nov 12 NVDA open **151.01** (FourWeekMBA citing CNBC and Nasdaq) matches the original. The original's −13.08% gap figure therefore holds on corroborated inputs.
- Nov 6 NVDA open 191.10 and range 185.22–194.90 (Gotrade); not in the original, recorded for reference.

# SITF-STR-002 protocol: long-only survival screen

Version 1, Claude, 2026-12-07. Authority: FD-SITF-STR-002 (`Sentinel_EAR` at `a256f27201d944c6e0303385ef8711d788b49c55`), based on `edaeb7873fffdfe3d6e93493d1ebfa55d7669146`.
**Status: FREEZE CANDIDATE. No data downloaded, nothing run, no run authorized.** Activation NONE, Track A HOLD. Bedrock comparison priority and all holds are unchanged.

## 1. Question

After publication, did buying each mechanism's favored stocks earn at least **1% a year** beyond cash and market exposure, after modeled costs? No short selling, AI or tuning.

## 2. Frozen data

| Input | File and edition | Series |
|---|---|---|
| Factors | Ken French, `F-F_Research_Data_Factors_CSV.zip`, current edition when acquired | `Mkt-RF` (market above cash) and `RF` (cash) |
| Momentum | Ken French, `6_Portfolios_ME_Prior_12_2_CSV.zip`, same day | `Average Value Weighted Returns -- Monthly`, column `BIG HiPRIOR` |
| Spillover | Open Source Asset Pricing, release **2026.10**, `PredictorAltPorts_QuintilesVW.parquet` | Signal `CustomerMomentum`, portfolio `05` |

| Mechanism | First month | Last month | Months |
|---|---|---|---|
| Momentum | April 1993 | December 2025 | 393 |
| Spillover | September 2008 | December 2024 | 196 |

- Each period starts the month after journal publication. Momentum stops at 2025 because some 2026 fund returns were seen while preparing this; spillover keeps the authorized end.
- All returns are monthly percentages, matched by calendar month. Every month and value must exist. Nothing is filled in.
- **Buy-side proof for spillover:** the file must hold exactly portfolios 01–05 and LS, and LS must equal 05 minus 01 within 0.001 in every month. Otherwise the buy side is not established.
- Hashes are recorded when acquisition is separately authorized. **No substitution** of file, edition, signal, portfolio or period.

## 3. Frozen measure

1. Net monthly return above cash = portfolio return − cost − `RF`.
2. Ordinary regression of that on `Mkt-RF`, with an intercept.
3. **Annual net alpha** = 12 × intercept, not compounded.
4. Standard error: Newey-West, Bartlett weights, 12 lags, scaled by n ÷ (n − 2).
5. 90% interval = alpha ± 1.64485 × 12 × standard error.

| Cost, % a month | Primary | Sensitivity, no verdict |
|---|---|---|
| Momentum | 0.18 | 0.05, 0.33 |
| Spillover | 0.50 | 0.25, 0.75 |

**These costs are assumptions.** They started from half of published long-short costs, which may not hold for a buy-only portfolio. A constant cost moves the interval without widening it, so cost uncertainty is not in the interval.

**Benchmark.** `Mkt-RF` is an academic market, not a fund that can be bought. Market and momentum funds are not in this screen; a fund comparison would be a separate study over dates when both existed.

## 4. Verdicts

Exactly one per mechanism, with L and U the interval's ends:

| Verdict | Rule |
|---|---|
| **SURVIVES** | L ≥ 1.0 |
| **FAILS** | U < 1.0 |
| **UNRESOLVED** | L < 1.0 ≤ U |
| **NOT TESTABLE** | A lawful input, required month or buy-side proof is missing |

`interval_above_zero` separately marks a result that is positive but not shown to be material; it never changes the verdict.

| Result | Consequence |
|---|---|
| Spillover SURVIVES | A sealed forward AI test may be *proposed* |
| Only momentum SURVIVES | Keep conventional momentum as the reference; no spending on spillover |
| Neither SURVIVES | No spending on these two unconditional portfolios |

**A negative result rejects neither AI nor stock selection.** Consequence-chain reasoning, conditional opportunity and agentic proliferation remain distinct and untested. A separate low-cost diagnostic may be proposed if it names a specific failure; none follows automatically.

## 5. Source terms

Documentation read 2026-12-07. I am not a lawyer.

| Source | Evidence | Status |
|---|---|---|
| Open Source Asset Pricing | Official dataset card: CC BY 4.0, cite Chen and Zimmermann (2022) | **Terms found.** Attribution required |
| Ken French library | Files offered for public download; "Copyright Eugene F. Fama and Kenneth R. French"; no license or terms on the pages read | **Unresolved** |

**Both mechanisms need the French factors.** If the founder cannot establish lawful use, both are NOT TESTABLE. Sentinel Labs' legal or license category is not assumed.

**Buy-side availability.** The card documents value-weighted quintile files and numbered quantile portfolios in percent. It does not confirm that `CustomerMomentum` is in this file or that LS = 05 − 01. That is checked only after authorized acquisition.

## 6. Run rules

- A founder release names the SHA-256 of the protocol, the script, and each input, or `null` for an input not lawfully available. The run command carries the release's own SHA-256.
- **One run,** used once the output file is created. A refusal before that reveals nothing and may be corrected under a new release.
- After that, any failure stands. No rerun, retuning or added periods.
- **Independent recomputation** by someone other than Claude, with separate code, before adoption.
- Raw files stay local and uncommitted. Only the results and hashes are published.

## 7. Limits

- Momentum's history is public knowledge, so this is a screen, not blind evidence.
- Academic portfolios are not executable trades. Taxes, market impact and fund fees are ignored.
- Only market exposure is adjusted for; size and value are not.
- Spillover portfolios may hold few stocks.
- The French file layout is assumed from its known format. A different layout gives NOT TESTABLE.
- History cannot promise future profit.

## 8. Implementation

`str002/str002.py`: 130 lines, of which 21 are blank, against a 100-line target. The excess is mainly input and release checks. Standard library, plus `pyarrow` for the spillover file, whose release is Parquet only. `str002/test_str002.py`: 23 synthetic tests.

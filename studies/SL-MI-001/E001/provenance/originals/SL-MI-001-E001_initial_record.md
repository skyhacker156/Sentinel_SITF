# SL-MI-001-E001 — NVDA leadership crisis
Date: 2026-11-27. Exploratory, outcome-selected case; public historical data only. No execution authority. No SL-PT-001 evidence used. Not a frozen specification, predictive validation or recommendation.

## Event ledger
All times Eastern Standard Time; dates in 2026. Documented publication times do not establish earliest possible availability.

| ID | Event date | Observed publication | Observation | Source |
|---|---|---|---|---|
| E01 | Nov 8 | Date only | Board announces investigation in light of reporting | https://nvidianews.nvidia.com/news/statement-from-nvidia-board-of-directors |
| E02 | Nov 11 | Nov 12 08:48 | Board accepts resignation; Kress interim CEO | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000082/nvda-20261111.htm ; https://www.stifel.wallst.com/research/company/companyNews.asp?docKey=100-316u2165-1&symbol=NVDA |
| E03 | Nov 16 | By 11:35 (reported Reuters publication) | President expresses support for return; not a board decision | https://www.investing.com/news/stock-market-news/trump-says-he-would-not-mind-huang-being-reinstated-as-nvidia-ceo-5030546 |
| E04 | Nov 17 | After regular close; scheduled release 16:20 | Revenue $115.8B, +103% YoY; expectations-adjusted surprise not established | https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/ ; https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-CEO-Transition/ |
| E05 | Nov 17 | During call scheduled 17:00; exact utterance time unverified | Chair says board does not intend reinstatement | https://screwstreet.com/earnings-calls/NVDA/q3-2027 ; https://fortune.com/2026/11/17/nvidia-chair-harvey-jones-jensen-huang-comeback-earnings-call-analysts-china-singapore/ |
| E06 | Nov 22 | Nov 23 08:55 | Reinstatement; government input reported by board; investigation remains ongoing | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nvda-20261122.htm ; https://www.stifel.wallst.com/research/company/companyNews.asp?docKey=100-327u1410-1&symbol=NVDA ; https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Board-Reinstates-Jensen-Huang-as-President-CEO-and-Board-Director/ |

## Daily comparison
Source: Stock Analysis, manually transcribed closing-price rows, Nov 6–27. See accompanying daily_closes.csv. No adjustment discrepancies observed in displayed close/adjusted close columns in this window. Not raw exchange data or independently audited.
- https://stockanalysis.com/stocks/nvda/history/
- https://stockanalysis.com/etf/spy/history/
- https://stockanalysis.com/stocks/amd/history/
- https://stockanalysis.com/stocks/avgo/history/
- https://stockanalysis.com/stocks/qcom/history/

Return = 100*(P_end/P_start - 1). Peer basket (AMD, AVGO, QCOM) chosen as an illustrative comparison after case selection, equal-weighted daily returns compounded across sessions. SPY contains NVDA; peer basket may have spillover and own-news effects. Neither is a causal control. No beta fit or significance test performed.

| Close-to-close window | NVDA % | SPY % | Peer basket % | NVDA minus peer pp |
|---|---:|---:|---:|---:|
| Nov 6–11 | -6.92 | 3.33 | 15.72 | -22.63 |
| Nov 11–20 | -27.74 | -9.21 | -16.62 | -11.12 |
| Nov 20–23 | 31.48 | 4.71 | 6.72 | 24.77 |
| Nov 23–27 | -8.82 | 0.83 | 0.45 | -9.27 |
| Nov 11–27 | -13.38 | -4.14 | -10.62 | -2.76 |

Nov 12: prior close 173.73, open 151.01, close 166.19; gap -13.08%, open-to-close +10.05%. Nov 23: prior close 125.53, open 167.04, close 165.05; gap +33.07%, open-to-close -1.19%. Gap includes all information and trading since previous regular close; cannot attribute entire gap to one announcement. The Nov 17 earnings/board statements were after the regular close; Nov 17 close is not a response measure.

## Candidate hypotheses, not findings of predictive value
1. Separate leadership, governance, regulatory and fundamental information rather than collapse into one sentiment score.
2. News can affect price before a regular-session signal can respond; measure latency relative to premarket and first eligible completed bars.
3. Preserve conflicting statements and their publication times; political support is not an authorized board decision.
4. Compare future prospective event classifications with price-only baseline on unseen events.

## Blockers and next step
No full five-minute series obtained. An advertised free 31-day window from https://www.marilux.dev/en/data/NVDA was located; download link inaccessible through retrieval tool. No verified SMA replay, BTC comparison, 60-session baseline, abnormal-return model, execution or P&L. Acquire NVDA, SPY, AMD, AVGO, QCOM intraday data (Nov 6–27 plus warmup, premarket and after-hours; minute bars acceptable with deterministic aggregation). Verify source, timestamps, adjustment, gaps, duplicates and session calendar (Nov 27 early close, Nov 26 closed). Keep regular and extended-session variants distinct. Reconstruct SMA20/50 signals from completed bars, then compare documented intelligence availability with signal timing. Avoid treating historical model interpretations as prospective predictions. No changes to Stage A or Stage B.

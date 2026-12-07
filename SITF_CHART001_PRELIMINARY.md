# SITF-CHART-001-PRE: can AI read a breakout better than a rule?

Claude, 2026-12-07. Hub: `Sentinel_EAR` at `5aa692162f7fc0836f2fce3332be40088e8718eb`. Activation NONE, Track A HOLD.
Reconnaissance only: no data, archive, broker or code, and nothing run. Bedrock comparison priority, parked STR-002, HFX-001 STOP, CSL-001 closure and the FP-01 gate are unchanged.

## Conclusion

**Strategy: the flat-base breakout on weekly candles.** A stock moves sideways for at least five weeks, then closes the week above that range on heavy volume.

**Experiment: a fixed rule buys every qualifying breakout; an AI sees the same candles and says TAKE or PASS before each trade.** If AI can read charts, its TAKEs should beat its PASSes.

**Expect a negative or inconclusive answer.** Published evidence for both chart rules and AI chart reading is weak, and a six-month test can detect only a large advantage. **It is also blocked for now:** the cheapest price license may not allow sending prices to an AI.

Labels: study results are OBSERVED (retrieved 2026-12-07); comparisons are DERIVED; sections 1 and 4 are ASSUMED design.

## 1. The strategy, fully specified

All rules use completed weekly candles, adjusted for splits. Nothing is left to judgment.

| Step | Rule |
|---|---|
| **Base** | The five weeks before the breakout week: lowest low no more than 15% below highest high |
| **Breakout** | This week's close is above the base's highest high |
| **Candle** | This week closes above its open, in the upper half of its range |
| **Volume** | This week's volume is at least 1.4 times its average over the prior 10 weeks |
| **Entry** | Next session's open |
| **Invalidation** | 8% below entry. Sold at the stop, or at the open if it opens lower |
| **Exit** | Otherwise, at the close four weeks after entry |
| **Abstain, at signal** | Missing data, or already holding that stock |
| **Abstain, at entry** | The open is more than 5% above the base's high |

**Where the numbers come from.** The five-week minimum, 15% depth, 40% volume surge, 5% buying zone and 7–8% stop are William O'Neil's method as described by secondary sources. The candle rule and four-week exit are my simplifications. **None was optimized, and none may be changed after data is seen.**

**Why weekly.** One decision a week keeps costs and workload low, and costs have undone our shorter-horizon work. This is swing trading, not scalping. It says nothing about intraday charts.

### Known failure modes

| Failure | Handling |
|---|---|
| False breakout | The stop; every failure is counted |
| Gap below the stop | Filled at the worse opening price |
| Many breakouts in one market rally | Returns measured against the market; uncertainty grouped by week |
| Drawing the pattern after the fact | Rules are mechanical and fixed first |
| Remembering only winners | Every qualifying setup is logged |

## 2. What the evidence says

**Simple breakout rules once looked good, but did not survive stricter tests.** [Brock et al. 1992](https://doi.org/10.1111/j.1540-6261.1992.tb04681.x) (not read in full) found support for trading-range breaks in the Dow. [Bajgrowicz and Scaillet 2012](https://doi.org/10.1016/j.jfineco.2012.06.001) tested 7,846 rules, breakouts included, from 1897 to 2011. They concluded that investors could not have picked the winners in advance, and that low costs erased the gains. For 1962–2011, nothing was left even at zero cost.

**Candlestick shapes alone show no value in large US stocks.** [Marshall et al. 2006](https://doi.org/10.1016/j.jbankfin.2005.08.001) (not read in full) and the same authors' 2007 report, which I read, found no reliable profit from 28 patterns in Dow stocks, 1992–2002.

**Trained machine learning found something in price charts; general chatbots have not.** [Jiang et al. 2023](https://doi.org/10.1111/jofi.13268) trained a network on years of chart images. Among the 500 largest stocks, its long-short return-to-risk (Sharpe) ratios were about 0.8–1.3 before costs, with very high turnover, and weakened over longer holds. That is a specially trained model, not a chatbot reading a chart. In contrast:

- [Hu et al. 2026](https://doi.org/10.48550/arXiv.2604.12659), a preprint, gave candlestick charts to seven AI models. Accuracy was 49–54%, near a coin flip.
- [Wang 2026](https://doi.org/10.48550/arXiv.2611.19530), a preprint, ran six models as traders 91 times. None showed significant skill beyond market exposure. **A simple trend rule beat every agent in two of the periods.**

I found no credible test of this exact weekly rule set. Practitioner success stories are not evidence, because failed setups go unreported.

## 3. Data and costs

| Item | Assessment |
|---|---|
| **Prices** | Tiingo: free for individuals (500 symbols a month), $50 a month for a business. **License says internal use only, no sharing with another person or organization** |
| **Blocker** | Sending even disguised prices to a hosted AI may count as sharing. Only Tiingo can answer that. I am not a lawyer |
| **Alpaca** | Free, but needs broker credentials, which SITF excludes |
| **Existing Bitcoin archive** | Not used: its research line is closed |
| **Trading cost** | Assumed 0.20% per round trip; 0.10% and 0.50% shown for comparison. Paper only |

## 4. Recommended experiment

**Not authorized.**

| Element | Proposal |
|---|---|
| **Universe** | 499 large US stocks plus SPY, listed and saved before the first week |
| **Period** | 26 weekly decisions, then four weeks for the last trades to close |
| **Rule arm** | Buys every qualifying setup |
| **AI arm** | Same 52 weekly candles, rescaled, with no name, date or news. TAKE or PASS for each, from one fixed model and prompt, one answer |
| **Trades** | Simulated. Identical entry, stop and exit for both arms |
| **Outcome** | Return after cost, minus SPY over the same holding time |
| **Score** | Average TAKE minus average PASS |

Hiding the company's name means this tests chart reading only. It also keeps consequence-chain reasoning out.

### Preventing hindsight

1. After Friday's close, save every qualifying setup and the AI's answers in one file.
2. **Before Monday's open, publish that file's SHA-256 and the setup count.** Prices stay private.
3. A late or missing week is logged as MISSED and dropped for both arms. It is never filled in later.
4. Every setup is kept, including passes, losers and abstentions at entry.
5. No outcome is calculated until all trades close.
6. Someone other than Claude recomputes the result.

### Verdict

With a 90% interval, resampled by entry week:

| Verdict | Rule |
|---|---|
| **AI ADDS** | Whole interval above zero, *and* TAKE trades beat SPY after cost on average |
| **NO LARGE GAIN** | Not AI ADDS, and whole interval below +4 points a trade |
| **INCONCLUSIVE** | Anything else, or fewer than 100 trades, 25 TAKEs or 25 PASSes |

AI ADDS would justify one repeat, not real money. **Whether the rule itself beats SPY is reported separately,** since improving a losing rule is not an opportunity.

**Early stop, on counts only:** fewer than 20 setups after eight weeks, or more than two MISSED weeks at any time, ends it as INCONCLUSIVE.

### What it can detect

With 100 trades split evenly, and single-trade returns varying by 6–9 points, the test can reliably see only a TAKE-over-PASS gap of **about 3 to 6 points a trade**. The higher end allows for trades that move together. (2.49 × 2 × spread ÷ √trades, with variance doubled for overlap.) That would expose a dramatic skill, not a modest one.

## 5. Kept separate

| Idea | Status |
|---|---|
| **Consequence-chain reasoning** | Future extension: would add news and company links |
| **Agentic proliferation** | Future extension: needs evidence of real AI trading, not simulated agents |
| **Conditional opportunity** | PASS tests one narrow form of it; the wider idea stays untested |
| **Intraday or scalping charts** | Not tested |

No result here supports or rejects these.

## 6. Founder decision

**Ask Tiingo one question, then decide:** "May I send rescaled, unnamed price data to a hosted AI model for private research, and which plan covers that?"

- **If yes:** authorize a protocol, about 15 minutes of work a week for six months.
- **If no:** stop. Do not substitute another source without a new decision.

Recommended, but behind the Bedrock comparison.

Coverage: the papers I read came to me as an automatic summary of their text, some incomplete, so check exact numbers before reuse. Practitioner rules come from secondary pages seen as search results. No citation database was available, so contesting work may be missing.

## Sources beyond the linked papers

- O'Neil method: `traderlion.com/technical-analysis/the-flat-base-pattern`, `luxalgo.com/library/concept/oneil-base-analysis`, and a TradingView post for the 5% zone
- Marshall, Young and Rose 2007, "Market timing with candlestick technical analysis": `econpapers.repec.org/RePEc:ris:jofitr:0834`
- Tiingo license and prices: `tiingo.com/about/pricing`

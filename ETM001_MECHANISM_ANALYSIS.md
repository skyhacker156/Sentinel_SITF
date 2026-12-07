# ETM-001: where could AI improve established trading decisions?

Claude, 2026-12-07. Hub: `Sentinel_EAR` at `c2c3c535bb8944f8eed6ee98d9e5d021ac79bfa6`. Operational activation NONE, Track A HOLD.
Literature and existing records only. No market data, code, test or order.

## Conclusion

**No AI trading experiment is justified now.** The best place for AI reasoning is explaining *why* a price moved before betting that it will reverse. That idea has just been tested directly, and the AI did not beat buying every drop.

| Priority | Hypothesis | Fit for AI reasoning | Evidence for AI gain |
|---|---|---|---|
| **1** | **Cause of the move** (mean reversion) | High | Tested; not found. Clean sample small |
| **2** | **News check on a trend** (momentum) | Medium | One weak positive study |
| **3** | **When to stand aside** (regime) | Medium | Negative |

Labels: study results are OBSERVED (retrieved 2026-12-07 unless cited to an earlier record); comparisons are DERIVED; tests, thresholds and sample sizes are ASSUMED.

## 1. The mechanisms

| | Trend and breakout | Mean reversion | Regime and abstention |
|---|---|---|---|
| **Conventional rule** | Buy what rose over 3–12 months, or broke above its range; exit when that fails | Buy what fell sharply; sell days to weeks later | Cut or skip positions when volatility is high |
| **Why it might work** | News sinks in slowly | Forced or panicked sellers pay for a quick exit | Risk rises faster than reward |
| **How it fails** | Sudden reversals; false breakouts | The fall was deserved | Misses the recovery |
| **Cost sensitivity** | Moderate if monthly; severe if fast | **Severe**: high turnover | Low to moderate |

### What is established

- **Trend:** widely documented ([Moskowitz et al. 2012](https://doi.org/10.1016/j.jfineco.2011.11.003) (not read in full)) but disputed. [Huang et al. 2020](https://doi.org/10.1016/j.jfineco.2019.08.004) retested 55 futures markets: only 3 trends were significant at 5%, and the rule did little better than buying whatever had risen on average over its whole history. Long-run stock momentum has better support after costs (STR-001, `6bbb21b`).
- **Breakouts:** weak. Earlier profits did not survive stricter tests (CHART-001, `60f074f`). For Bitcoin, [Hudson and Urquhart 2019](https://doi.org/10.1007/s10479-019-03357-1) tested 14,919 rules; the best, a channel breakout, then **lost money in the six months after selection**.
- **Reversal:** real, and the reason matters. [Da et al. 2014](https://doi.org/10.1287/mnsc.2013.1766), read in its 2011 draft, removed moves explained by earnings news. Monthly factor-adjusted return rose from 0.33% to 1.34%, or about **0.54% after estimated costs**. But it buys *and shorts*, turns over about 90% a month, and ends in 2009.
- **Standing aside:** appealing, unreliable. [Cederburg et al. 2020](https://doi.org/10.1016/j.jfineco.2020.04.015) scaled 103 strategies by volatility. It helped 53 and hurt 50. Momentum was the main exception.

### What is lore

Named chart patterns, "the trend is your friend," and traders' feel for the market regime. Winners publicize them; failures go unreported.

## 2. Three hypotheses

Each AI arm must beat **both** the simple rule and cash, after costs. Standing aside from a losing strategy only earns cash.

### H1. AI can tell a deserved fall from an overreaction

| | |
|---|---|
| **Baseline** | Buy every large drop; also a fixed rule by event type |
| **AI's added reasoning** | Reads the cause and follows its consequences: is this lasting damage, or forced selling? A price rule cannot |
| **Known at the decision** | News and filings stamped before the close, and past prices. Nothing later |
| **Prediction** | Drops the AI calls overreactions rebound more than those it calls deserved |
| **Rival explanations** | It remembers the outcome; it just picks volatile stocks; the whole market rebounded |
| **Refuted if** | On events after its training, its picks do not beat buying every drop, or do not beat cash after costs |

**Evidence:** [Wang 2026](https://doi.org/10.48550/arXiv.2611.22177), a one-author preprint I read most of, gave this task to several models on 409 bad-news drops. **No model's picks beat buying every drop**, and their "overreaction" calls did not reliably predict rebounds. In its companion earnings test, one model's gain appeared only before its training cutoff.

**Caveat:** only 53 drops came after every model's training. That is too few to rule out a modest gain, so H1 is unsupported, not disproved.

### H2. AI can tell a trend with a reason from one without

| | |
|---|---|
| **Baseline** | Monthly stock momentum, same stocks and dates |
| **AI's added reasoning** | Judges whether recent news supports the trend, beyond scoring good or bad tone |
| **Known at the decision** | Past returns and news before the rebalance |
| **Prediction** | Trends it endorses beat trends it doubts |
| **Rival explanations** | Simple news tone does as well; extra concentration; lucky settings |
| **Refuted if** | It does not beat momentum plus a simple tone score, at equal risk and realistic costs |

**Evidence:** [Anic et al. 2025](https://doi.org/10.48550/arXiv.2510.26228), a preprint by authors partly at investment firms. Over 15 months after the model's stated training end, return-to-risk (Sharpe) rose from 0.79 to 1.06.

**Caveat:** 512 settings were tried first, the gain is significant only at 10%, costs were set at 2 bp, and trading rose by two-thirds. **The best positive evidence here, and thin.**

### H3. AI knows when not to trade

| | |
|---|---|
| **Baseline** | The same strategy with a simple volatility cutoff |
| **AI's added reasoning** | Recognizes when the strategy's assumptions do not hold, not just that prices are jumpy |
| **Known at the decision** | Prices, volatility and public events so far |
| **Prediction** | Trades it skips do worse than trades it takes |
| **Rival explanations** | It simply trades less; it repeats the volatility rule; one lucky crash |
| **Refuted if** | Skipping the same *number* of trades by the volatility rule, or at random, does as well |

**Evidence:** [Li et al. 2026](https://doi.org/10.1145/3770854.3785702), read as a preprint, tested two AI agents over 2004–2024. They were **too cautious in rising markets and too aggressive in falling ones**, the opposite of useful abstention. Neither beat the market significantly.

**Caveat:** those agents chose trades themselves. A pure "take or skip" AI was not tested.

## 3. The founder's concepts

All three remain hypotheses.

| Concept | Where it fits | Standing |
|---|---|---|
| Consequence chains | H1's core claim; weaker in H2 | Unsupported so far |
| Conditional opportunity | H3 | Evidence leans against |
| Agentic proliferation | A threat to H1 and H2: if many AIs read the same news, the gain shrinks | Plausible, untested here |

## 4. Process improvement is not an edge

AI can usefully check data, catch missed news, keep records and challenge reasoning. Sentinel can value that without any claim to predict prices, and should not count it as economic advantage. Agreement among models is not evidence either; they read much of the same text.

## 5. Why not test H1 ourselves?

- **Size.** To detect a one-point gap between picks and passes over 20 days needs **roughly 900 to 2,000 drops**, all after the AI's training. That assumes single-trade returns vary by 6–9 points, an even split and independent trades: (2 × 2.49 × spread ÷ gap)². The study above found 53.
- **Data.** It needs timestamped news and prices, which current restrictions rule out.
- **Scope.** The evidence is about large US stocks. Sentinel trades Bitcoin, where holds of up to 24 hours are under HFX-001's STOP. A Bitcoin result would need its own evidence.

**Limits of this review:** a small, selected set of studies. Most were read through an automatic summary of their full text, so check a number before reusing it. A published negative on today's models may not hold for later ones.

## 6. Proposed decision

**Park AI price prediction, and adopt one entry bar for reopening it.** No work follows from this.

> Reopen H1 only when a study with at least 900 drops, all after the model's training ended, shows the AI beating *both* buy-every-drop and cash after costs, and someone other than its authors can check it. Any in-house proposal must meet the same standard and have lawful data first.

**What would change my mind sooner:** an independent repeat of H2 with fixed settings and realistic costs.

**Why this is worth more than another test:** it stops a run of small studies that could not detect a believable edge, and leaves the effort for RT05. **Its cost:** a real but modest AI skill could go unnoticed for a while.

# SITF-STR-001-PRE: established strategies and the value of AI reasoning

Claude, 2026-12-07. Hub: `Sentinel_EAR` at `3e226ecb11fefe47bd00bc026940664f97ce70ca`. Activation NONE, Track A HOLD.
Reconnaissance only: no market data, broker or archive access, and nothing executed. HFX-001 STOP, the scoped CSL-001 closure, the FP-01 time gate and comparison-before-BD-003 are unchanged.

**Candidate: economic-link spillover.** When news moves one company, do its customers, suppliers and rivals move later in a predictable way, and does an AI reading the same public documents predict that better than a simple rule?

It is the best fit for consequence-chain reasoning, not a proven edge. The original effect has roughly halved and lost most of its statistical support since 2005. In the closest AI study found, the AI only narrowly beat a plain industry-code network. **The fair expectation is little or no AI gain**, which is why the test below is small.

Labels under this repository's rules: study results in sections 1 and 2 are OBSERVED, retrieved 2026-12-07; comparisons and conclusions are DERIVED; section 4 is ASSUMED design. No result here is Sentinel's own.

## 1. Evidence register

Twelve studies. Returns are long-short and **before trading costs** unless stated.

| # | Study | What it found | What weakens it |
|---|---|---|---|
| | **Momentum** | | |
| 1 | [Jegadeesh and Titman 1993](https://doi.org/10.1111/j.1540-6261.1993.tb04702.x) (not read in full) | Past 3–12 month winners kept beating losers | Gains faded in the following two years |
| 2 | [Daniel and Moskowitz 2016](https://doi.org/10.1016/j.jfineco.2015.12.002), working paper | 17.9% a year, 1927–2013 | Fell 61% and 74% in two consecutive months of 1932, as the market rebounded |
| 3 | [Novy-Marx and Velikov 2015](https://doi.org/10.1093/rfs/hhv063), working paper | Momentum 1.33% a month gross, **0.68% net** | Industry momentum: 0.93% gross, **−0.29% net** |
| 4 | [McLean and Pontiff 2016](https://doi.org/10.1111/jofi.12365), author draft | 97 published predictors: returns 58% lower after publication | Survivors cluster in stocks that are costly to trade |
| | **Economic links and events** | | |
| 5 | [Cohen and Frazzini 2008](https://doi.org/10.1111/j.1540-6261.2008.01379.x) | Suppliers lagged customer news: about 1.6% a month, 1981–2004 | Mostly from the short side; no costs deducted |
| 6 | [Ali and Hirshleifer 2020](https://doi.org/10.1016/j.jfineco.2019.10.007) | Shared analysts capture nearly all link effects: factor alpha 1.68% a month | 313% monthly turnover; breaks even at 42.5 bp |
| 7 | [Pinchuk 2023](https://doi.org/10.48550/arXiv.2301.11394), preprint | Retest of study 5: 1.30% a month before 2005, **0.62% after (t = 1.54)**, value-weighted | One author, unpublished; small later sample |
| 8 | [Martineau 2022](https://doi.org/10.1561/104.00000122), draft | Drift after earnings **gone in larger stocks since 2006** | Others dispute how drift is measured |
| 9 | [Lopez-Lira and Tang 2023](https://doi.org/10.48550/arXiv.2304.07619), preprint | GPT-4 headline scores: 38 bp a day | **Unprofitable at 20 bp round trip**; Sharpe fell from 6.54 to 2.33 in two years |
| 10 | [Huang et al. 2026](https://doi.org/10.48550/arXiv.2604.19476), preprint | AI-filtered company links: Sharpe 0.82 against 0.74 unfiltered | **Industry codes alone: 0.79.** Even random links: 0.54. Costs and analyst links not tested |
| | **Order flow and crowds** | | |
| 11 | [Cont et al. 2013](https://doi.org/10.1093/jjfinec/nbt003), preprint | Order imbalance explains 65% of price change over 10 seconds | **Same-moment relation, not a forecast**; one month of data |
| 12 | [Barber et al. 2022](https://doi.org/10.1111/jofi.13183), 2021 draft | Heavy Robinhood buying preceded a 4.7% fall over 20 days | Public data ended August 2020; no clear pattern above $1 billion in size |

## 2. Strategy comparison

**Momentum is the sturdiest of the three, but leaves AI the least to do.** It is the only family here with solid evidence of surviving estimated costs (study 3), helped by modest turnover. Practitioners rank stocks on the past year's return, rebalance monthly and scale down in volatile markets. Whether it is mispricing or payment for crash risk is unsettled. Prices alone drive it, so language reasoning has little to read. AI might judge *why* a stock moved, but nothing reviewed here shows that this helps.

**Economic links fit the AI question best, with weaker economics.** Practitioners map customers, suppliers, peers or shared analysts, then trade the firms that have not yet moved. The mechanism is neglect: investors miss public connections. Understanding which connection matters, and in which direction, is a reasoning task. A rival's bad quarter can help or hurt a competitor, and a simple rule assumes one direction. Against that, the effect has decayed (study 7), one simple measure absorbs the others (study 6), and costs consume fast versions (studies 3 and 9).

**Order flow and crowd behavior are out of reach.** The strong result is simultaneous, so using it means reacting within seconds. The crowd result needs data no longer published, plus short sales of small stocks. Institutional flow data are largely paid or delayed.

| | Momentum | Economic links | Order flow and crowds |
|---|---|---|---|
| Gross evidence | Strong, long history | Strong before 2005 | Strong, but not comparable |
| Net of costs | Positive in study 3 | Doubtful | Not shown |
| Risk or prediction? | Both; unsettled | Mostly prediction | Price impact; reversal |
| Decay | Some | Substantial | Unknown |
| Free, timestamped evidence | Prices | **SEC filings**, prices | Poor |
| Room for AI reasoning | Low | **High** | Low |

### Where the founder's concepts fit

| Concept | Assessment |
|---|---|
| Consequence chains | **Directly testable** as economic links: A's news implies B's move |
| Conditional opportunity | Later. Letting the AI skip hard cases first would hide its misses |
| Agentic proliferation | **Cuts the other way.** Study 9's theory says predictability shrinks as more investors use AI. Simulated agents are hypotheses, never evidence of real participation |

## 3. Limits AI might and might not fix

| Limitation | Can AI help? |
|---|---|
| Missed or stale links between firms | Possibly; it can read current filings |
| Wrong direction of effect (rival or supplier) | Possibly; the best case for reasoning |
| Trading costs and short-sale limits | No |
| Decay from competition | No; wide AI use may speed it |
| Hindsight: the model may have read what happened next | **AI makes this worse.** Only events after its training are fair |

## 4. Smallest future experiment

**Not authorized.** Question: given identical inputs, does an AI rank which linked firms will move better than a competent simple rule does?

| Element | Proposal |
|---|---|
| Events | 220 S&P 500 earnings releases, October–November 2026, taken in SEC filing order |
| AI | One fixed model with a documented training end before October 2026, no web access |
| Linked firms | For each event, 10 S&P 500 firms chosen by the simple rule, excluding any reporting in the window. Both arms rank the same 10 |
| Inputs, both arms | The release, pre-event annual-report text, industry codes, past prices, and the releasing firm's market-adjusted move through the first full session's close |
| Simple rule | Link strength (average rank of past price co-movement and annual-report text similarity) × the releasing firm's move |
| AI arm | Same inputs, one fixed prompt, must rank all 10 |
| Outcome | Market-adjusted return from the next open, over five sessions; opened only after all rankings are sealed |
| Score | AI's rank correlation with outcomes minus the simple rule's, averaged over events |

| Result (95% interval, resampled by week) | Action |
|---|---|
| **AI ADDS**: whole interval above zero | Repeat once on a new quarter before any claim |
| **NO MATERIAL GAIN**: upper end below 0.05, and not AI ADDS | Close AI spillover for this scope |
| **INCONCLUSIVE**: anything else | Stop; no tuning or extension |

Report each arm against zero, and a top-minus-bottom return before and after a 20 bp round-trip cost, as description only. **AI beating a useless rule is not an opportunity.**

**Why 220.** If the two rankings agree closely (0.8) and events overlap enough to double the need, 220 events give about 80% power at one-sided 5% to see a 0.05 gain. Agreement of 0.5 would need about 550. So this can detect a moderate gain, not rule out a small one. Formula: 2 × (2.49 × √(2(1 − agreement) ÷ 9) ÷ 0.05)².

**Hindsight check.** First ask the model for 20 public facts from October–November 2026, unrelated to the events. If it answers more than chance would explain, refuse the run.

**Stop before running if** lawful prices cannot be obtained, filing times are uncertain, or the model's training end cannot be documented.

### Weaknesses of this design

- **The strongest rival is missing.** Study 6's shared-analyst data is paid, so a win would not show that AI beats best practice.
- **One season.** Two months share one market mood.
- **Large firms only.** Effects tend to be weaker there, but trading is cheaper and data cleaner.
- **Same author.** Someone other than Claude should fix the event list and score the results.

### Missing inputs

1. **Daily prices** for S&P 500 firms and an index fund, about July–December 2026. This is the main blocker: an earlier attempt to acquire market data here failed.
2. A model with a documented training end.
3. The filing-census script, not yet confirmed on live data.

## 5. Founder decision

Adopt economic-link spillover as the one candidate, or park it. **Recommendation: adopt it on paper only, and first answer one question: is there a lawful, affordable price source?** If not, stop. This should not displace the Bedrock comparison already prioritized.

Coverage: except where marked, papers were read through an automatic account of their text, several in draft form and some not to the last page, so check an exact number against the paper before reusing it. No citation database was available, so later papers that contest these may be missing. Retraction status could not be checked for the three preprints.

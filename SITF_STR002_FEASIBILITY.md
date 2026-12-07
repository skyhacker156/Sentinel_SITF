# SITF-STR-002-PRE: smallest practical foundation

Claude, 2026-12-07. Hub `f5c2b68360f3a4f5d57ccd9617005d745698b226`; builds on `6bbb21b787902c3fe3d8464a71e07b0903f05958`. Activation NONE, Track A HOLD.
Source documentation only: no market data acquired, broker contacted, code written or experiment run. Comparison-before-BD-003, frozen BD-002C2, HFX-001 STOP, CSL-001 closure and the FP-01 gate are unchanged.

## Conclusion

**Spend nothing yet. First check, with free academic return files, whether either mechanism still beats holding the market without short selling, after modeled costs.** It needs two or three downloads and one short script.

If neither does, an AI layer on top has little to improve. If momentum does, a low-cost index fund may already capture it. Only if economic-link spillover survives is about $100 of stock prices worth considering.

Labels: source facts are OBSERVED (retrieved 2026-12-07, some only as search results); comparisons are DERIVED; section 5 is ASSUMED design.

## 1. Available price sources

| Source | Cost | Coverage | Main problem |
|---|---|---|---|
| **Ken French library** | Free | US momentum portfolios from 1927, updated through mid-2026 | Portfolios, not stocks. Copyrighted; no use license seen |
| **Open Source Asset Pricing** | Free | Published predictors, including customer momentum, through 2024 | Per-side returns and data license unconfirmed |
| **Tiingo** | $0 or $30 a month for individuals; **$50 for a business** | US daily prices, dividends and splits, decades of history | Internal use only: no sharing. Index membership not established |
| **Alpaca** | Free | US daily prices since 2016 | Needs broker credentials, which SITF excludes |
| **Norgate Platinum** | $346.50 for 6 months, $630 a year | Includes failed companies and past index membership | Access ends with the subscription. Business use unchecked |
| **Sharadar** | Not shown publicly | Since December 1997, with failed companies and S&P 500 history | Price and license unknown |
| **SEC EDGAR** | Free | Filings with acceptance times | No prices |

**Lawful use.** Sentinel Labs is a company, so assume the business rate. This repository is public, so raw prices must never be committed; publish only derived results. I am not a lawyer; read each provider's terms before downloading.

**The hidden trap is the universe.** Testing today's S&P 500 members on past data silently drops the failures. A historical stock-level test needs past membership, which is what the paid tiers sell. Two routes avoid it: ready-made academic portfolios, or a forward test on a list saved today.

## 2. Can these support both mechanisms?

| | Momentum | Economic-link spillover |
|---|---|---|
| Does the base effect still pay? | **Yes, free** (French) | **Probably, free**, if the files include the buy side |
| Trade it as tested | Yes: a momentum fund | Not simply; it needs monthly stock trading |
| Historical AI test | Little for AI to read | Contaminated: the model may know the outcome |
| Forward AI test | Not needed | Yes: EDGAR plus about $50 a month |

## 3. Strongest practical benchmark

**A broad market index fund.** It is cheap, needs no forecasts, and is what any active method must beat after costs and extra risk.

**A momentum index fund is the conventional challenger.** iShares MTUM has run since April 2013 at 0.15% a year, with a quoted spread around 0.02–0.04%. It turns the best-supported mechanism into one purchase.

**Adjust for market risk.** MTUM's reported three-year beta was recently 1.34, meaning it swung about a third more than its market reference. Beating the market in a rising period would prove little without that adjustment.

This replaces the benchmark in STR-001. Beating a homemade ranking rule is not an economic advantage.

## 4. History or forward forecasts?

**They answer different questions.**

| | Historical portfolios | Sealed forward AI forecasts |
|---|---|---|
| Best for | Does the mechanism pay? | Does AI predict better? |
| AI hindsight | None; no AI involved | Avoided, if forecasts are sealed first |
| Cost and time | Free; about a day | About $100; a quarter or more |
| Weakness | Already public, so not a blind test | Too short to prove profit |

**A short live trial cannot prove profit.** If a strategy's return differs from the market's by 5–8 percentage points in a typical year, these are the smallest yearly gains a test could reliably detect:

| Evidence | Detectable gain per year |
|---|---|
| One live quarter | 25–40 points |
| One live year | 12–20 points |
| Spillover history, 2008–2024 | 3.1–5.0 points |
| Momentum history, 1993–2026 | 2.2–3.5 points |

(2.49 × yearly deviation ÷ √years: 80% power, one-sided 5%.)

A real advantage of 1–2% a year would be hard to confirm even with decades of data. **Any claim of proven net advantage from a few months of trading should be rejected.**

## 5. Recommended experiment: survival screen

**Not authorized.** Question: since publication, has buying each mechanism's favored stocks beaten the market after modeled costs and market risk?

| Element | Momentum | Spillover |
|---|---|---|
| Data | French six size-momentum portfolios: large stocks, high past return | Open Source Asset Pricing customer momentum: buy side |
| Period | April 1993 to latest | September 2008 to December 2024 |
| Modeled cost, primary | 0.18% a month | 0.50% a month |
| Sensitivity, no verdict | 0.05% and 0.33% | 0.25% and 0.75% |

- **Measure:** yearly return above cash not explained by market exposure, after the primary cost, with a 90% interval that allows for 12 months of dependence.
- **No short selling, AI or tuning.** The spillover choice of weighting is fixed from the file's documentation before any returns are read.
- **Costs are assumptions.** They are roughly half the long-short costs in STR-001's study 3, since only one side trades. Spillover's is set from fast-trading strategies, not measured.

| Verdict, per mechanism | Rule |
|---|---|
| **SURVIVES** | Whole interval above zero |
| **FAILS** | Whole interval below +1% a year |
| **UNRESOLVED** | Anything else |
| **NOT TESTABLE** | Files unavailable, buy side missing, or terms forbid use |

If an interval is above zero and below +1%, FAILS applies: too small to matter.

| Result | Next step |
|---|---|
| Spillover SURVIVES | Consider one sealed forward AI test |
| Only momentum SURVIVES | Keep conventional momentum as the benchmark; park AI spillover |
| Neither SURVIVES | Stop stock-selection research; the market fund stays the benchmark |

**My prediction:** neither clearly survives, most likely UNRESOLVED. That is useful: it means no spending.

**Budget.** $0, one script of at most 100 lines with synthetic tests, one run. Someone other than Claude recomputes it. Raw files stay local with their hashes recorded.

**Stop** after one run. No added periods, portfolios or costs.

**Limits.** Momentum's history is famous, so this is a screen, not blind evidence. While checking fund documents I also saw some 2026 MTUM returns. Academic portfolios are not executable trades, taxes are ignored, and survival would not promise future profit.

## 6. Future hypotheses, kept separate

| Hypothesis | Status |
|---|---|
| **AI spillover ranking** | Deferred until spillover SURVIVES. STR-001's 220-event design is **withdrawn**: about nine weeks is too few independent periods, and its exclusion rule could use future information |
| **Agentic proliferation** | Untested. Would need evidence of real AI-driven trading; simulated agents do not count |
| **Conditional opportunity** | Untested. Would need a fixed rule for when to abstain, scored against always acting |

None of these is tested by the screen, and no result should be read as evidence about them.

## 7. Founder decision

**Authorize the protocol and script for this screen, with no download or run yet?** Recommended. Before any download, the two data sources' terms must be read. If it would delay the Bedrock comparison, it should wait.

## Sources

- French library: `mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/det_mom_factor.html`
- Open Source Asset Pricing: `openassetpricing.com`; October 2025 release notes (search result only)
- Tiingo: `tiingo.com/about/pricing`, `tiingo.com/products/end-of-day-stock-price-data`
- Alpaca: `docs.alpaca.markets/us/docs/about-market-data-api` (search result only)
- Norgate: `norgatedata.com/stockmarketpackages.php`, `norgatedata.com`
- Sharadar: `sharadar.com/prices`
- MTUM: `ishares.com/us/products/251614/`, BlackRock product pages (search results only)
- EDGAR: `sec.gov/os/accessing-edgar-data` (search result only)

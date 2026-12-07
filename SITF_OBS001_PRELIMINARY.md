# SITF-OBS-001-PRE: prospective BTC/USD observation

Claude, 2026-12-07. Activation NONE, Track A HOLD. Design only: nothing acquired, connected, requested, run or spent.
Bedrock comparison priority, FP-01, HFX-001 STOP, CSL-001 closure and all other holds are unchanged.

## Conclusion: BLOCKED

**No existing source's terms clearly permit the intended use:** company research, sending prices to hosted AI models, and publishing results. As directed, work stops here.

The design in section 2 is ready if rights are ever established. Even then, **one coin and 20 weeks cannot show a trading advantage**; it can only show whether the process works.

## 1. Rights check

| Source | What the terms say | Status |
|---|---|---|
| **Alpaca**, already used | Content "exclusively for personal and noncommercial access and use"; AI use not mentioned | Company use **not established** |
| **Coinbase**, already used in Ripeness | Individuals and companies may use it, but the data *and works derived from it* may not go to third parties | Hosted AI and publishing **not established** |
| **Kraken** | Reported to require permission for commercial use of public data | **Not established** |

- Alpaca's undated terms were read as an automatic summary. Coinbase's page could not be opened, so its row rests on a search excerpt. Kraken's rests on third-party reports. I am not a lawyer.
- Public access without a login is not a license.
- Having the founder type prices in by hand does not avoid the terms.

**This may also affect published work.** Ripeness is public and includes results derived from Coinbase and Alpaca data; HFX-001 and Agora publish Alpaca-derived summaries. I am not concluding that anything was breached. **The founder should check before publishing more,** ideally with a lawyer. I have removed nothing.

**What would unblock it:** existing written terms that plainly allow all three uses. No permission request is proposed.

## 2. The design, if unblocked

| Element | Specification |
|---|---|
| **Method** | Price-channel breakout, long or cash: an established trend-following rule (Donchian, "Turtle" 20/10) |
| **Rule** | Go LONG if the last daily close is above the prior 20 days' highest high. Go to CASH if it is below the prior 10 days' lowest low. Otherwise keep the last position. Start in CASH |
| **AI** | The same 60 daily candles, the rule's wording and its own last position. Answers LONG, CASH or ABSTAIN, and its probability that Bitcoin will be higher in a week |
| **Budget** | **20 weekly decisions, then stop** |
| **Commitment** | Candles end Monday 00:00 UTC (Sunday 7 PM ET). Both answers' SHA-256 published by 00:30 UTC |
| **Entry** | The 01:00 UTC price, after commitment |
| **Outcome** | Return to the next Monday's 01:00 UTC price; nothing scored until week 20 ends |
| **Cost** | 0.26% of value whenever a position changes; assumed and unverified. Any final LONG is charged an exit |
| **Orders** | None; simulated |

**Why weekly.** HFX-001's STOP covers holds of 24 hours or less. This is outside it and does not reopen it.

**Accounting**

- ABSTAIN earns cash, is counted separately, and never removes a week.
- A late or missing answer by either side is MISSED: both are held in cash that week, after paying any exit cost.
- Every week is reported. No replacement weeks, models or prompts.
- References: always cash, and always long.

**Verdict**

| Result | Rule |
|---|---|
| **PROCESS WORKS** | At least 18 of 20 weeks committed on time, independently reproduced |
| **PROCESS FAILS** | Anything else |

Returns, disagreements and the probability score (Brier) are **described, not judged.** Only weeks when the two disagree carry information. With six such weeks and 5% weekly swings (assumed), the AI would need to lead by about **30 percentage points in total** to be told from luck.

**Resources:** about 10 minutes every Sunday for 20 weeks; $0.

## 3. Later extensions

| Extension | Status |
|---|---|
| **Consequence-chain reasoning** | Would add news to the AI's input, after a separate decision |
| **Agentic proliferation** | Would need evidence of real AI trading |

Neither is tested here.

## 4. Recommendation

**Park it.** The rights are unclear, and the result could not settle the economic question anyway. Return to the Bedrock comparison, which needs no market data.

## Sources

- Alpaca terms: `s3.amazonaws.com/files.alpaca.markets/disclosures/library/TermsAndConditions.pdf`
- Coinbase terms: `coinbase.com/legal/market_data` (search excerpt)
- Kraken: `github.com/leandrosilveiradepaula/crypto-intelligence-agent/issues/48` (third-party report)

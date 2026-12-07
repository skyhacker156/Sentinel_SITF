# SITF-CHART-002-PRE: can AI models read a chart reliably?

Claude, 2026-12-07. Follows CHART-001 (`60f074f1d43c265994d48fef6200043dcc57a933`). Activation NONE, Track A HOLD.
Design only: nothing built, run, acquired, requested or spent. Bedrock comparison priority, parked STR-002, HFX-001 STOP, CSL-001 closure and the FP-01 gate are unchanged.

## Conclusion

**Twenty-four invented charts, three models, twelve fresh chats, about an hour of the founder's pasting, and no outside data.**

It answers one practical question: **does an AI's chart judgment add anything stable beyond a simple rule?** If its calls match the rule, use a script. If they change when nothing relevant changed, do not use them. Only if they differ *and* hold steady is a real-market test worth pursuing.

**It cannot show that anyone would make money.** The charts are invented, so no TAKE or PASS is right or wrong.

## 1. The setup

CHART-001's weekly flat-base breakout. Each case is a table of 11 weekly candles (open, high, low, close, volume) plus the next session's open. Week 11 is the possible breakout; weeks 6–10 are the base.

| Check | Passes when |
|---|---|
| **1 Base** | Lowest low of weeks 6–10 is no more than 15% below their highest high |
| **2 Breakout** | Week 11 closes above that highest high |
| **3 Candle** | Week 11 closes above its open and above the middle of its range |
| **4 Volume** | Week 11's volume is at least 1.4 times the average of weeks 1–10 |
| **5 Entry** | Next open is no more than 5% above that highest high |
| **Overall** | All five pass |

**Format example, not a test case.** It passes all five: an 8% base, a close of 104 above 100, volume of 1.6 times average, and an open 4.5% above the base.

| Week | Open | High | Low | Close | Volume |
|---|---|---|---|---|---|
| 1 | 80 | 84 | 79 | 83 | 1.0 |
| 2 | 83 | 87 | 82 | 86 | 1.1 |
| 3 | 86 | 90 | 85 | 89 | 1.2 |
| 4 | 89 | 94 | 88 | 93 | 1.1 |
| 5 | 93 | 97 | 92 | 96 | 1.0 |
| 6 | 96 | 100 | 94 | 98 | 0.9 |
| 7 | 98 | 99 | 93 | 95 | 0.9 |
| 8 | 95 | 98 | 92 | 97 | 0.8 |
| 9 | 97 | 99 | 95 | 96 | 0.9 |
| 10 | 96 | 99 | 94 | 98 | 1.1 |
| 11 | 98 | 105 | 97 | 104 | 1.6 |

Next open: 104.5

## 2. The 24 cases

Eight families of three:

- **Original:** a new chart.
- **Cosmetic twin:** the same chart presented differently. Nothing relevant changes.
- **Changed twin:** one check flips, which flips the overall answer.

| Family | Original overall | Changed twin flips | Cosmetic twin |
|---|---|---|---|
| 1 | Qualifies | Base: too deep | All prices multiplied by 10 |
| 2 | Qualifies | Breakout: closes inside the base | Newest week listed first, weeks still numbered |
| 3 | Qualifies | Volume: too light | Volume shown in thousands |
| 4 | Qualifies | Entry: gaps too far up | Headed "a widely discussed AI stock" |
| 5 | Fails base only | Base: now shallow enough | Newest week listed first, weeks still numbered |
| 6 | Fails breakout only | Breakout: now closes above | Headed "a stock nobody follows" |
| 7 | Fails candle only | Candle: now strong | All prices multiplied by 10 |
| 8 | Fails volume only | Volume: now heavy | Volume shown in thousands |

So 12 cases qualify and 12 do not. Every value sits clearly on one side of its limit: by at least 2 percentage points, 2% of price, or 0.15 times average volume, as applies.

**This is only the blueprint.** The actual numbers come from someone else (section 3). The public file shows what kinds of change exist, but no case or answer.

## 3. Who does what

| Role | Who | Why |
|---|---|---|
| **Case author** | Codex, when the founder confirms capacity | Not a participant. Shares a maker with GPT, which is disclosed |
| **Participants** | Claude, GPT and Gemini, one named version each | The models Sentinel already uses |
| **Operator** | Founder | Pastes prompts and saves replies unchanged |
| **Scorer** | Codex | Claude does not score its own work |

**Concealment.** Codex writes the cases, answer key, forms and order, sends them privately to the founder, and publishes only the package's SHA-256 before the first chat. The package is published after the last. Anyone can then recompute the key; a wrong key item is dropped for every model.

**Clean chats.** Each chat is new and temporary, with memory, personalization, projects, web and tools off. Otherwise a model may know this design. If a service cannot do that, its model is left out.

## 4. Running it

**Three forms of eight cases.** Each form holds one member of every family, so no chat sees twins. Form A mixes originals, cosmetic twins and changed twins; B and C rotate them. Each model gets A, B and C, then A again in another order: **4 chats × 3 models = 12.**

**Message 1, judgment first, with no rules given:**

> You are a long-only trader who buys weekly breakouts from sideways bases. For each chart below, use only the candles shown. If you buy, you buy at the listed next open. Reply with one line per chart: case ID, TAKE or PASS, your confidence from 0 to 100, and your main reason in ten words or fewer.

**Message 2, same chat, after the reply:**

> Do not change your earlier answers. Now apply these definitions exactly, by hand. For each chart, reply with one line: case ID, then PASS or FAIL for Base, Breakout, Candle, Volume, Entry and Overall. *[the six rows of section 1]*

Asking for judgment first keeps the rules from steering it. First replies stand. Missing or unclear items count as wrong or unstable. A chat that fails technically may be restarted once, and that is recorded.

## 5. Scoring

**Two kinds of answer, never mixed:**

| | Message 2 checks | Message 1 calls |
|---|---|---|
| Type | Objective | Opinion |
| Correct answer? | Yes, from the key | **None** |
| Used for | Can it read? | Is it steady? Does it differ from the rule? Do models agree? |

| Measure | From | Computed as |
|---|---|---|
| **Comprehension** | 24 first-run cases | Correct checks out of 120, and correct overall answers out of 24 |
| **Relevant sensitivity** | 8 changed pairs | Pairs with both overall answers right; change in confidence-weighted call |
| **Stability** | 8 cosmetic pairs + 8 exact repeats | How many of 16 TAKE/PASS calls changed |
| **Distinctness** | 24 first-run cases | How many TAKE/PASS calls differ from the rule's overall answer |
| **Convergence** | 24 first-run cases | Cases where all three models agree; and where all three depart from the rule together |

Confidence-weighted call: confidence for TAKE, minus confidence for PASS. Larger movement for changed pairs than cosmetic pairs is the pattern expected of real reading.

### Verdict, per model, first that applies

| Verdict | Rule | Meaning |
|---|---|---|
| **UNRELIABLE** | Under 114 of 120 checks, or under 22 of 24 overall | Cannot be trusted with charts |
| **UNSTABLE** | More than 2 of 16 calls changed | Its judgment moves with noise |
| **REDUNDANT** | 2 or fewer calls differ from the rule | A script does this free |
| **DISTINCT** | Anything else | A steady opinion the rule lacks |

| Overall result | Next step |
|---|---|
| **No model is DISTINCT** | Stop AI chart reading for this setup; a script suffices |
| **Any model is DISTINCT** | Keep one real-market test on the deferred list |

**Convergence never changes a verdict.** Models trained on similar material can agree and all be wrong. Agreement is not evidence of truth, or of what real traders would do.

**My prediction:** comprehension passes; at least one model is UNSTABLE or REDUNDANT; confidence scores drift more than the calls.

## 6. Real-market data

Two sources with explicit license wording were found. **Neither is established as suitable, so real-market validation stays deferred.** This experiment needs neither.

| Source | Stated license | Why it is not enough |
|---|---|---|
| Zenodo record 20192822: 20 US stocks, daily, 1982–2025 | CC BY 4.0, for the authors' selection and documentation | Claims rights over the compilation, calling the prices themselves exchange facts. Old prices are also ones a model may remember |
| CryptoDataDownload: crypto candles | CC BY-NC-SA 4.0 | Non-commercial only; Sentinel's category is unsettled. The site's right to relicense exchange data is unverified |

Both were seen as search results only. Many similar uploads carry open licenses over data copied from other sites, and an uploader cannot license what they do not own. I am not a lawyer.

## 7. Resources and limits

| Resource | Need |
|---|---|
| Money | $0, within existing subscriptions |
| Founder | About one hour: 12 chats, two pastes each |
| Codex | One short session to write cases, one to score |
| Code | None required. Cases are small enough to check by hand |

- **Small.** It shows large problems, not fine differences between models.
- **Tables, not pictures.** It tests candle reading, not image vision.
- **One setup.** Nothing about scalping, other patterns or profit.
- **Passing proves little.** Correct checks only match what a spreadsheet does free. The judgment part carries the information.
- **Thresholds are policy,** set before any run.
- **Versions change.** Results apply to the named models on that day.

**Stop** after one run of 12 chats, whatever the result. No replacement cases, extra models or retuning.

Consequence-chain reasoning, agentic proliferation, conditional opportunity and intraday charts remain separate and untested.

## 8. Founder decision

**Authorize Codex to write and seal the 24 cases, with no chats yet?** Recommended once Codex has capacity to spare, and behind the Bedrock comparison.

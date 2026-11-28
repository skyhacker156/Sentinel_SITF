# C001: Event-ledger verification

**Original:** `originals/SL-MI-001-E001_initial_record.md`, SHA-256 `75af08fec88f1fa5f3a96d6112f09c33f194325c5a4b0d78ffe080da37f72d09`. Unmodified.
**Checked:** 2026-11-28 UTC, by Claude, via web retrieval (model-mediated page reads; quotes are short and exact as returned).
**Times:** ET = EST (UTC−5) throughout the window.

## Per-event status

| ID | Ledger claim | Primary evidence found | Status | Correction / refinement |
|---|---|---|---|---|
| E01 | Nov 8: board announces investigation in light of reporting | nvidianews.nvidia.com statement, dated Nov 8 2026: an independent investigation "in light of recent reporting" that Huang was the target of a foreign intelligence effort. Committee of independent directors with outside counsel. | **VERIFIED** (date); time UNVERIFIED | Nov 8 2026 is a **Sunday**, so the first session able to react is Mon Nov 9. The statement also says the board "has confidence in Jensen". |
| E02 | Nov 11 event; published Nov 12 08:48 | SEC 8-K 0001045810-26-000082: period of report 2026-11-11; **EDGAR acceptance 2026-11-12 08:52:41 ET (13:52:41Z)**. Items 5.02, 9.01. Resignation accepted, effective immediately; Kress interim CEO and stays CFO; Harvey C. Jones named Chair. The 8-K does not mention the investigation. | **VERIFIED** | Earliest documented availability is still 08:48 ET (Stifel newswire, as in the original, not re-checked); EDGAR acceptance is 08:52:41. Both are pre-market. Add "Jones appointed Chair" to the ledger. |
| E03 | Nov 16: President expresses support for return; by 11:35 | Investing.com article, byline "By Reuters", published "Nov 16, 2026, 11:35 AM" (timezone not shown). Quote: "I would certainly not mind seeing that." | **UNVERIFIED (corroborated)**: Reuters via a secondary carrier; timezone not shown | Treat 11:35 as ET-probable, not established. Original Reuters timestamp still needed. |
| E04 | Nov 17 results after close; scheduled 16:20; revenue $115.8B +103% | Nvidia IR release: dateline Nov 17 2026 (GLOBE NEWSWIRE), **no time shown**; revenue $115.8B, +103% YoY; Q4 outlook $130.0B ±3%; call at 5 p.m. ET. | **VERIFIED** (figures, call time); release time 16:20 UNVERIFIED | Consensus found in secondary sources (not verified): revenue about $108.7–108.8B, EPS $2.47 (Constellation Research; Benzinga). That is material for a surprise measure later; not computed here. |
| E05 | Chair says board does not intend reinstatement; utterance time unverified | **Earnings-call transcript (Motley Fool, carried on Nasdaq.com):** Jones said the board "does not intend to reinstate Jensen as CEO". A second transcript (singjupost) and Guru3D place it in Jones's **opening remarks at the start of the call**. Fortune article published 7:13 PM ET. FourWeekMBA's live update, 22:18Z (17:18 ET), reports the board says it will not reinstate. | **VERIFIED** (content, from transcript); time **bounded**: after 17:00 ET (call start), reported by 17:18 ET | **Replace the Screwstreet source with the Motley Fool/Nasdaq transcript.** Utterance window: 17:00–17:18 ET (22:00–22:18Z), after-hours, during the opening remarks. |
| E06 | Nov 22 reinstatement; published Nov 23 08:55; government input; investigation ongoing | SEC 8-K 0001045810-26-000090: period 2026-11-22; **EDGAR acceptance 2026-11-23 08:57:54 ET (13:57:54Z)**; Huang reinstated as President and CEO, effective immediately. The **8-K body** does not mention government input or the investigation. The **IR press release** (Ex. 99.1, dated Nov 23, no time) says the board "received input from senior levels of the United States government"; the committee's investigation "will proceed to conclusion"; Huang is also restored as a board member; Jones remains Chair. | **VERIFIED** | Attribute "government input" and "investigation ongoing" to the **press release / Ex. 99.1**, not the 8-K body. Earliest availability 08:55 ET (Stifel, not re-checked) vs EDGAR 08:57:54. Both pre-market. |

## Events missing from the ledger (leads; status shown)

These fall inside the study window and can confound attribution. None is added to the original. They are listed for GPT's methodology.

| Date | Event | Evidence | Status |
|---|---|---|---|
| Nov 5–6 | Huang admits infidelity in a letter to staff; congressional questions begin | letsdatascience.com timeline; WSJ reported, per Webull | UNVERIFIED |
| Nov 5 | Market-wide AI-chip selloff: NVDA −9.3%, AMD −17.3%, QCOM −9.5% (weak outlook), S&P 500 −4.4% | Trefis | UNVERIFIED. Matters for the start of the estimation window. |
| Nov 16 | **BIS interim final rule, "Addressing Remote Access to Advanced Semiconductors"** (new EAR §744.24); NVDA −3.5% and AMD −5.0% pre-market | **bis.gov press release dated Nov 16 2026 (primary)**; law-firm summaries; Federal Register publication expected Nov 19 | **VERIFIED** (release date). A sector-wide regulatory shock on the same day as E03. |
| Nov 16 | CNBC source report: board not considering Huang's return | cited by stockanalysis.com and FourWeekMBA | UNVERIFIED |
| Nov 17 | **Huang's own statement on X that he "would be honored" to return**, intraday about 11:19–11:39 ET; FourWeekMBA cites Nasdaq minute data for a $150.45→$155.35 move, 10:52–11:19 ET | Fortune (12:01 PM ET), multiple outlets; FourWeekMBA update 16:39Z | UNVERIFIED (time); content widely corroborated. **Regular-session event, so it can be tested on 5-minute bars.** |
| Nov 17 | House Foreign Affairs Committee: Huang and Nvidia agree to appear | cited by stockanalysis.com | UNVERIFIED |
| Nov 17 | Nvidia hires Heidrick & Struggles for CEO search (WSJ 18:05Z; confirmed by Jones on the call) | transcript; MarketBeat | VERIFIED (transcript) |
| Nov 19 | Anthropic IPO listing date (market-wide AI event) | Stocktwits preview, Nov 13 | UNVERIFIED |
| **Nov 20** | **NVDA −14.0% (145.98→125.53), the largest move in the window, has no event in the ledger.** Searches found no documented cause; results conflate it with Nov 20 **2025**. | none | **OPEN GAP** |

## Search-hygiene warning

Searches for November events regularly return **2025** articles: Nvidia reported fiscal Q3 2026 on Nov 19 2025, and there was a Black Friday session on Nov 28 2025. Every sourced claim must be checked for year.

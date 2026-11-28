# SL-MI-002: Incremental Intelligence Value. Methodology memorandum

**Dispatch:** SITF Strike 003 | **Author:** Claude (Methodology Lead) | **Date:** 2026-11-27 | **Activation:** NONE
**Status:** draft for one independent review round (Gemini challenge, GPT reconciliation). Not frozen.
**Boundaries kept:** no Stage A evidence used or referenced; no EAR change; no Stage B; no orders; no expenditure; no new intelligence-engine architecture.

Claim labels: **[OBS]** observed in a cited source · **[COMP]** computed, reproducible · **[DER]** derived by stated reasoning · **[ASM]** assumed for a stated purpose · **[COND]** holds only if a named condition holds · **[UNV]** unverified.

---

## 0. Position in one paragraph

The NVDA case (SL-MI-001-E001) cannot test H0. It is one outcome-selected event, every historical assessment of it is hindsight-contaminated, and N=1 has no power. **[DER]** Any credible answer must come from **prospective, mechanically selected, pre-committed** event records scored against a market-only baseline. At realistic effect sizes that takes **about 200 events**. [COMP, §6] The design therefore makes an **event-level predictive endpoint** primary and treats economic P&L as descriptive until the sample is large. It also adds one baseline the dispatch did not name: the market's **own initial reaction** to the event. Beating SMA-20/50 is a low bar; beating "what the price already did" is the actual mission question. [DER] Founder approval is needed for that deviation (§2.3).

---

## 1. Prior-art findings (ADOPT / ADAPT / DEVELOP / DEFER)

| Area | Established approach | Classification | Use here |
|---|---|---|---|
| Event studies | Market-model abnormal returns with a pre-event estimation window (MacKinlay 1997; Boehmer–Musumeci–Poulsen 1991 test) [ASM: standard references, not re-fetched] | **ADOPT** | AR = r_i − β·r_SPY, β from 60 prior daily sessions. Already planned in E001. |
| Forecast comparison | Diebold–Mariano loss-differential test; for nested models, Clark & West (2005/2007) adjust the larger model's MSPE for the finite-sample noise that parameter estimation adds; it is the standard choice in economic applications | **ADOPT** (DM on per-event losses) | **[DER]** Our comparators have **no estimated parameters**: every rule and threshold is fixed before data. The estimation noise Clark–West corrects for is absent, so a plain paired loss-differential test on fixed forecasting methods is appropriate, with Clark–West kept as a robustness check. |
| Multiple testing | Harvey, Liu & Zhu (2016, RFS 29(1)): given extensive data mining, a new factor should clear t > 3.0 rather than 2.0. White's Reality Check / Hansen SPA for comparing many variants. | **ADOPT** | One primary endpoint. Any exploratory pattern found later must clear t > 3 **and** replicate prospectively. |
| Backtest overfitting | Deflated Sharpe ratio (Bailey & López de Prado 2014, JPM 40(5)) corrects for selection under multiple testing and non-normal returns; probability of backtest overfitting via combinatorially symmetric cross-validation (Bailey, Borwein, López de Prado & Zhu, J. Comp. Finance 2017) | **ADOPT if >1 variant; DEFER at N=1** | Pre-register a single B and C rule. Every later variant is logged and counted as a trial. |
| LLM lookahead | Glasserman & Lin (2023, arXiv 2309.17322): an LLM analysing news from inside its training window already knows what followed (look-ahead bias). A separate "distraction" effect from general company knowledge persists out of sample. Mitigation: anonymise company identifiers. | **ADAPT** (only for any retrospective branch) | The prospective design avoids training contamination by construction. Distraction is not avoided, so it is measured (§8, R7). |
| Point-in-time LLMs | Models trained only on text available up to each date remove leakage by construction: Kelly, Malamud, Schwab & Xu (NBER w35247 / arXiv 2607.11889, monthly checkpoints 2013–2024); He, Lv, Manela & Wu, ChronoBERT/ChronoGPT (arXiv 2502.21206), who find lookahead bias modest in a next-day returns application. Benchmark: Look-Ahead-Bench (arXiv 2601.13770). | **DEFER** | Needed only to make retrospective tests admissible. Needs compute and setup; it is the main candidate if a retrospective branch is ever activated. |
| News analytics | Tetlock (2007) media tone; Lopez-Lira & Tang (2023, arXiv 2304.07619) on LLM return prediction. Commercial: RavenPack, Bloomberg event feeds. Open: GDELT 2.0, updated every 15 minutes, whose Mentions table records each article's publication timestamp. | Commercial **DEFER** (no expenditure); GDELT **ADAPT** | GDELT as an independent "first documented disclosure" check. Its 15-minute granularity caps timestamp precision at 15 minutes [DER]. |
| Primary disclosure timestamps | SEC EDGAR acceptance datetime (machine-readable, second precision) | **ADOPT** | Verified working in Strike 002 (E02 08:52:41, E06 08:57:54 ET). [OBS] |
| Calibration / scoring | Brier score with Murphy decomposition (reliability / resolution / uncertainty); proper scoring rules (Gneiting & Raftery 2007) [ASM] | **ADOPT** (scikit-learn `brier_score_loss`, `calibration_curve`) | Calibration is reported as the Brier reliability term, not as a separate metric, so it is not double-counted. |
| Transaction costs | Implementation shortfall (Perold 1988) [ASM] | **ADAPT** | Fixed conservative cost schedule plus fill at the next bar's open (§3). |
| Point-in-time backtesting | Event-driven backtest engines (vectorbt, backtrader, zipline-reloaded) | **DEVELOP (minimal)** | A ~50-line pandas replay is easier to audit than a framework's fill model. It must be written **independently of the SL-PT-001 Stage A harness**, which stays under custody. |
| Pre-registration | OSF / AsPredicted | **ADAPT** | Public GitHub push as the timestamp anchor; OpenTimestamps proofs **upgraded to completed**, not left pending. |

**Prior-art conclusion [DER]:** nothing here needs inventing. The only DEVELOP item is a small replay script, built separately to keep the custody boundary intact.

---

## 2. Minimum viable experimental design

### 2.1 Unit and selection rule (fixed before any outcome)
- **Unit:** one *event* = one qualifying EDGAR filing for an instrument in the frozen universe. [ASM]
- **Qualifying filings:** Form 8-K Item 2.02 (results) or Item 5.02 (officer/director changes), plus any 8-K for which the company also issues a press release. Mechanical, primary-timestamped, and not chosen for outcome. [DER]
- **Universe:** S&P 100 constituents as listed on the freeze date, with the list hashed and committed. [ASM: enough event rate; §6 gives the count needed]
- **Every** qualifying filing is logged, **including ones not assessed**. A missed assessment counts as an abstention, never a silent omission.

### 2.2 Timing
- **t_disc:** EDGAR acceptance time, or an earlier verified newswire time if one exists.
- **t_e (earliest eligible decision):** max(t_disc, t_receipt, t_interp_done, t_commit), rounded **up** to the next 5-minute bar close. The fill is at the **following** bar's open.
- **Horizon H:** fixed at the close of the first full regular session after t_e (one session). [ASM: single pre-registered horizon; others are descriptive only]
- **Sessions:** extended-hours bars are used for the signals of A and A′ and for scoring. Fills in extended hours carry the higher cost tier.

### 2.3 Comparators (all use the same capital, timing, costs, horizon and long/flat action set)

| ID | Name | Rule |
|---|---|---|
| **A** | SMA-20/50 (dispatch reference) | Long if SMA20 > SMA50 on 5-minute bars completed at t_e, else flat. Forecast probability p_A = the frequency of AR(t_e,t_e+H) > 0 given A's state, estimated **once** on the pre-period and then frozen. |
| **A′** | Initial-reaction baseline (**proposed addition**) | Direction = sign of AR(t_0, t_e), where t_0 is the last bar close before t_disc. p_A′ is frozen the same way. Captures "information already in prices" at decision time. |
| **B** | Intelligence-only | From the prospective record: forced lean ℓ ∈ {+1, −1}, probability p ∈ [0.5, 1], abstain flag. Long if ℓ = +1, p ≥ 0.60 and not abstaining; else flat. Forecast = p toward ℓ; an abstention scores as the record's p, not 0.5. |
| **C** | Combined (predetermined) | Equal to A outside event windows. Inside [t_e, t_e+H]: B's decision when B is active (p ≥ 0.60, not abstaining), otherwise A's. **C differs from A only where B acts**, so any difference is attributable to B's activations. [DER] |
| **D** | Passive | Hold the instrument (and SPY separately) over the same windows. |
| **E** | No action | Flat; zero return, zero cost. |

**Deviation requested:** make **C vs A′** the primary comparison and **C vs A** secondary (Holm-corrected, 2 tests). Without A′, a B that merely restates the opening move would "beat" SMA while adding nothing beyond prices. [DER] If the founder declines, A stays primary and this weakness is recorded as R3.

**The NVDA case's role:** a plumbing and calibration rehearsal only, labelled **CONTAMINATED**. It never enters the evaluation sample.

---

## 3. Equivalence conditions

- Starting state: flat, notional 1.0 per event window (event-level returns, no compounding across events).
- Information: a rule may use only bars **completed** at t_e. The scorer asserts `max(bar_end) ≤ t_e` for every input.
- Costs [ASM, conservative]: 5 bp per side in the regular session, 20 bp per side in extended hours; no borrow (long/flat only).
- Data: one acquired provider file (Strike 002), reconciled against a second source on daily closes before scoring.
- Same horizon H, same fill rule and same cost schedule for A, A′, B, C and D.

---

## 4. Measurement set

**Predictive metrics (event-level; primary sits here).** Outcome y_i = 1[AR_i(t_e, t_e+H) > 0].

| # | Measure | Definition | Required observations | Baseline comparator | Limitations | Becomes invalid when |
|---|---|---|---|---|---|---|
| **P1 (PRIMARY)** | Incremental Brier differential | Δ̄ = mean_i[BS(p_A′,i) − BS(p_C,i)], BS = (p − y)². Tested two-sided by a paired permutation test (sign-flip, clustered by date) and a DM test with date-clustered SE. | p from each comparator; y_i | A′ (secondary: A) | Insensitive to the size of moves; binary target | n < 150 admissible events; more than 10% of records committed late (§7) |
| P2 | Calibration | Reliability term of the Murphy decomposition of BS(p_B), in 5 bins | p_B, y | climatological 0.5 | Coarse at small n | any bin with n < 10 (merge bins) |
| P3 | Redundancy | Agreement rate of ℓ_B with sign(A′), and the partial correlation of ℓ_B with y given A′ | ℓ_B, A′ direction, y | — | Diagnostic only; **not a success metric** | — |
| P4 | Confusion matrix (activated events) | Counts of TP, FP (**false activation**), TN, FN; **missed opportunity** = events with abs(AR) > 2σ_i where B abstained or was wrong | ℓ_B, abstain flag, y, σ_i (pre-event daily vol) | — | Reported **once**: hit rate, false activation and miss rate are partitions of the same matrix and are not tested separately | — |
| P5 | Abstention effectiveness | Brier score of B's forced lean on abstained events vs on activated events | Forced lean on **every** record | — | Requires the forced lean field | Leans missing |

**Timing metrics.**

| # | Measure | Definition | Limitations | Invalid when |
|---|---|---|---|---|
| T1 | Detection latency | L_i = t_e − t_disc (minutes) | Dominated by human pace in the manual protocol, and that is the honest measurement | t_disc unverifiable (event admissible for daily resolution only) |
| T2 | Remaining opportunity | RO_i = AR(t_e, t_e+H) / AR(t_0, t_e+H), reported as a median | Unstable when the denominator is small | abs(AR(t_0, t_e+H)) < 0.5σ_i (excluded, count reported) |

**Economic metric (descriptive until powered).**

| # | Measure | Definition | Limitations | Invalid when |
|---|---|---|---|---|
| E1 | Incremental net hypothetical return | mean_i[r_C,i − r_A′,i] after costs; also C − A, C − D, C − E; block-bootstrap CI by date | Underpowered at this n. **HYPOTHETICAL**: never realised P&L, losses avoided or gains. | fewer than 50 activated events |

**Double-counting controls [DER]:** calibration lives inside Brier (P2 is a decomposition of P1's component, not a second test). P4 is a single table. Only P1 carries inference; everything else is descriptive.

---

## 5. Prospective intelligence record format

The machine-readable template is `PROSPECTIVE_RECORD_TEMPLATE.json`. Rules:

1. **One file per event:** `records/<EVENT_ID>.json`, canonical JSON (sorted keys, UTF-8, `\n`).
2. **Commitment:** compute the SHA-256 of the file, git commit, **push to the public repo before t_e**. Evidence of the commit time is GitHub's server-side push record plus an OpenTimestamps proof upgraded to a Bitcoin attestation. **The git author date alone is not evidence**: it is self-asserted.
3. **Append-only:** outcomes go in `outcomes/<EVENT_ID>.json`, referencing `record_sha256`. Records are never edited. A correction is a new record with `supersedes`, and **the original is still the one scored**.
4. **Required fields:** event identity (ticker, CIK, accession number, items); the timestamps of §7 with their source and uncertainty; source evidence (URLs plus SHA-256 of the fetched filing text); the market state at receipt (last completed bar, A state, A′ direction); **competing interpretations** (at least 2, each with a lean); forced lean, probability, abstain flag; invalidation conditions; horizon; model identity (provider, model id, temperature, prompt-template hash); interpreter (human / model / both).
5. Unsuccessful, ambiguous and contradictory records are scored exactly like the others. Selective exclusion invalidates the run.
6. The record confers **no execution authority**. (`"activation": "NONE"` is a required constant.)

---

## 6. Falsification and stopping criteria

- **Sample:** stop at **n = 200 admissible events** or on **2027-06-30**, whichever comes first. [ASM: calendar cap] Power basis: with a two-sided test (so H2 gets equal consideration), detecting a 60% vs 50% hit rate at α = 0.05 and 80% power needs **n ≈ 194**; 55% needs ≈ 783; 65% ≈ 85. [COMP]
- **Smallest effect of interest (SESOI):** Δ = 0.010 Brier, which is what a calibrated 60%-accurate forecaster earns over 0.5. [COMP]
- **Decision rules on P1, one analysis at stop, no interim looks:**
  - 95% CI entirely within ±0.010 → **H0 retained, branch CLOSED** for this universe, selection rule and horizon (equivalence).
  - CI excludes 0 in C's favour → **H1 supported, conditionally.** No operational claim until a **fresh prospective replication** of the same size passes.
  - CI excludes 0 against C → **H2 supported**, recorded with equal prominence.
  - Otherwise → **inconclusive**: report the CI; extending requires a new pre-registration, not an extension of this one.
- **Procedural falsification:** more than 10% of records committed after t_e, or any edit to a committed record → **protocol failure**, run void.
- E1 (economics) **never** decides H0, H1 or H2 in this study.

---

## 7. Intelligence availability and timestamp admissibility

| Timestamp | Field | Source of truth | Typical uncertainty |
|---|---|---|---|
| Event occurrence | `t_event` | Filing text ("on Nov 11…") | Date only, often |
| First documented public disclosure | `t_disc` | Earliest of EDGAR acceptance / verified wire time / GDELT mention | seconds (EDGAR); 15 min (GDELT) |
| Source publication | `t_pub` | The specific source used | as shown; **timezone must be shown** |
| System receipt | `t_receipt` | Local clock when fetched (UTC, NTP-synced) | seconds |
| Interpretation complete | `t_interp_done` | Model or human finish time | seconds |
| Commitment | `t_commit` | GitHub push record / OTS | seconds / ~hours (OTS) |
| Earliest eligible decision | `t_e` | Derived, §2.2 | bar-rounded |
| Market observation / outcome | `t_obs`, `t_e+H` | Provider bars | bar label convention recorded |

**Admissibility rules [DER]:**
- Use the **upper bound** of any uncertain interval for t_e. Uncertainty can only delay a decision, never advance it.
- A source time without a timezone is inadmissible for intraday timing. Strike 002's E03 (Investing.com "11:35 AM", no timezone) is the worked example.
- **Any assessment generated after the outcome window opened is inadmissible as evidence, whatever the model's training cutoff.** Context contamination is as disqualifying as training contamination. Example: this memo's author has read the full NVDA outcome sequence in-session, so any NVDA "assessment" it now produces is hindsight.

---

## 8. Principal methodological risks (adversarial pass, §10 of dispatch)

**Could this design look successful when intelligence adds nothing?** Yes, through R1–R5 unless corrected:

| # | Weakness | How it fakes success | Smallest defensible correction |
|---|---|---|---|
| R1 | Hindsight / lookahead | Assessment written after the move | Public push before t_e; late records counted and capped at 10% (§6) |
| R2 | Event selection | Only "interesting" events assessed | Mechanical EDGAR rule; every filing logged; unassessed = abstain |
| R3 | Benchmark inadequacy | B echoes the initial price reaction and beats a slow SMA | A′ initial-reaction baseline as primary (§2.3) |
| R4 | Volatility timing, not information | Going flat in high-vol windows "avoids losses" | Placebo comparator: permute ℓ_B across events, keeping activation times (the P1 permutation test does this) |
| R5 | Multiple testing / forking paths | Many horizons, thresholds and prompts tried; best reported | One primary endpoint, one horizon, one θ, frozen prompt hash; variants logged as trials (DSR if >1) |
| R6 | Model training contamination | Model knows the outcome | Prospective only; retrospective branch DORMANT pending point-in-time models |
| R7 | Distraction effect | General company knowledge biases leans | Descriptive split by company size (Glasserman–Lin find it strongest for larger firms) |
| R8 | Information leakage in replay | Bars after t_e used | Scorer assertion `max(bar_end) ≤ t_e`; scorer does not import assessment code (oracle independence, per the CBV lesson) |
| R9 | Correlated model errors | Several LLMs "agree", read as confirmation | Ensembles count as one source; agreement is never an input to p |
| R10 | Subjective classification | Human tweaks leans after reading the tape | Model output stored verbatim; any human override is a separate logged arm (B_h), never merged into B |
| R11 | Confounding / clustering | Same-day market shocks shared by many events (cf. the BIS rule on Nov 16) | Market-adjusted AR; date-clustered inference; SPY-only days reported |
| R12 | Nonstationarity | One season's regime | Results bounded to the collection window; replication must be in a different period |
| R13 | Unrealistic execution | Extended-hours fills at mid | Next-bar-open fill, higher extended-hours cost tier, no fills on bars with zero volume |
| R14 | Unsupported causal attribution | "Intelligence caused gains" | Claims limited to predictive incremental value; no causal language in findings |
| R15 | Data error | Bad provider bar drives an outcome | Two-source reconciliation of daily closes (Strike 002 method) before scoring |

---

## 9. Relationship to previous Sentinel research (§11)

| Line | Retained? | Justification |
|---|---|---|
| Transfer entropy / conditional TE | **Method retained, construct CLOSED** | The earlier headline TE figure traced to a hardcoded stub. Fresh cross-TE tests found no out-of-sample effect. Retained: pre-registered parameters, shuffle nulls, chronological out-of-sample splits. CTE as a redundancy measure is DORMANT: it needs dense series, and the unit here is sparse events. |
| Four-factor consensus | **CLOSED as predictor** | The Track B panel was a powered negative (0/6 walk-forward blocks positive). Retained: cost-adjusted minimum-effect threshold and the powered-falsification stopping rule, which become this memo's SESOI and §6 rules. |
| Multi-model ("A-Team") consensus | **CLOSED as evidence** | Model agreement is not independent verification (dispatch §12; R9). DORMANT idea: whether inter-model disagreement predicts when abstention helps. |
| Claim-Bounded Verification | **ADOPT as reporting discipline** | Claims bounded to evidence; oracle independence (the scorer separate from the interpreter), from the CI-005/EW-004 lesson that self-consistency is not correctness. |
| Phoenix A information accretion | **ADOPT** | Append-only records, originals immutable (already in SITF README). |
| SITF historical intelligence architecture | **Not used** | SITF README rule: nothing migrated from archival SITF. |
| "Sentinel surviving core" | **UNVERIFIED** | Not characterised in materials available to me; no relationship asserted. |

---

## 10. Outstanding data dependencies

| Dependency | Status | Needed for |
|---|---|---|
| 5-minute bars incl. extended hours, frozen universe | **BLOCKED** (Strike 002); the founder-run pull script exists | A, A′, scoring |
| Daily bars, 60+ sessions before each event | BLOCKED (same route) | β, σ_i, the frozen p_A / p_A′ maps |
| EDGAR filing index + acceptance timestamps | **Available** [OBS, Strike 002] | Selection rule, t_disc |
| GDELT mentions | Available, untested here | Cross-check of t_disc |
| Public timestamp anchor | GitHub push available; OTS upgrade procedure to be confirmed | Commitment evidence |
| Frozen S&P 100 list | To produce at freeze | Universe |
| Model API for interpretation | Founder's existing access [ASM] | B |

---

## 11. Smallest next empirical action

**One prospective record, end to end, on the next qualifying filing in the universe.** That means: fetch the filing, write the record from the template, push it before t_e, then score it at t_e+H with the independent scorer. The observable result is **whether the protocol can be executed on time**, with T1 latency measured. This is the precondition for everything else and costs nothing.

Before that record, three freeze items are needed: (i) the universe list hash; (ii) the prompt template hash and θ = 0.60; (iii) the founder's decision on A′ as primary.

Expected event rate [ASM]: the late-January to February 2027 earnings season gives about 100 Item 2.02 filings for the S&P 100. Reaching n = 200 probably needs two seasons plus Item 5.02 filings, consistent with the 2027-06-30 cap.

---

## 12. Research branches and orbital classification

| Branch | Class | Market link | Evidence for investigating | Testable? | Incremental knowledge | Closes when |
|---|---|---|---|---|---|---|
| SB-1 Prospective incremental test (C vs A′/A) | **ACTIVE** | Direct | The mission question; prior art says it is open and contamination-prone | Yes (§6) | Whether intelligence adds anything beyond prices | §6 decision rule fires |
| SB-2 Intraday data acquisition | **SUPPORTING** | Direct | Strike 002 blocker | Yes | Enables A/A′/scoring | Data acquired and reconciled |
| SB-3 Timestamp provenance (EDGAR/GDELT) | **SUPPORTING** | Direct | Strike 002 found minutes-level discrepancies | Yes | Admissibility | Procedure frozen |
| SB-4 NVDA E001 rehearsal | **SUPPORTING** (plumbing only) | Direct | Existing data and ledger | Plumbing only | Pipeline correctness, not evidence | Rehearsal runs end to end |
| SB-5 Point-in-time-LLM retrospective | **DORMANT** | Direct | Kelly et al., ChronoGPT exist | Yes, with compute | A larger n quickly | Activated only if SB-1 is inconclusive and the founder funds compute |
| SB-6 Anonymised retrospective (Glasserman–Lin) | **DORMANT** | Direct | Published method | Partially (distraction persists) | Bias size estimate | As SB-5 |
| SB-7 BTC cross-market | **DORMANT** | Direct | Dispatch secondary | No event-selection rule for crypto yet | — | A mechanical crypto event rule is proposed |
| SB-8 TE/CTE redundancy | **CLOSED** (tested scope) / DORMANT for dense data | Direct | Prior nulls | Yes | Little at event level | — |
| SB-9 Four-factor consensus | **CLOSED** | Direct | Powered negative | — | — | — |
| SB-10 Inter-model disagreement → abstention | **DORMANT** | Indirect | No evidence yet | Yes, inside SB-1 data | Abstention policy | SB-1 shows that abstention matters |
| SB-11 Tick-level information arrival | **DORMANT** | Direct | Microstructure literature | Needs paid tick data | Sub-bar latency | Expenditure approved |
| SB-12 Optimising SMA/B/C parameters | **CLOSED by restriction** | — | Dispatch §5 forbids it | — | Overfitting risk only | — |

---

**Model consensus is not verification.** This memo is one model's design and is **not frozen** until the Gemini challenge and GPT reconciliation are done. It confers no activation.

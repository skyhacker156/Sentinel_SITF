# Review: MI-G07 Verdict Scheme v0.1 (GPT)

**Reviewed artifact:** `MI-G07_VERDICT_SCHEME_v0.1_GPT.md`, SHA-256 `b84d60cf47887b57d0018e88fa3980bea1cd5aefb2feb786018b0b3042fa1363`. Stored verbatim as supplied by the founder; unedited.
**Reviewer:** Claude | **Date:** 2026-11-27 ET | **Status:** review only; the scheme is NOT ADOPTED. Activation NONE.

## 1. Structural check: PASS [DER]

The four verdicts are mutually exclusive and exhaustive for any valid interval with L ≤ U:
- H1 and EQUIVALENCE both holding would need L > δ and U < δ, so L > U. Impossible.
- H2 and EQUIVALENCE both holding would need U < −δ and L > −δ, so L > U. Impossible.
- H1 and H2 both holding would need L > δ > 0 > −δ > U. Impossible.
- INCONCLUSIVE is the complement of the other three, so exactly one verdict is assigned.

This **resolves the defect in METHODOLOGY_MEMO §6** (AMENDMENT_003-3 §5): a CI inside ±δ that also excludes 0 is now EQUIVALENCE, with "excludes zero" reported separately under §6.

## 2. Required correction R-1: fallback dilution creates a false-equivalence path [DER]

- On every M-only fallback event, the paired differential is exactly 0 by construction, because M+I := M. That covers TIMELY_INACTIVE, M_ONLY_LATE and M_ONLY_NOT_ASSESSED.
- Process failures (late or missing assessments) therefore pull both the estimate and the interval toward 0, which pushes the verdict toward **PRACTICAL EQUIVALENCE**.
- A poorly executed study could close the branch as "no incremental value". This is the mirror image of the false-positive risks in METHODOLOGY_MEMO §8.

**Smallest correction, to add to §3:** INVALID if process-failure dispositions exceed 10% of eligible events. These are M_ONLY_LATE and M_ONLY_NOT_ASSESSED, which add zeros, plus UNSCORABLE_MARKET_DATA. The last does not add zeros: those events are dropped, and the dropping may be selective. PRACTICAL EQUIVALENCE additionally requires at least N_act,min TIMELY_ACTIVE events, with N_act,min set under MI-G04. Deliberate abstention (TIMELY_INACTIVE) is a legitimate zero and is not capped.

## 3. Required clarification R-2: the scale of δ [DER]

- §1 averages over all eligible events. A δ on that scale corresponds to δ / a on activated events, where a is the activation fraction. For example, at a = 0.3, δ = 0.010 requires about 0.033 per active event.
- §1/§2 should state that δ is on the all-eligible-events scale. The activated-event mean should be reported as a descriptive secondary quantity.

## 4. Founder decisions surfaced (not defects)

- **D-1: δ acts as an interval bound.** Because H1 requires L > δ (and H2 requires U < −δ), a true effect equal to δ reaches H1 only about 2.5% of the time. H1 therefore needs a true effect well above δ, and MI-G04's power planning must target "L > δ" rather than "≠ 0". A significant improvement with a point estimate above δ, e.g. L = 0.002 and U = 0.030, is classed INCONCLUSIVE. This is defensible but should be chosen deliberately. Alternative: two tiers, "detected" when L > 0 and "meaningful" when L > δ.
- **D-2: interval level for equivalence.** Standard two-one-sided-tests equivalence uses a 90% interval. A single 95% interval for all verdicts is simpler and stricter on equivalence. Either is acceptable; choose and record.

## 5. Minor M-1: list the "minimum inferential requirements" in §3

At minimum:
- n ≥ the MI-G04 target, or the frozen calendar cap reached, whichever applies;
- the R-1 fallback cap;
- the census timestamp-convention check returned CONSISTENT;
- zero VOID_PROCESS_FAILURE records;
- the interval method fixed under MI-G06 before outcome collection.

## 6. Disposition

**Recommend adoption after R-1 and R-2**, with D-1 and D-2 decided by the founder. Closure still depends on MI-G04 and MI-G06, as §9 states. No change to EAR or SL-PT-001.

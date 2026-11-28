SL-MI-002 — MI-G07 Verdict Scheme v0.1
Status: Candidate amendment. NOT ADOPTED.
Activation: NONE.
Scope: Confirmatory verdict classification only.
1. Primary estimand
The primary estimand is the population mean paired Brier-loss differential between the frozen market-only comparator M and the frozen intelligence-augmented comparator M+I.
Positive differentials favor M+I. Negative differentials favor M.
All eligible events shall be accounted for under the frozen inclusion, missing-data and fallback rules.
2. Minimum meaningful effect
The provisional smallest effect size of interest is δ = 0.010 Brier-score units.
The final margin must be justified, adopted and frozen before confirmatory outcome collection. It must not be selected or modified based on confirmatory results.
Predictive significance does not establish economic significance.
3. Admissibility gate
Before assigning a scientific verdict, establish compliance with the frozen protocol, commitment requirements, data-integrity requirements, stopping rule and minimum inferential requirements.
A protocol-invalid experiment receives the disposition INVALID. No statistical verdict is assigned.
4. Confidence interval
Let [L, U] be the valid, prespecified confidence interval for the primary paired-loss estimand.
A two-sided 95% interval is proposed. The dependence-aware estimation procedure and minimum inferential requirements remain subject to MI-G04 and MI-G06 closure.
5. Mutually exclusive verdicts
H1 SUPPORTED — MEANINGFUL IMPROVEMENT:
L > δ.
H2 SUPPORTED — MEANINGFUL DEGRADATION:
U < −δ.
PRACTICAL EQUIVALENCE:
L > −δ and U < δ.
INCONCLUSIVE:
All remaining valid intervals, including intervals touching an equivalence boundary without satisfying another classification.
Exactly one scientific verdict shall be assigned.
6. Secondary statistical observations
Whether the interval excludes zero shall be reported separately.
Statistically detectable differences smaller than the minimum meaningful effect do not independently establish meaningful improvement or degradation.
Practical equivalence does not establish an exactly zero effect.
7. Research disposition
Meaningful improvement requires a fresh prospective replication before promotion to a validated predictive capability.
Practical equivalence closes the specific tested hypothesis within its frozen scope.
Meaningful degradation is retained as a negative finding with equal prominence to positive findings.
Inconclusive results do not establish H0. Further confirmatory investigation requires separate justification and preregistration.
8. Claim boundary
All verdicts are bounded to the tested universe, event-selection rule, information sets, model configuration, comparator rules, evaluation horizon and observation period.
No verdict establishes causal attribution, realized profitability, general market superiority or execution authority.
MI-M0 remains excluded from confirmatory inference.
9. Closure dependencies
MI-G04: endpoint-specific statistical power and sample requirements.
MI-G06: dependence-aware confidence interval methodology.
MI-G07: Founder adoption of this verdict scheme and the final minimum meaningful effect.
No modification to EAR or SL-PT-001 is authorized.

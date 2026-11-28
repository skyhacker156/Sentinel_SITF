# Sentinel_SITF: market intelligence research repository

**Owner:** Sentinel Labs LLC (founder: Patrick Sullivan) | **Status:** custody established; no findings yet
**Principle:** accrete evidence, not narrative (Phoenix A, information accretion).

## Mission

SITF studies how external economic and geopolitical events relate to market behavior:
- the event and when information about it became available;
- how that information propagated;
- how the affected asset and the broader market reacted;
- how a deterministic strategy would have responded, and with what outcome;
- whether the event information adds predictive value beyond price history alone.

## Boundaries

SITF is a **read-only research track**:
- no brokerage credentials, orders, execution authority or automated trading;
- no integration with the EAR specification at this stage;
- no access to, copy of, or reference to active SL-PT-001 experimental evidence;
- nothing migrated from the archival `skyhacker156/SITF` repository. Any earlier material is re-sourced from primary evidence, never copied.

## Evidence labels

Every claim carries exactly one label.

| Label | Meaning |
|---|---|
| OBSERVED | read directly from a cited primary source, with the source and retrieval date recorded |
| COMPUTED | the output of a committed script run on committed inputs; reproducible from them |
| DERIVED | follows by stated reasoning from OBSERVED or COMPUTED items, which are cited |
| ASSUMED | taken as true without evidence, for a stated purpose; never a conclusion |
| UNVERIFIED | stated by a source not yet checked against primary evidence, including AI-produced material |
| FALSIFIED | checked and found false; kept, with the evidence that falsified it |

## Rules

1. **Originals are immutable.** Received artifacts are stored byte for byte under a study's `provenance/originals/`, with their SHA-256 in `provenance/REGISTER.md`. They are never edited, corrected or overwritten.
2. **Corrections are separate files** in `provenance/corrections/`. Each names the original (by hash), what it changes, and the evidence for the change.
3. **Every consequential finding** names its supporting evidence and its limitations. A finding with no OBSERVED or COMPUTED support is a hypothesis.
4. **Model agreement is not evidence.** No predictive or causal claim is promoted because several AI models agree with it.
5. **Line endings are preserved** (`.gitattributes`: `* -text`), so stored bytes, and their hashes, are exactly what was received.

## Layout

| Path | Contents |
|---|---|
| `methodology/` | event-study and analysis protocols |
| `studies/<series>/<event>/` | one empirical investigation |
| ├ `data/` | source-bound historical market observations |
| ├ `analysis/` | reproducible computational scripts |
| ├ `findings/` | supported findings and their limitations |
| ├ `hypotheses/` | unverified relationships requiring testing |
| └ `provenance/` | REGISTER.md, originals, corrections, source references, hashes and artifact lineage |

## Studies

| ID | Event | Status |
|---|---|---|
| SL-MI-001-E001 | Nvidia leadership crisis | preliminary artifacts registered; not independently verified |

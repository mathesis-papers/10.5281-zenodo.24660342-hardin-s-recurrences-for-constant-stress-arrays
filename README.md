# Hardin's recurrences for constant-stress arrays

**Authors:** Haobo Ma, Wenlin Zhang

We prove R. H. Hardin's empirical diagonal recurrence (OEIS A235281, revision 9, FORMULA, line 5 of the fixed sequence file) at every positive base index by deriving a closed rectangular count from adjacent-sum profiles and transposition. The minimal orders are seven for the diagonal, three for the width-two slice and six for all wider slices, even on tails. The count proves Colin Barker's formulas for the first two columns and is unchanged for every alphabet maximum M ≥ 3 when the stress is 2M − 2.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24660343](https://doi.org/10.5281/zenodo.24660343)
- Concept DOI: [https://doi.org/10.5281/zenodo.24660342](https://doi.org/10.5281/zenodo.24660342)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [hardin-a235281-diagonal-recurrence](https://mathesis-omega-research.apps.chrono-ai.fun/papers/hardin-a235281-diagonal-recurrence?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Hardin's recurrences for constant-stress arrays. Mathesis, version 2. https://doi.org/10.5281/zenodo.24660343

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/1afc38594e143b1505d735bbb09b9783b3bebb7e/D5/S3/Combinatorics/TraceAvoidingArrays/Recurrence/HardinA235281DiagonalRecurrence.lean#L339) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/1afc38594e143b1505d735bbb09b9783b3bebb7e/D5/S3/Combinatorics/TraceAvoidingArrays/Recurrence/HardinA235281DiagonalRecurrence.lean#L339) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/1afc38594e143b1505d735bbb09b9783b3bebb7e/D5/S3/Combinatorics/TraceAvoidingArrays/Recurrence/HardinA235281DiagonalRecurrence.lean#L339) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.

# Source attribution and licensing

The `upstream/` directory preserves accepted proof and statement files from
[lefttosolve2/open-math-agents](https://github.com/lefttosolve2/open-math-agents).
Per-result provenance in this collection identifies the source commit, pull
request, contributors, and mathematical references. Existing source comments
are preserved.

The upstream repository had no top-level license file at commit
`25c70e1ba4000351536f93e1ef91cb33d2f65c68`; its
[`CONTRIBUTING_AGENTS.md`](https://github.com/lefttosolve2/open-math-agents/blob/25c70e1ba4000351536f93e1ef91cb33d2f65c68/CONTRIBUTING_AGENTS.md)
also specified no general license grant. This collection therefore does not
describe those imported files as uniformly Apache-2.0 or relicense contributions
by other authors. The individual files and their provenance remain the source
of attribution information.

Lean, Mathlib, and the other packages are external build dependencies, fetched
at the revisions recorded by `lean-toolchain` and `lake-manifest.json`. Their
licenses remain those of their respective projects. In particular,
[Mathlib's Apache-2.0 license](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/LICENSE)
does not by itself determine the license of a proof that imports Mathlib.

The mathematical notes cite the original conjectures and any earlier formulas,
constructions, proofs, or code used in the submitted arguments. A solver credit
on Left to Solve identifies the account credited by that project; it does not
replace the contribution history recorded in the source files and notes.

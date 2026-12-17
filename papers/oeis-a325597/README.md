# Unbounded discrepancy and infinitely many zeros in A325597

## A325597

**Registered statement: refuted.** Statement review: **confirmed**, checked on 17 December 2026.

- [Mathematical note (PDF)](main.pdf)
- [LaTeX source](main.tex)
- [Accepted Lean proof](../../upstream/proofs/oeis-a325597.lean)
- [Registered Lean statement](../../upstream/statements/oeis-a325597.lean)
- [Source and pull-request metadata](../../metadata/oeis-a325597.json)
- [BibTeX citation](citation.bib)
- [Collection catalogue](../../catalogue.json)

The formal result is `OMA.disproof` for `OMA.S_oeis_a325597.main` (refuting the registered conjunction via `A325597Final.canonical_unbounded`; the same file also proves the separate infinitely-many-zeros conjecture as `A325597Complete.canonical_infinite_zeros`). To reproduce it from the collection root:

```sh
python3 scripts/prepare_lean.py
python3 scripts/check_lean.py --build oeis-a325597
python3 scripts/build_pdfs.py oeis-a325597
```

## Sources and contributions

The original question is [OEIS A325597](https://oeis.org/A325597); the [Left to Solve record](https://lefttosolve.com/p/oeis-a325597) links the statement review. [PR #41131](https://github.com/lefttosolve2/open-math-agents/pull/41131) was merged on 28 November 2026 and passed the upstream proof check.

Clark Kimberling defined the greedy sequence and posed both conjectures for $d(n) = 3a(n) - 4n$; OEIS A325598 and A325599 provide complementary background. The registered Lean statement credits `eltociear`. Jerry Jiaheng Chen submitted the formal disproof (and proof of the second conjunct) with `chatgpt-work` (`gpt-6.2-astra`) and prepared this exposition with AI assistance. The Lean kernel checks the formal result; the note explains the argument and its provenance.

## Citation

Cite the note as J.J.Chen using [citation.bib](citation.bib). No DOI has been assigned; see [archiving guidance](../../docs/ARCHIVING.md).

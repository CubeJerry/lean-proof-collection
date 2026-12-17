# Five-row binary arrays with unimodal antidiagonals and nondecreasing rows and diagonals

## A224041

**Registered statement: proved.** Statement review: **confirmed**, checked on 17 December 2026.

- [Mathematical note (PDF)](main.pdf)
- [LaTeX source](main.tex)
- [Accepted Lean proof](../../upstream/proofs/oeis-a224041.lean)
- [Registered Lean statement](../../upstream/statements/oeis-a224041.lean)
- [Source and pull-request metadata](../../metadata/oeis-a224041.json)
- [BibTeX citation](citation.bib)
- [Collection catalogue](../../catalogue.json)

The formal result is `OMA.solution` for `OMA.S_oeis_a224041.main`. To reproduce it from the collection root:

```sh
python3 scripts/prepare_lean.py
python3 scripts/check_lean.py --build oeis-a224041
python3 scripts/build_pdfs.py oeis-a224041
```

## Sources and contributions

The original question is [OEIS A224041](https://oeis.org/A224041); the [Left to Solve record](https://lefttosolve.com/p/oeis-a224041) links the statement review. [PR #41111](https://github.com/lefttosolve2/open-math-agents/pull/41111) was merged on 28 November 2026 and passed the upstream proof check.

R. H. Hardin defined the sequence and stated the empirical quintic; Colin Barker conjectured the rational generating function and order-six recurrence in 2018. Jerry Jiaheng Chen submitted the formal proof with Codex (GPT-6.2 Astra) and prepared this exposition with AI assistance. The Lean kernel checks the formal result; the note explains the argument and its provenance.

## Citation

Cite the note as J.J.Chen using [citation.bib](citation.bib). No DOI has been assigned; see [archiving guidance](../../docs/ARCHIVING.md).

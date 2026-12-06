# Binary four-row arrays with unimodal lines and nondecreasing columns

## A223840

**Registered statement: proved.** Statement review: **confirmed**, checked on 6 December 2026.

- [Mathematical note (PDF)](main.pdf)
- [LaTeX source](main.tex)
- [Accepted Lean proof](../../upstream/proofs/oeis-a223840.lean)
- [Registered Lean statement](../../upstream/statements/oeis-a223840.lean)
- [Source and pull-request metadata](../../metadata/oeis-a223840.json)
- [BibTeX citation](citation.bib)
- [Collection catalogue](../../catalogue.json)

The formal result is `OMA.solution` for `OMA.S_oeis_a223840.main`. To reproduce it from the collection root:

```sh
python3 scripts/prepare_lean.py
python3 scripts/check_lean.py --build oeis-a223840
python3 scripts/build_pdfs.py oeis-a223840
```

## Sources and contributions

The original question is [OEIS A223840](https://oeis.org/A223840); the [Left to Solve record](https://lefttosolve.com/p/oeis-a223840) links the statement review. [PR #40005](https://github.com/lefttosolve2/open-math-agents/pull/40005) was merged on 28 November 2026 and passed the upstream proof check.

R. H. Hardin introduced the sequence in 2013, Colin Barker conjectured the rational generating function and order-nine recurrence in 2018, and Andrew Howroyd clarified the diagonal wording in 2025. The registered Lean statement credits `physbuzz`. Jerry Jiaheng Chen submitted the formal proof with Codex (GPT-6.2 Astra) and prepared this exposition with AI assistance. The Lean kernel checks the formal result; the note explains the argument and its provenance.

## Citation

Cite the note as J.J.Chen using [citation.bib](citation.bib). No DOI has been assigned; see [archiving guidance](../../docs/ARCHIVING.md).

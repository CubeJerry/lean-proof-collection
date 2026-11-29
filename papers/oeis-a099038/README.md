# A recurrence for the diagonal sums of a Krawtchouk triangle

## A099038

**Registered statement: proved.** Statement review: **confirmed**, checked on 29 November 2026.

- [Mathematical note (PDF)](main.pdf)
- [LaTeX source](main.tex)
- [Accepted Lean proof](../../upstream/proofs/oeis-a099038.lean)
- [Registered Lean statement](../../upstream/statements/oeis-a099038.lean)
- [Source and pull-request metadata](../../metadata/oeis-a099038.json)
- [BibTeX citation](citation.bib)
- [Collection catalogue](../../catalogue.json)

The formal result is `OMA.solution` for `OMA.S_oeis_a099038.main`. To reproduce it from the collection root:

```sh
python3 scripts/prepare_lean.py
python3 scripts/check_lean.py --build oeis-a099038
python3 scripts/build_pdfs.py oeis-a099038
```

## Sources and contributions

The original question is [OEIS A099038](https://oeis.org/A099038); the [Left to Solve record](https://lefttosolve.com/p/oeis-a099038) links the statement review. [PR #30620](https://github.com/lefttosolve2/open-math-agents/pull/30620) was merged on 28 November 2026 and passed the upstream proof check.

R. J. Mathar proposed the recurrence in OEIS A099038. The proof uses formal generating functions and differential creative telescoping. The registered statement credits `hermitokatt`. Jerry Jiaheng Chen submitted the formal proof with Codex (GPT-6.2 Astra) and prepared this exposition with AI assistance. The Lean kernel checks the formal result; the note explains the argument and its provenance.

## Citation

Cite the note as J.J.Chen using [citation.bib](citation.bib). No DOI has been assigned; see [archiving guidance](../../docs/ARCHIVING.md).

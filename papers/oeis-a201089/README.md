# Four-term integer arrays with bounded first and second differences

## A201089

**Registered statement: proved.** Statement review: **confirmed**, checked on 6 December 2026.

- [Mathematical note (PDF)](main.pdf)
- [LaTeX source](main.tex)
- [Accepted Lean proof](../../upstream/proofs/oeis-a201089.lean)
- [Registered Lean statement](../../upstream/statements/oeis-a201089.lean)
- [Source and pull-request metadata](../../metadata/oeis-a201089.json)
- [BibTeX citation](citation.bib)
- [Collection catalogue](../../catalogue.json)

The formal result is `OMA.solution` for `OMA.S_oeis_a201089.main`. To reproduce it from the collection root:

```sh
python3 scripts/prepare_lean.py
python3 scripts/check_lean.py --build oeis-a201089
python3 scripts/build_pdfs.py oeis-a201089
```

## Sources and contributions

The original question is [OEIS A201089](https://oeis.org/A201089); the [Left to Solve record](https://lefttosolve.com/p/oeis-a201089) links the statement review. [PR #39527](https://github.com/lefttosolve2/open-math-agents/pull/39527) was merged on 28 November 2026 and passed the upstream proof check.

R. H. Hardin introduced the sequence and Colin Barker conjectured the even and odd closed-form formulas in 2018. The registered Lean statement credits `VashaTS`. Jerry Jiaheng Chen submitted the formal proof with Codex (GPT-6.2 Astra) and prepared this exposition with AI assistance. The Lean kernel checks the formal result; the note explains the argument and its provenance.

## Citation

Cite the note as J.J.Chen using [citation.bib](citation.bib). No DOI has been assigned; see [archiving guidance](../../docs/ARCHIVING.md).

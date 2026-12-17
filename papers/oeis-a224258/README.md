# Four-column ternary arrays with unimodal lines and nondecreasing columns

## A224258

**Registered statement: proved.** Statement review: **confirmed**, checked on 17 December 2026.

- [Mathematical note (PDF)](main.pdf)
- [LaTeX source](main.tex)
- [Accepted Lean proof](../../upstream/proofs/oeis-a224258.lean)
- [Registered Lean statement](../../upstream/statements/oeis-a224258.lean)
- [Source and pull-request metadata](../../metadata/oeis-a224258.json)
- [BibTeX citation](citation.bib)
- [Collection catalogue](../../catalogue.json)

The formal result is `OMA.solution` for `OMA.S_oeis_a224258.main`. To reproduce it from the collection root:

```sh
python3 scripts/prepare_lean.py
python3 scripts/check_lean.py --build oeis-a224258
python3 scripts/build_pdfs.py oeis-a224258
```

## Sources and contributions

The original question is [OEIS A224258](https://oeis.org/A224258); the [Left to Solve record](https://lefttosolve.com/p/oeis-a224258) links the statement review. [PR #41952](https://github.com/lefttosolve2/open-math-agents/pull/41952) was merged on 28 November 2026 and passed the upstream proof check.

R. H. Hardin defined the sequence in 2013 and stated the empirical degree-eight polynomial; Colin Barker conjectured the rational generating function and order-nine recurrence in 2018. The registered Lean statement credits `prathameshnium`. Jerry Jiaheng Chen submitted the formal proof with ChatGPT / Codex (`GPT-6 Astra Pro`) and prepared this exposition with AI assistance. The Lean kernel checks the formal result; the note explains the argument and its provenance.

## Citation

Cite the note as J.J.Chen using [citation.bib](citation.bib). No DOI has been assigned; see [archiving guidance](../../docs/ARCHIVING.md).

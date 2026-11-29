# Fibonacci numbers and a period-six trigonometric product

## A152191

**Registered statement: proved.** Statement review: **confirmed**, checked on 29 November 2026.

- [Mathematical note (PDF)](main.pdf)
- [LaTeX source](main.tex)
- [Accepted Lean proof](../../upstream/proofs/oeis-a152191.lean)
- [Registered Lean statement](../../upstream/statements/oeis-a152191.lean)
- [Source and pull-request metadata](../../metadata/oeis-a152191.json)
- [BibTeX citation](citation.bib)
- [Collection catalogue](../../catalogue.json)

The formal result is `OMA.solution` for `OMA.S_oeis_a152191.main`. To reproduce it from the collection root:

```sh
python3 scripts/prepare_lean.py
python3 scripts/check_lean.py --build oeis-a152191
python3 scripts/build_pdfs.py oeis-a152191
```

## Sources and contributions

The original question is [OEIS A152191](https://oeis.org/A152191); the [Left to Solve record](https://lefttosolve.com/p/oeis-a152191) links the statement review. [PR #30965](https://github.com/lefttosolve2/open-math-agents/pull/30965) was merged on 28 November 2026 and passed the upstream proof check.

R. J. Mathar proposed the closed form. The roots-of-unity pairing method is adapted from rickmanelius's proof of the different sequence A152046 (PR 12970). The registered statement credits `Haruzame0`. Jerry Jiaheng Chen submitted the formal proof with Codex (GPT-6.2 Astra) and prepared this exposition with AI assistance. The Lean kernel checks the formal result; the note explains the argument and its provenance.

## Citation

Cite the note as J.J.Chen using [citation.bib](citation.bib). No DOI has been assigned; see [archiving guidance](../../docs/ARCHIVING.md).

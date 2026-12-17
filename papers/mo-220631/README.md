# The Legendre minimizer and Borel's triangle

## MathOverflow 220631

**Registered statement: proved.** Statement review: **confirmed**, checked on 17 December 2026.

- [Mathematical note (PDF)](main.pdf)
- [LaTeX source](main.tex)
- [Accepted Lean proof](../../upstream/proofs/mo-220631.lean)
- [Registered Lean statement](../../upstream/statements/mo-220631.lean)
- [Source and pull-request metadata](../../metadata/mo-220631.json)
- [BibTeX citation](citation.bib)
- [Collection catalogue](../../catalogue.json)

The formal result is `OMA.solution` for `OMA.S_mo_220631.main`. To reproduce it from the collection root:

```sh
python3 scripts/prepare_lean.py
python3 scripts/check_lean.py --build mo-220631
python3 scripts/build_pdfs.py mo-220631
```

## Sources and contributions

The original question is [MathOverflow 220631](https://mathoverflow.net/questions/220631) (linked to [MathOverflow 220440](https://mathoverflow.net/questions/220440)); the [Left to Solve record](https://lefttosolve.com/p/mo-220631) links the statement review. [PR #41420](https://github.com/lefttosolve2/open-math-agents/pull/41420) was merged on 28 November 2026 and passed the upstream proof check.

Ilya Bogdanov posed the identity following Robert Israel's computations and Douglas Zare's identification of Borel's triangle (OEIS A234950). The registered Lean statement credits `MMexicann` and uses the inverse-squared-norm weights $(2k+1)/2$ that match the examples in the source threads. Jerry Jiaheng Chen submitted the formal proof with Codex (GPT-6.2 Astra) and prepared this exposition with AI assistance. The Lean kernel checks the formal result; the note explains the argument and its provenance.

## Citation

Cite the note as J.J.Chen using [citation.bib](citation.bib). No DOI has been assigned; see [archiving guidance](../../docs/ARCHIVING.md).

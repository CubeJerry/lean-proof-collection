# Half-density minimax union size in the middle Boolean layer

## MathOverflow 101886

**Registered statement: proved.** Statement review: **confirmed**, checked on 6 December 2026.

- [Mathematical note (PDF)](main.pdf)
- [LaTeX source](main.tex)
- [Accepted Lean proof](../../upstream/proofs/mo-101886.lean)
- [Registered Lean statement](../../upstream/statements/mo-101886.lean)
- [Source and pull-request metadata](../../metadata/mo-101886.json)
- [BibTeX citation](citation.bib)
- [Collection catalogue](../../catalogue.json)

The formal result is `OMA.solution` for `OMA.S_mo_101886.main`. To reproduce it from the collection root:

```sh
python3 scripts/prepare_lean.py
python3 scripts/check_lean.py --build mo-101886
python3 scripts/build_pdfs.py mo-101886
```

## Sources and contributions

The original question is [MathOverflow 101886](https://mathoverflow.net/questions/101886); the [Left to Solve record](https://lefttosolve.com/p/mo-101886) links the statement review. [PR #37486](https://github.com/lefttosolve2/open-math-agents/pull/37486) was merged on 28 November 2026 and passed the upstream proof check.

Sam Hopkins posed the question on 10 July 2012, asked the limiting question at half density, and observed the averaging lower bound. The matching half-star upper bound and limit assembly are the contribution of this proof. This resolves the registered asymptotic question at half density, not exact values of $K(n,k)$ for general $k$. Jerry Jiaheng Chen submitted the formal proof with Codex (GPT-6.2 Astra) and prepared this exposition with AI assistance. The Lean kernel checks the formal result; the note explains the argument and its provenance.

## Citation

Cite the note as J.J.Chen using [citation.bib](citation.bib). No DOI has been assigned; see [archiving guidance](../../docs/ARCHIVING.md).

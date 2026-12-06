# Permutation and alternating row sums of a Fibonacci triangle

## A385590

**Registered statement: proved.** Statement review: **confirmed**, checked on 6 December 2026.

- [Mathematical note (PDF)](main.pdf)
- [LaTeX source](main.tex)
- [Accepted Lean proof](../../upstream/proofs/oeis-a385590.lean)
- [Registered Lean statement](../../upstream/statements/oeis-a385590.lean)
- [Source and pull-request metadata](../../metadata/oeis-a385590.json)
- [BibTeX citation](citation.bib)
- [Collection catalogue](../../catalogue.json)

The formal result is `OMA.solution` for `OMA.S_oeis_a385590.main`. To reproduce it from the collection root:

```sh
python3 scripts/prepare_lean.py
python3 scripts/check_lean.py --build oeis-a385590
python3 scripts/build_pdfs.py oeis-a385590
```

## Sources and contributions

The original question is [OEIS A385590](https://oeis.org/A385590); the [Left to Solve record](https://lefttosolve.com/p/oeis-a385590) links the statement review. [PR #29161](https://github.com/lefttosolve2/open-math-agents/pull/29161) was merged on 28 November 2026 and passed the upstream proof check.

OEIS A385590 defines the Fibonacci-block triangle and states both conjectures. The proof uses Cassini's identity, nested tail sets, and canonical coprime representations to establish bijectivity onto the positive integers, and evaluates the alternating binomial row sums directly. Jerry Jiaheng Chen formalized the statement, submitted the formal proof with Codex (GPT-6), and prepared this exposition with AI assistance. The Lean kernel checks the formal result; the note explains the argument and its provenance.

## Citation

Cite the note as J.J.Chen using [citation.bib](citation.bib). No DOI has been assigned; see [archiving guidance](../../docs/ARCHIVING.md).

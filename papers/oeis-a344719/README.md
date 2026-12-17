# Minimum exact two-neighbor grid paintings

## A344719

**Registered statement: proved.** Statement review: **confirmed**, checked on 17 December 2026.

- [Mathematical note (PDF)](main.pdf)
- [LaTeX source](main.tex)
- [Accepted Lean proof](../../upstream/proofs/oeis-a344719.lean)
- [Registered Lean statement](../../upstream/statements/oeis-a344719.lean)
- [Source and pull-request metadata](../../metadata/oeis-a344719.json)
- [BibTeX citation](citation.bib)
- [Collection catalogue](../../catalogue.json)

The formal result is `OMA.solution` for `OMA.S_oeis_a344719.main`. To reproduce it from the collection root:

```sh
python3 scripts/prepare_lean.py
python3 scripts/check_lean.py --build oeis-a344719
python3 scripts/build_pdfs.py oeis-a344719
```

## Sources and contributions

The original question is [OEIS A344719](https://oeis.org/A344719); the [Left to Solve record](https://lefttosolve.com/p/oeis-a344719) links the statement review. [PR #39831](https://github.com/lefttosolve2/open-math-agents/pull/39831) was merged on 28 November 2026 and passed the upstream proof check.

Dmitry Kamenetsky introduced the sequence. Shinji Oda (`grid_2fair` v0.3.0) discovered the periodic striped upper-bound construction and conjectured optimality, striped minimizers, and the generating function. Rao and Talon (DMTCS 21:1, 2019) proved the ordinary 2-domination floor bound for grids, which lies one below the exact-two ceiling bound on square boards with $n \equiv 0, 2 \pmod{3}$. Jerry Jiaheng Chen submitted the universal exact-two lower bound, certified small-case searches, formalization of Oda's construction, and complete Lean proof with Codex (GPT-6.2 Astra), and prepared this exposition with AI assistance. The Lean kernel checks the formal result; the note explains the argument and its provenance.

## Citation

Cite the note as J.J.Chen using [citation.bib](citation.bib). No DOI has been assigned; see [archiving guidance](../../docs/ARCHIVING.md).

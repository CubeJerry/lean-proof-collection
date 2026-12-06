# Axis recurrence and generating function for Rule 998

## A284545

**Registered statement: proved.** Statement review: **confirmed**, checked on 6 December 2026.

- [Mathematical note (PDF)](main.pdf)
- [LaTeX source](main.tex)
- [Accepted Lean proof](../../upstream/proofs/oeis-a284545.lean)
- [Registered Lean statement](../../upstream/statements/oeis-a284545.lean)
- [Source and pull-request metadata](../../metadata/oeis-a284545.json)
- [BibTeX citation](citation.bib)
- [Collection catalogue](../../catalogue.json)

The formal result is `OMA.solution` for `OMA.S_oeis_a284545.main`. To reproduce it from the collection root:

```sh
python3 scripts/prepare_lean.py
python3 scripts/check_lean.py --build oeis-a284545
python3 scripts/build_pdfs.py oeis-a284545
```

## Sources and contributions

The original question is [OEIS A284545](https://oeis.org/A284545); the [Left to Solve record](https://lefttosolve.com/p/oeis-a284545) links the statement review. [PR #36460](https://github.com/lefttosolve2/open-math-agents/pull/36460) was merged on 28 November 2026 and passed the upstream proof check.

Chai Wah Wu proposed the recurrence and rational generating function in 2024. The registered Lean statement credits `clementtrecourt`. Jerry Jiaheng Chen submitted the formal proof with Codex (GPT-6.2 Astra) and prepared this exposition with AI assistance. The Lean kernel checks the formal result; the note explains the argument and its provenance.

## Citation

Cite the note as J.J.Chen using [citation.bib](citation.bib). No DOI has been assigned; see [archiving guidance](../../docs/ARCHIVING.md).

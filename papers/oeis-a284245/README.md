# Axis recurrence and generating function for Rule 841

## A284245

**Registered statement: proved.** Statement review: **confirmed**, checked on 6 December 2026.

- [Mathematical note (PDF)](main.pdf)
- [LaTeX source](main.tex)
- [Accepted Lean proof](../../upstream/proofs/oeis-a284245.lean)
- [Registered Lean statement](../../upstream/statements/oeis-a284245.lean)
- [Source and pull-request metadata](../../metadata/oeis-a284245.json)
- [BibTeX citation](citation.bib)
- [Collection catalogue](../../catalogue.json)

The formal result is `OMA.solution` for `OMA.S_oeis_a284245.main`. To reproduce it from the collection root:

```sh
python3 scripts/prepare_lean.py
python3 scripts/check_lean.py --build oeis-a284245
python3 scripts/build_pdfs.py oeis-a284245
```

## Sources and contributions

The original question is [OEIS A284245](https://oeis.org/A284245); the [Left to Solve record](https://lefttosolve.com/p/oeis-a284245) links the statement review. [PR #38922](https://github.com/lefttosolve2/open-math-agents/pull/38922) was merged on 28 November 2026 and passed the upstream proof check.

Chai Wah Wu proposed the recurrence and rational generating function in 2024. The registered Lean statement credits `clementtrecourt`. Prior work by `longling12` (PR #27662) noted a checkerboard-ON invariant in proving equivalence of Rules 841 and 857; no code from that contribution was reused. Jerry Jiaheng Chen submitted the formal proof with Codex (GPT-6.2 Astra) and prepared this exposition with AI assistance. The Lean kernel checks the formal result; the note explains the argument and its provenance.

## Citation

Cite the note as J.J.Chen using [citation.bib](citation.bib). No DOI has been assigned; see [archiving guidance](../../docs/ARCHIVING.md).

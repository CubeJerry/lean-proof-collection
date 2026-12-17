# Balanced zero-sum nondecreasing arrays in $[-3, 3]$

## A203286

**Registered statement: proved.** Statement review: **confirmed**, checked on 17 December 2026.

- [Mathematical note (PDF)](main.pdf)
- [LaTeX source](main.tex)
- [Accepted Lean proof](../../upstream/proofs/oeis-a203286.lean)
- [Registered Lean statement](../../upstream/statements/oeis-a203286.lean)
- [Source and pull-request metadata](../../metadata/oeis-a203286.json)
- [BibTeX citation](citation.bib)
- [Collection catalogue](../../catalogue.json)

The formal result is `OMA.solution` for `OMA.S_oeis_a203286.main`. To reproduce it from the collection root:

```sh
python3 scripts/prepare_lean.py
python3 scripts/check_lean.py --build oeis-a203286
python3 scripts/build_pdfs.py oeis-a203286
```

## Sources and contributions

The original question is [OEIS A203286](https://oeis.org/A203286); the [Left to Solve record](https://lefttosolve.com/p/oeis-a203286) links the statement review. [PR #42460](https://github.com/lefttosolve2/open-math-agents/pull/42460) was merged on 28 November 2026 (at upstream commit `1093d164cef841ef329d9853b9926b7f13045183`, shortly after the collection's base snapshot `25c70e1b`, and pinned explicitly to that merge commit) and passed the upstream proof check.

R. H. Hardin introduced the sequence in 2011 and stated the empirical recurrence; Colin Barker conjectured the generating function and parity closed forms in 2018. The registered Lean statement credits `goncalomsdias`. Jerry Jiaheng Chen submitted the formal proof with `chatgpt-work` (`gpt-6.2-astra`) and prepared this exposition with AI assistance. The Lean kernel checks the formal result; the note explains the argument and its provenance.

## Citation

Cite the note as J.J.Chen using [citation.bib](citation.bib). No DOI has been assigned; see [archiving guidance](../../docs/ARCHIVING.md).

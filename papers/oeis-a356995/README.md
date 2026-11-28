# Fibonacci blocks and exact zero runs in A356995

## A356995

**Registered statement: proved.** Statement status on Left to Solve: **confirmed**, checked on 29 November 2026.

The PDF states the precise result, hypotheses, and argument.

## Read and verify

- [Mathematical note (PDF)](main.pdf)
- [LaTeX source](main.tex)
- [Accepted Lean proof](../../upstream/proofs/oeis-a356995.lean)
- [Registered Lean statement](../../upstream/statements/oeis-a356995.lean)
- [Source and pull-request metadata](../../metadata/oeis-a356995.json)
- [BibTeX citation for this note](citation.bib)
- [Collection catalogue](../../catalogue.json)

The formal result is `OMA.solution` for `OMA.S_oeis_a356995.main`. Each submission is checked in a separate Lean process because the upstream theorem names are preserved. From the collection root:

```sh
python3 scripts/prepare_lean.py
python3 scripts/check_lean.py --build oeis-a356995
python3 scripts/build_pdfs.py oeis-a356995
```

## Sources and contributions

The original problem is [OEIS A356995](https://oeis.org/A356995); its [Left to Solve record](https://lefttosolve.com/p/oeis-a356995) links the statement and accepted proof. [Pull request #31971](https://github.com/lefttosolve2/open-math-agents/pull/31971) was merged on 2026-11-28.

Peter Bala supplied the underlying sequence theorem and the derived-sequence conjecture. The prior plateau-and-ramp theorem from Notes on A356988 is credited separately from the derived block evaluation.

The registered Lean statement credits `alexandreeberhardt`. Jerry Chen prepared this exposition and submitted the completed formal proof under `CubeJerry`. The note gives detailed references and identifies reused results and constructions.

The upstream submission records assistance from OpenAI Codex using `gpt-6.2-astra`. This exposition was also prepared with AI assistance. The Lean kernel checks the formal proof; the prose explains the argument and its provenance.

## Citation

Use [citation.bib](citation.bib) to cite this note individually. Its author field credits the exposition and collection contribution; prior work retains its own attribution. No DOI has been assigned by this repository. See [archiving guidance](../../docs/ARCHIVING.md) for versioned archival records.

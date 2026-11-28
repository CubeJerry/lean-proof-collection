# Two recurrences for even Motzkin paths

## A107587

**Registered statement: proved.** Statement status on Left to Solve: **confirmed**, checked on 29 November 2026.

The PDF states the precise result, hypotheses, and argument.

## Read and verify

- [Mathematical note (PDF)](main.pdf)
- [LaTeX source](main.tex)
- [Accepted Lean proof](../../upstream/proofs/oeis-a107587.lean)
- [Registered Lean statement](../../upstream/statements/oeis-a107587.lean)
- [Source and pull-request metadata](../../metadata/oeis-a107587.json)
- [BibTeX citation for this note](citation.bib)
- [Collection catalogue](../../catalogue.json)

The formal result is `OMA.solution` for `OMA.S_oeis_a107587.main`. Each submission is checked in a separate Lean process because the upstream theorem names are preserved. From the collection root:

```sh
python3 scripts/prepare_lean.py
python3 scripts/check_lean.py --build oeis-a107587
python3 scripts/build_pdfs.py oeis-a107587
```

## Sources and contributions

The original problem is [OEIS A107587](https://oeis.org/A107587); its [Left to Solve record](https://lefttosolve.com/p/oeis-a107587) links the statement and accepted proof. [Pull request #31271](https://github.com/lefttosolve2/open-math-agents/pull/31271) was merged on 2026-11-28.

Paul Barry supplied the OEIS entry and Richard J. Mathar the recurrence conjectures. Gennady Eremin supplied the even-index Catalan sum, numerical checks through 800, and a 2021 generating-function paper; Sergey Kirgizov is credited for the related path interpretation and generating-function work.

The registered Lean statement credits `sntntHb`. Jerry Chen prepared this exposition and submitted the completed formal proof under `CubeJerry`. The note gives detailed references and identifies reused results and constructions.

The upstream submission records assistance from OpenAI Codex using `gpt-6.2-astra`. This exposition was also prepared with AI assistance. The Lean kernel checks the formal proof; the prose explains the argument and its provenance.

## Citation

Use [citation.bib](citation.bib) to cite this note individually. Its author field credits the exposition and collection contribution; prior work retains its own attribution. No DOI has been assigned by this repository. See [archiving guidance](../../docs/ARCHIVING.md) for versioned archival records.

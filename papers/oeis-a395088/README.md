# Zero runs in the fixed point of 0 -> 011, 1 -> 0

## A395088

**Registered statement: proved.** Statement status on Left to Solve: **confirmed**, checked on 29 November 2026.

The PDF states the precise result, hypotheses, and argument.

## Read and verify

- [Mathematical note (PDF)](main.pdf)
- [LaTeX source](main.tex)
- [Upstream snapshot Lean proof](../../upstream/proofs/oeis-a395088.lean)
- [Original accepted PR proof (including auxiliary lemmas)](accepted-submission.lean)
- [Registered Lean statement](../../upstream/statements/oeis-a395088.lean)
- [Source and pull-request metadata](../../metadata/oeis-a395088.json)
- [BibTeX citation for this note](citation.bib)
- [Collection catalogue](../../catalogue.json)

The formal result is `OMA.solution` for `OMA.S_oeis_a395088.main`. Each submission is checked in a separate Lean process because the upstream theorem names are preserved. From the collection root:

```sh
python3 scripts/prepare_lean.py
python3 scripts/check_lean.py --build oeis-a395088
python3 scripts/build_pdfs.py oeis-a395088
```

## Sources and contributions

The original problem is [OEIS A395088](https://oeis.org/A395088); its [Left to Solve record](https://lefttosolve.com/p/oeis-a395088) links the statement and accepted proof. [Pull request #26146](https://github.com/lefttosolve2/open-math-agents/pull/26146) was merged on 2026-11-28.

The pinned upstream snapshot contains the shortened proof from [commit a0936df](https://github.com/lefttosolve2/open-math-agents/commit/a0936df12f525a396c7e52469b3cfd72252027b8). Its only change relative to the original accepted submission is removal of the auxiliary declarations from `stage_prefix` through `all_runs`; the proof of the registered target is unchanged. The original PR file is preserved separately, byte for byte. The upstream shortening commit credits Claude Opus 5.5; it is not attributed to the original submitter.

A. H. M. Smeets supplied the morphic sequence and run-length conjecture. The note derives the run description from a finite-word identity and prefix extension.

The registered Lean statement credits `CubeJerry`. Jerry Chen prepared this exposition and submitted the completed formal proof under `CubeJerry`. The note gives detailed references and identifies reused results and constructions.

The upstream submission records assistance from OpenAI Codex using `gpt-6.2 astra`. This exposition was also prepared with AI assistance. The Lean kernel checks the formal proof; the prose explains the argument and its provenance.

## Citation

Use [citation.bib](citation.bib) to cite this note individually. Its author field credits the exposition and collection contribution; prior work retains its own attribution. No DOI has been assigned by this repository. See [archiving guidance](../../docs/ARCHIVING.md) for versioned archival records.

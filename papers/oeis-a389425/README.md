# Unit gaps have density one in A389425

## A389425

**Registered statement: proved.** Statement status on Left to Solve: **confirmed**, checked on 29 November 2026.

The PDF states the precise result, hypotheses, and argument.

## Read and verify

- [Mathematical note (PDF)](main.pdf)
- [LaTeX source](main.tex)
- [Accepted Lean proof](../../upstream/proofs/oeis-a389425.lean)
- [Registered Lean statement](../../upstream/statements/oeis-a389425.lean)
- [Source and pull-request metadata](../../metadata/oeis-a389425.json)
- [BibTeX citation for this note](citation.bib)
- [Collection catalogue](../../catalogue.json)

The formal result is `OMA.solution` for `OMA.S_oeis_a389425.main`. Each submission is checked in a separate Lean process because the upstream theorem names are preserved. From the collection root:

```sh
python3 scripts/prepare_lean.py
python3 scripts/check_lean.py --build oeis-a389425
python3 scripts/build_pdfs.py oeis-a389425
```

## Sources and contributions

The original problem is [OEIS A389425](https://oeis.org/A389425); its [Left to Solve record](https://lefttosolve.com/p/oeis-a389425) links the statement and accepted proof. [Pull request #26148](https://github.com/lefttosolve2/open-math-agents/pull/26148) was merged on 2026-11-28.

The OEIS entry records the conjecture and a prime-sparsity heuristic. The proof makes the counting argument precise and uses the classical Chebyshev estimate through Mathlib.

The registered Lean statement credits `CubeJerry`. Jerry Chen prepared this exposition and submitted the completed formal proof under `CubeJerry`. The note gives detailed references and identifies reused results and constructions.

The upstream submission records assistance from OpenAI Codex using `gpt-6.2 astra`. This exposition was also prepared with AI assistance. The Lean kernel checks the formal proof; the prose explains the argument and its provenance.

## Citation

Use [citation.bib](citation.bib) to cite this note individually. Its author field credits the exposition and collection contribution; prior work retains its own attribution. No DOI has been assigned by this repository. See [archiving guidance](../../docs/ARCHIVING.md) for versioned archival records.

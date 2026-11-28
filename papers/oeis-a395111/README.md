# Two questions about radical-constrained partitions

## A395111

**Registered statement: refuted.** Statement status on Left to Solve: **confirmed**, checked on 29 November 2026.

The registered conjunction is refuted through range inequality; the same accepted file proves its separate density-zero component.

## Read and verify

- [Mathematical note (PDF)](main.pdf)
- [LaTeX source](main.tex)
- [Accepted Lean proof](../../upstream/proofs/oeis-a395111.lean)
- [Registered Lean statement](../../upstream/statements/oeis-a395111.lean)
- [Source and pull-request metadata](../../metadata/oeis-a395111.json)
- [BibTeX citation for this note](citation.bib)
- [Collection catalogue](../../catalogue.json)

The formal result is `OMA.disproof` for `OMA.S_oeis_a395111.main`. Each submission is checked in a separate Lean process because the upstream theorem names are preserved. From the collection root:

```sh
python3 scripts/prepare_lean.py
python3 scripts/check_lean.py --build oeis-a395111
python3 scripts/build_pdfs.py oeis-a395111
```

## Sources and contributions

The original problem is [OEIS A395111](https://oeis.org/A395111); its [Left to Solve record](https://lefttosolve.com/p/oeis-a395111) links the statement and accepted proof. [Pull request #26144](https://github.com/lefttosolve2/open-math-agents/pull/26144) was merged on 2026-11-28.

Felix Huber posed both conjectures. The range equality is refuted, while the separate density-zero conjecture is proved. The proof uses Bertrand's postulate, primes congruent to one, and squarefree decomposition through Mathlib.

The registered Lean statement credits `CubeJerry`. Jerry Chen prepared this exposition and submitted the completed formal proof under `CubeJerry`. The note gives detailed references and identifies reused results and constructions.

The upstream submission records assistance from OpenAI Codex using `gpt-6.2 astra`. This exposition was also prepared with AI assistance. The Lean kernel checks the formal proof; the prose explains the argument and its provenance.

## Citation

Use [citation.bib](citation.bib) to cite this note individually. Its author field credits the exposition and collection contribution; prior work retains its own attribution. No DOI has been assigned by this repository. See [archiving guidance](../../docs/ARCHIVING.md) for versioned archival records.

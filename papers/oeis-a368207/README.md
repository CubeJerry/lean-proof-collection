# A lattice-counting proof of the Bacher-number conjectures

## A368207

**Registered statement: proved.** Statement status on Left to Solve: **confirmed**, checked on 29 November 2026.

The PDF states the precise result, hypotheses, and argument.

## Read and verify

- [Mathematical note (PDF)](main.pdf)
- [LaTeX source](main.tex)
- [Accepted Lean proof](../../upstream/proofs/oeis-a368207.lean)
- [Registered Lean statement](../../upstream/statements/oeis-a368207.lean)
- [Source and pull-request metadata](../../metadata/oeis-a368207.json)
- [BibTeX citation for this note](citation.bib)
- [Collection catalogue](../../catalogue.json)

The formal result is `OMA.solution` for `OMA.S_oeis_a368207.main`. Each submission is checked in a separate Lean process because the upstream theorem names are preserved. From the collection root:

```sh
python3 scripts/prepare_lean.py
python3 scripts/check_lean.py --build oeis-a368207
python3 scripts/build_pdfs.py oeis-a368207
```

## Sources and contributions

The original problem is [OEIS A368207](https://oeis.org/A368207); its [Left to Solve record](https://lefttosolve.com/p/oeis-a368207) links the statement and accepted proof. [Pull request #35120](https://github.com/lefttosolve2/open-math-agents/pull/35120) was merged on 2026-11-28.

Roland Bacher supplied the lattice-counting background; Pontus von Brömssen and Chai Wah Wu posed the conjectures. rgoldman73-dev supplied the correction formula, conditional reduction, and balanced-basis uniqueness helper. Those components are reused with attribution; the final proof supplies their missing hypotheses.

The registered Lean statement credits `pyaf`. Jerry Chen prepared this exposition and submitted the completed formal proof under `CubeJerry`. The note gives detailed references and identifies reused results and constructions.

The upstream submission records assistance from OpenAI Codex using `gpt-6.2-astra`. This exposition was also prepared with AI assistance. The Lean kernel checks the formal proof; the prose explains the argument and its provenance.

## Citation

Use [citation.bib](citation.bib) to cite this note individually. Its author field credits the exposition and collection contribution; prior work retains its own attribution. No DOI has been assigned by this repository. See [archiving guidance](../../docs/ARCHIVING.md) for versioned archival records.

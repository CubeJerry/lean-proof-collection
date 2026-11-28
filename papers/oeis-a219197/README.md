# A square root of a binomial diagonal with no coefficient equal to three modulo four

## A219197

**Registered statement: proved.** Statement status on Left to Solve: **confirmed**, checked on 29 November 2026.

The PDF states the precise result, hypotheses, and argument.

## Read and verify

- [Mathematical note (PDF)](main.pdf)
- [LaTeX source](main.tex)
- [Accepted Lean proof](../../upstream/proofs/oeis-a219197.lean)
- [Registered Lean statement](../../upstream/statements/oeis-a219197.lean)
- [Source and pull-request metadata](../../metadata/oeis-a219197.json)
- [BibTeX citation for this note](citation.bib)
- [Collection catalogue](../../catalogue.json)

The formal result is `OMA.solution` for `OMA.S_oeis_a219197.main`. Each submission is checked in a separate Lean process because the upstream theorem names are preserved. From the collection root:

```sh
python3 scripts/prepare_lean.py
python3 scripts/check_lean.py --build oeis-a219197
python3 scripts/build_pdfs.py oeis-a219197
```

## Sources and contributions

The original problem is [OEIS A219197](https://oeis.org/A219197); its [Left to Solve record](https://lefttosolve.com/p/oeis-a219197) links the statement and accepted proof. [Pull request #33262](https://github.com/lefttosolve2/open-math-agents/pull/33262) was merged on 2026-11-28.

Paul D. Hanna posed the conjecture; Ilya Gutkovskiy supplied the A199033 diagonal formula. Chain.Ren's earlier A183161/A218622 proof is acknowledged as related work on a different binomial sum.

The registered Lean statement credits `luciusacarr`. Jerry Chen prepared this exposition and submitted the completed formal proof under `CubeJerry`. The note gives detailed references and identifies reused results and constructions.

The upstream submission records assistance from OpenAI Codex using `gpt-6.2-astra`. This exposition was also prepared with AI assistance. The Lean kernel checks the formal proof; the prose explains the argument and its provenance.

## Citation

Use [citation.bib](citation.bib) to cite this note individually. Its author field credits the exposition and collection contribution; prior work retains its own attribution. No DOI has been assigned by this repository. See [archiving guidance](../../docs/ARCHIVING.md) for versioned archival records.

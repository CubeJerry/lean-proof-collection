# The six exceptions to distinct sums of 4^a+5^b

## A362743

**Registered statement: proved.** Statement status on Left to Solve: **confirmed**, checked on 29 November 2026.

Only the first sentence of Sun's Conjecture 1 is proved: the positive integers without a representation by distinct values 4^a+5^b are exactly 1, 3, 4, 10, 12, and 18. The nondivisibility strengthening and Conjectures 2 and 3 are outside this registered target.

## Read and verify

- [Mathematical note (PDF)](main.pdf)
- [LaTeX source](main.tex)
- [Accepted Lean proof](../../upstream/proofs/oeis-a362743.lean)
- [Registered Lean statement](../../upstream/statements/oeis-a362743.lean)
- [Source and pull-request metadata](../../metadata/oeis-a362743.json)
- [BibTeX citation for this note](citation.bib)
- [Collection catalogue](../../catalogue.json)
- [Complete subset-sum certificates](subset-certificates.json)

The formal result is `OMA.solution` for `OMA.S_oeis_a362743.main`. Each submission is checked in a separate Lean process because the upstream theorem names are preserved. From the collection root:

```sh
python3 scripts/prepare_lean.py
python3 scripts/check_lean.py --build oeis-a362743
python3 scripts/build_pdfs.py oeis-a362743
```

## Sources and contributions

The original problem is [OEIS A362743](https://oeis.org/A362743); its [Left to Solve record](https://lefttosolve.com/p/oeis-a362743) links the statement and accepted proof. [Pull request #31851](https://github.com/lefttosolve2/open-math-agents/pull/31851) was merged on 2026-11-28.

Zhi-Wei Sun supplied the sequence and conjectures on 1 May 2023. Krgrocon posted a separate proof of general eventual completeness for Conjecture 2 in the statement-PR discussion; that result does not determine the exact six exceptions, and its code was not used in the accepted proof.

The registered Lean statement credits `niclorusso`. Jerry Chen prepared this exposition and submitted the completed formal proof under `CubeJerry`. The note gives detailed references and identifies reused results and constructions.

The upstream submission records assistance from OpenAI Codex using `GPT-6 Astra Pro`. This exposition was also prepared with AI assistance. The Lean kernel checks the formal proof; the prose explains the argument and its provenance.

## Citation

Use [citation.bib](citation.bib) to cite this note individually. Its author field credits the exposition and collection contribution; prior work retains its own attribution. No DOI has been assigned by this repository. See [archiving guidance](../../docs/ARCHIVING.md) for versioned archival records.

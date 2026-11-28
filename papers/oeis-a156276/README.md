# Denominators of Euler polynomials at one tenth

## A156276

**Registered statement: proved.** Statement status on Left to Solve: **confirmed**, checked on 29 November 2026.

The denominator recurrence holds for n >= 2. The note also proves the exact denominator formula; the excluded initial index is explained explicitly.

## Read and verify

- [Mathematical note (PDF)](main.pdf)
- [LaTeX source](main.tex)
- [Accepted Lean proof](../../upstream/proofs/oeis-a156276.lean)
- [Registered Lean statement](../../upstream/statements/oeis-a156276.lean)
- [Source and pull-request metadata](../../metadata/oeis-a156276.json)
- [BibTeX citation for this note](citation.bib)
- [Collection catalogue](../../catalogue.json)

The formal result is `OMA.solution` for `OMA.S_oeis_a156276.main`. Each submission is checked in a separate Lean process because the upstream theorem names are preserved. From the collection root:

```sh
python3 scripts/prepare_lean.py
python3 scripts/check_lean.py --build oeis-a156276
python3 scripts/build_pdfs.py oeis-a156276
```

## Sources and contributions

The original problem is [OEIS A156276](https://oeis.org/A156276); its [Left to Solve record](https://lefttosolve.com/p/oeis-a156276) links the statement and accepted proof. [Pull request #31514](https://github.com/lefttosolve2/open-math-agents/pull/31514) was merged on 2026-11-28.

N. J. A. Sloane entered A156276 on 7 November 2009; Harvey P. Dale stated the recurrence conjecture and supplied accompanying computation on 17 April 2024. The Euler-polynomial generating function is classical, as recorded in NIST DLMF 24.2.8.

The registered Lean statement credits `sntntHb`. Jerry Chen prepared this exposition and submitted the completed formal proof under `CubeJerry`. The note gives detailed references and identifies reused results and constructions.

The upstream submission records assistance from OpenAI Codex using `GPT-6 Astra Pro`. This exposition was also prepared with AI assistance. The Lean kernel checks the formal proof; the prose explains the argument and its provenance.

## Citation

Use [citation.bib](citation.bib) to cite this note individually. Its author field credits the exposition and collection contribution; prior work retains its own attribution. No DOI has been assigned by this repository. See [archiving guidance](../../docs/ARCHIVING.md) for versioned archival records.

# A zero in the falling-product prime sequence

## A092925

**Registered statement: refuted.** Statement status on Left to Solve: **confirmed**, checked on 29 November 2026.

The PDF states the precise result, hypotheses, and argument.

## Read and verify

- [Mathematical note (PDF)](main.pdf)
- [LaTeX source](main.tex)
- [Complete compositeness certificate table](certificates.csv)
- [Independent arithmetic verification script](verify_certificates.py)
- [Recorded certificate verification](../../docs/validation/a092925-certificates.json)
- [Accepted Lean proof](../../upstream/proofs/oeis-a092925.lean)
- [Registered Lean statement](../../upstream/statements/oeis-a092925.lean)
- [Source and pull-request metadata](../../metadata/oeis-a092925.json)
- [BibTeX citation for this note](citation.bib)
- [Collection catalogue](../../catalogue.json)

The formal result is `OMA.disproof` for `OMA.S_oeis_a092925.main`. Each submission is checked in a separate Lean process because the upstream theorem names are preserved. From the collection root:

```sh
python3 scripts/prepare_lean.py
python3 scripts/check_lean.py --build oeis-a092925
python3 scripts/build_pdfs.py oeis-a092925
```

## Sources and contributions

The original problem is [OEIS A092925](https://oeis.org/A092925); its [Left to Solve record](https://lefttosolve.com/p/oeis-a092925) links the statement and accepted proof. [Pull request #34688](https://github.com/lefttosolve2/open-math-agents/pull/34688) was merged on 2026-11-28.

A. Murthy posed the conjecture; Ray Chandler and Charles R. Greathouse IV supplied earlier numerical data. The note gives the complete certificate at 1728 and makes no minimal-counterexample claim.

The registered Lean statement credits `R-Dson`. Jerry Jiaheng Chen prepared this exposition and submitted the completed formal proof. The note gives detailed references and identifies reused results and constructions.

The upstream submission records assistance from OpenAI Codex using `gpt-6.2-astra`. This exposition was also prepared with AI assistance. The Lean kernel checks the formal proof; the prose explains the argument and its provenance.

## Citation

Use [citation.bib](citation.bib) to cite this note individually. Its author field credits the exposition and collection contribution; prior work retains its own attribution. No DOI has been assigned by this repository. See [archiving guidance](../../docs/ARCHIVING.md) for versioned archival records.

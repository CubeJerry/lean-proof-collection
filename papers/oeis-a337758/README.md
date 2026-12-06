# Parity and residue two modulo four in Paul D. Hanna's series A337758

## A337758

**Registered statement: proved.** Statement review: **confirmed**, checked on 6 December 2026.

- [Mathematical note (PDF)](main.pdf)
- [LaTeX source](main.tex)
- [Accepted Lean proof](../../upstream/proofs/oeis-a337758.lean)
- [Registered Lean statement](../../upstream/statements/oeis-a337758.lean)
- [Source and pull-request metadata](../../metadata/oeis-a337758.json)
- [BibTeX citation](citation.bib)
- [Collection catalogue](../../catalogue.json)

The formal result is `OMA.solution` for `OMA.S_oeis_a337758.main`. To reproduce it from the collection root:

```sh
python3 scripts/prepare_lean.py
python3 scripts/check_lean.py --build oeis-a337758
python3 scripts/build_pdfs.py oeis-a337758
```

## Sources and contributions

The original question is [OEIS A337758](https://oeis.org/A337758); the [Left to Solve record](https://lefttosolve.com/p/oeis-a337758) links the statement review. [PR #36409](https://github.com/lefttosolve2/open-math-agents/pull/36409) was merged on 28 November 2026 and passed the upstream proof check.

Paul D. Hanna defined the generating series and posed both modulo-4 conjectures. The registered Lean statement credits `RiverMint78`, whose earlier plan (PLAN #140282) suggested a modulo-4 candidate and the differentiated integral recurrence for odd degrees. The Catalan residue characterization modulo 4 is classical (Eu, Liu, and Yeh, 2008). Jerry Jiaheng Chen submitted the complete formal proof with Codex (GPT-6.2 Astra) and prepared this exposition with AI assistance. The Lean kernel checks the formal result; the note explains the argument and its provenance.

## Citation

Cite the note as J.J.Chen using [citation.bib](citation.bib). No DOI has been assigned; see [archiving guidance](../../docs/ARCHIVING.md).

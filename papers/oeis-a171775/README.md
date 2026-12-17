# A counterexample to Alekseyev's palindrome formula at $n = 18$

## A171775

**Registered statement: refuted.** Statement review: **confirmed**, checked on 17 December 2026.

- [Mathematical note (PDF)](main.pdf)
- [LaTeX source](main.tex)
- [Accepted Lean proof](../../upstream/proofs/oeis-a171775.lean)
- [Registered Lean statement](../../upstream/statements/oeis-a171775.lean)
- [Source and pull-request metadata](../../metadata/oeis-a171775.json)
- [BibTeX citation](citation.bib)
- [Collection catalogue](../../catalogue.json)

The formal result is `OMA.disproof` for `OMA.S_oeis_a171775.main`. To reproduce it from the collection root:

```sh
python3 scripts/prepare_lean.py
python3 scripts/check_lean.py --build oeis-a171775
python3 scripts/build_pdfs.py oeis-a171775
```

## Sources and contributions

The original question is [OEIS A171775](https://oeis.org/A171775); the [Left to Solve record](https://lefttosolve.com/p/oeis-a171775) links the statement review. [PR #41387](https://github.com/lefttosolve2/open-math-agents/pull/41387) was merged on 28 November 2026 and passed the upstream proof check.

James G. Merickel defined the sequence, Max Alekseyev posed the formula conjecture $a(n) = 2^{(n-1)(n-2)}$ for $n \ge 7$, and Jeff Sponaugle verified $a(10)$ and $a(11)$. The disproof shows that $2^{272}$ has no 14-digit palindrome in any base $b \ge 2$, refuting the conjecture at $n = 18$ without claiming minimality or determining $a(18)$. The registered Lean statement credits `gaudinfrederic`. Jerry Jiaheng Chen submitted the formal disproof with `chatgpt-work` (`gpt-6.2-astra`) and prepared this exposition with AI assistance. The Lean kernel checks the formal result; the note explains the argument and its provenance.

## Citation

Cite the note as J.J.Chen using [citation.bib](citation.bib). No DOI has been assigned; see [archiving guidance](../../docs/ARCHIVING.md).

# Lean Proof Collection

[![Lean proofs](https://github.com/CubeJerry/lean-proof-collection/actions/workflows/verify.yml/badge.svg)](https://github.com/CubeJerry/lean-proof-collection/actions/workflows/verify.yml)
[![Notes and catalogue](https://github.com/CubeJerry/lean-proof-collection/actions/workflows/papers.yml/badge.svg)](https://github.com/CubeJerry/lean-proof-collection/actions/workflows/papers.yml)

Accepted Lean proofs and refutations, with a mathematical note for each result.
Maintained by [Jerry Chen (CubeJerry)](https://github.com/CubeJerry).

The collection contains **19 results: 16 proofs and 3 refutations**. Each entry
has its original Lean statement, the accepted proof, a referenced exposition in
LaTeX and PDF, and the upstream submission record. The source files from the pinned upstream snapshot are preserved
byte for byte. The original accepted A395088 submission is also preserved
separately because upstream later shortened its proof. The notes explain the arguments and identify earlier constructions,
reused formal work, and AI assistance.

## Read the notes

Each result page links to its PDF, LaTeX source, citation, statement, and provenance.
“Refuted” refers to the exact registered conjecture. Some refutation files also
establish positive results, as explained in their notes.

| Problem | Mathematical note | Result | Files |
|---|---|---|---|
| [A092925](https://oeis.org/A092925) | A zero in the falling-product prime sequence | refuted | [PDF](papers/oeis-a092925/main.pdf) · [Lean](upstream/proofs/oeis-a092925.lean) · [Record](papers/oeis-a092925/README.md) |
| [A105871](https://oeis.org/A105871) | An order-six recurrence for a binomial sum | proved | [PDF](papers/oeis-a105871/main.pdf) · [Lean](upstream/proofs/oeis-a105871.lean) · [Record](papers/oeis-a105871/README.md) |
| [A107587](https://oeis.org/A107587) | Two recurrences for even Motzkin paths | proved | [PDF](papers/oeis-a107587/main.pdf) · [Lean](upstream/proofs/oeis-a107587.lean) · [Record](papers/oeis-a107587/README.md) |
| [A156276](https://oeis.org/A156276) | Denominators of Euler polynomials at one tenth | proved | [PDF](papers/oeis-a156276/main.pdf) · [Lean](upstream/proofs/oeis-a156276.lean) · [Record](papers/oeis-a156276/README.md) |
| [A219197](https://oeis.org/A219197) | A square root of a binomial diagonal with no coefficient equal to three modulo four | proved | [PDF](papers/oeis-a219197/main.pdf) · [Lean](upstream/proofs/oeis-a219197.lean) · [Record](papers/oeis-a219197/README.md) |
| [A250271](https://oeis.org/A250271) | Ternary words with a zero signed sum of squared differences | proved | [PDF](papers/oeis-a250271/main.pdf) · [Lean](upstream/proofs/oeis-a250271.lean) · [Record](papers/oeis-a250271/README.md) |
| [A263660](https://oeis.org/A263660) | Alternating permutations with displacement at most two | proved | [PDF](papers/oeis-a263660/main.pdf) · [Lean](upstream/proofs/oeis-a263660.lean) · [Record](papers/oeis-a263660/README.md) |
| [A294074](https://oeis.org/A294074) | A counterexample to a primality criterion for numbers of the form p2^k+1 | refuted | [PDF](papers/oeis-a294074/main.pdf) · [Lean](upstream/proofs/oeis-a294074.lean) · [Record](papers/oeis-a294074/README.md) |
| [A343913](https://oeis.org/A343913) | An infinite family of quartic representations | proved | [PDF](papers/oeis-a343913/main.pdf) · [Lean](upstream/proofs/oeis-a343913.lean) · [Record](papers/oeis-a343913/README.md) |
| [A345680](https://oeis.org/A345680) | Consecutive integers reaching zero under an alternating digit map | proved | [PDF](papers/oeis-a345680/main.pdf) · [Lean](upstream/proofs/oeis-a345680.lean) · [Record](papers/oeis-a345680/README.md) |
| [A356992](https://oeis.org/A356992) | Lucas plateaus in the nested sequence A356992 | proved | [PDF](papers/oeis-a356992/main.pdf) · [Lean](upstream/proofs/oeis-a356992.lean) · [Record](papers/oeis-a356992/README.md) |
| [A356995](https://oeis.org/A356995) | Fibonacci blocks and exact zero runs in A356995 | proved | [PDF](papers/oeis-a356995/main.pdf) · [Lean](upstream/proofs/oeis-a356995.lean) · [Record](papers/oeis-a356995/README.md) |
| [A362743](https://oeis.org/A362743) | The six exceptions to distinct sums of 4^a+5^b | proved | [PDF](papers/oeis-a362743/main.pdf) · [Lean](upstream/proofs/oeis-a362743.lean) · [Record](papers/oeis-a362743/README.md) |
| [A368207](https://oeis.org/A368207) | A lattice-counting proof of the Bacher-number conjectures | proved | [PDF](papers/oeis-a368207/main.pdf) · [Lean](upstream/proofs/oeis-a368207.lean) · [Record](papers/oeis-a368207/README.md) |
| [A389425](https://oeis.org/A389425) | Unit gaps have density one in A389425 | proved | [PDF](papers/oeis-a389425/main.pdf) · [Lean](upstream/proofs/oeis-a389425.lean) · [Record](papers/oeis-a389425/README.md) |
| [A395088](https://oeis.org/A395088) | Zero runs in the fixed point of 0 -> 011, 1 -> 0 | proved | [PDF](papers/oeis-a395088/main.pdf) · [Lean](upstream/proofs/oeis-a395088.lean) · [Record](papers/oeis-a395088/README.md) |
| [A395111](https://oeis.org/A395111) | Two questions about radical-constrained partitions | refuted | [PDF](papers/oeis-a395111/main.pdf) · [Lean](upstream/proofs/oeis-a395111.lean) · [Record](papers/oeis-a395111/README.md) |
| [A398343](https://oeis.org/A398343) | Finite fibres of the radical-divisor quotient | proved | [PDF](papers/oeis-a398343/main.pdf) · [Lean](upstream/proofs/oeis-a398343.lean) · [Record](papers/oeis-a398343/README.md) |
| [A398920](https://oeis.org/A398920) | Counting positive solutions of ab + bc + cd <= N | proved | [PDF](papers/oeis-a398920/main.pdf) · [Lean](upstream/proofs/oeis-a398920.lean) · [Record](papers/oeis-a398920/README.md) |

The machine-readable index is [catalogue.json](catalogue.json). The individual
notes carry their bibliographies; [THIRD_PARTY.md](THIRD_PARTY.md) describes the
collection's source provenance.

## Scope and status

The selection uses [Left to Solve](https://lefttosolve.com/a/CubeJerry)'s
confirmed statement reviews. At the final 29 November 2026 check, its profile
and authoritative review record agreed on **20 confirmed results among 59 proof
records** associated with CubeJerry. The collection contains 19 of those results.
MO394327 is omitted at the maintainer's request because its complete proof was
supplied by another contributor.

The final refresh added A107587, A156276, and A362743. Some individual problem
pages still displayed older review statuses; the
[status audit](docs/validation/status-audit.json) records the discrepancies,
the authoritative review source, and the exact check time. Accepted submissions
still awaiting statement review are outside this snapshot.

A site's statement review is evidence about the match between a formal target
and its source question. The Lean checks below establish the formal derivation.
The notes and submission records document attribution; inclusion in this
collection does not by itself establish historical priority.

## Upstream verification

All 19 original submissions were merged after their `check-proof` workflow
passed. The [upstream CI audit](docs/validation/upstream-ci-audit.json) links
those exact workflow runs and records proof blob comparisons. Eighteen archived
proofs match their original PR files byte for byte; A395088 uses the shortened
upstream snapshot, with the original submission retained in its result folder.
The collection's own Lean workflow is a separate reproducibility check.

## Reproduce the Lean proofs

The environment is pinned to:

| Component | Version |
|---|---|
| Lean | `4.33.1` |
| Mathlib | `0df444a360eaa60ab8c11dca51a86af692955474` |
| Archived upstream snapshot | `25c70e1ba4000351536f93e1ef91cb33d2f65c68` |

Install [Elan](https://github.com/leanprover/elan), Git, and Python 3.11 or newer.
From the repository root:

```sh
python3 scripts/prepare_lean.py
lake exe cache get
python3 scripts/check_lean.py --build
```

To check a single result, append its identifier:

```sh
python3 scripts/check_lean.py --build oeis-a294074
```

The checker builds each proof separately, compares its final theorem with the
exact archived target, and inspects its transitive axiom dependencies. Only
`propext`, `Classical.choice`, and `Quot.sound` are accepted. It rejects
`sorryAx` and other added axioms. The original statement templates contain
upstream `sorry` placeholders; the final submitted proofs must be independent
of those placeholders.

Proofs retain their upstream declaration names, including `OMA.solution` and
`OMA.disproof`. They are independent modules and should be imported one at a
time. Large computational certificates can take several minutes and substantial
memory to check. [Verification details](docs/VERIFICATION.md) explain the source
layout, audit logs, and GitHub Actions workflow.

## Build the PDFs

Install `latexmk`, Latin Modern (`lmodern` on Debian/Ubuntu), and TeX Live with the `latex-extra`, `science`, and
`fonts-recommended` collections, then run:

```sh
python3 scripts/build_pdfs.py
```

Pass an identifier to rebuild one note. The PDF and its LaTeX source live together
under `papers/<id>/`; the shared style is `papers/proofcollection.sty`.
The notes use numbered statements, proofs, references, and links to the accepted
formal artifacts. Complete finite certificates are supplied as appendices or
companion data where needed.

Check the catalogue, source hashes, and required files with:

```sh
python3 scripts/check_collection.py
```

## Cite and archive

[CITATION.cff](CITATION.cff) describes the collection. Each result has its own
`citation.bib`, so a mathematical note can be cited separately. For a stable
reference, cite the relevant repository commit or an archived release and retain
the original problem and proof references.

[Archiving guidance](docs/ARCHIVING.md) explains collection releases and separate
Zenodo records for individual notes. No DOI has been assigned to this repository
or its notes in this snapshot.

## Contributions and licensing

[CONTRIBUTING.md](CONTRIBUTING.md) describes how to add or correct an entry.
Please include the exact affected statement and a source when reporting a
mathematical or attribution error.

New collection tooling and metadata use the MIT licence. Original expository
text uses CC BY 4.0. Archived upstream files retain their existing rights and
attribution; they are not relicensed by this repository. See
[LICENSE.md](LICENSE.md) and [THIRD_PARTY.md](THIRD_PARTY.md) for the scope.

# Reproducing the Lean checks

The collection uses Lean 4.33.1 and Mathlib commit
`0df444a360eaa60ab8c11dca51a86af692955474`, matching the environment in which
the upstream submissions were accepted. `lean-toolchain` selects the compiler;
`lake-manifest.json` fixes Mathlib and its transitive dependencies.

The [saved validation record](validation/README.md) contains the successful
19-result CI replay, exact-statement and axiom reports, source hashes, and PDF
review record.

Install [Elan](https://github.com/leanprover/elan), Python 3.11 or newer, and Git.
From the repository root, run:

```sh
python3 scripts/prepare_lean.py
lake exe cache get
python3 scripts/check_lean.py --build
```

`make check` runs the preparation and final command. Run `lake exe cache get`
once beforehand to download the compiled Mathlib cache. The check script builds
one proof at a time to limit memory use. The Lake configuration also passes
`-j1` and `-DElab.async=false` directly as compiler arguments; the standalone audit uses the same
settings. This keeps the many kernel-checked certificate lemmas in A092925
from elaborating concurrently and limits the memory consumed by parallel work.
It does not change the archived source or the allowed axioms. A proof may still
require several minutes and substantial RAM. Audit reports identify this
configuration as the `serial-elaboration` phase.

To check one result:

```sh
python3 scripts/prepare_lean.py
python3 scripts/check_lean.py --build oeis-a294074
```

## Source layout

`upstream/statements/<id>.lean` and `upstream/proofs/<id>.lean` are the archived
source files. The preparation script copies their bytes without editing them:

| Archived file | Generated Lean module |
|---|---|
| `upstream/statements/oeis-a294074.lean` | `OMAStatements.S_oeis_a294074` |
| `upstream/proofs/oeis-a294074.lean` | `ProofCollection.P_oeis_a294074` |

The generated directories are ignored by Git. After preparation, `lake build`
builds both libraries. Run `python3 scripts/prepare_lean.py --check` to compare
every generated file with its archived source.

Every upstream proof declares either `OMA.solution` or `OMA.disproof`. Those
names are preserved. The proof modules are independent: each can be built or
imported separately, but importing several into one module would introduce
name collisions. There is no aggregate import that combines them.

## Template placeholders and the axiom audit

An original statement file ends in a theorem named `main` whose body is
`by sorry`. This is the upstream conjecture template. The submitted proof uses
`type_of%` to obtain that theorem's type. It supplies its own proof of the type,
or a proof of its negation for a refutation.

Retaining the original template means a compiler warning about its placeholder
is expected. Successful compilation alone does not establish that a submitted
proof is independent of it. The audit imports each compiled proof in a separate
Lean process and performs both checks below:

1. A root-qualified type check compares `OMA.solution` with the exact original
   target, or `OMA.disproof` with its negation. Root qualification prevents a
   same-named local declaration from replacing the target.
2. `#print axioms` reports the theorem's transitive axiom dependencies. The
   script accepts only `propext`, `Classical.choice`, and `Quot.sound`. It rejects
   `sorryAx`, additional axioms, and a missing axiom report.

The script also refuses proof files containing `sorry`, `admit`, `axiom`,
`native_decide`, `unsafe`, or `implemented_by` outside comments. This lexical
check supplements the kernel's axiom report.

The check writes individual build logs, audit logs, and `report.json` under
`.lake/audits/`. The GitHub Actions workflow discovers all archived proof pairs and distributes them
across independent audit groups. The largest certificates have their own groups.
Each group uploads its logs and report as a `lean-audit-<group>` artifact, including
logs when a check fails. The workflow is successful only if every group passes.

Statement fidelity and mathematical attribution are documented separately in
the catalogue and individual notes. Compilation and axiom inspection verify
formal derivations; they do not establish historical priority.

## Building the mathematical notes

Install `latexmk`, Latin Modern (`lmodern` on Debian/Ubuntu), and a TeX Live distribution with the `latex-extra`, `science`,
and `fonts-recommended` collections. Then run:

```sh
python3 scripts/build_pdfs.py
```

Each source is `papers/<id>/main.tex`; its output is `papers/<id>/main.pdf`.
The common style file is `papers/proofcollection.sty`. To build one note, pass
its problem id. `python3 scripts/build_pdfs.py --clean` removes auxiliary files
while preserving the PDFs.

GitHub Actions rebuilds the notes and uploads the PDFs as a separate artifact.
The checked-in PDFs allow readers to open a note without installing LaTeX.

## Continuous integration

The Lean and document checks have separate workflows. Proof or environment
changes trigger `verify.yml`; manuscript, citation, catalogue, and documentation
changes trigger `papers.yml`. Both workflows can also be started manually.
This keeps a correction to an exposition from restarting a long proof build.

The Lean workflow caches its pinned dependencies and successfully audited
compilation outputs. Lake checks the build dependencies before reuse, and the
exact-target and axiom audit still runs for every included proof. To force a
fresh local compilation of the collection, run `lake clean` before the build
and audit command above.

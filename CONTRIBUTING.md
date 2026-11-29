# Updating the collection

Read [AGENTS.md](AGENTS.md) for the complete inclusion, source, authorship, and verification rules.

Each entry represents one source problem. A file may prove several claims, and
a refutation may coexist with other positive results. Describe that scope in
the note instead of counting its lemmas as separate solved problems.

1. Confirm the source problem's status and the statement review. Preserve the
   original source URL, merged pull request, commit, and contributor credits.
2. Archive the accepted statement and proof under `upstream/` without changing
   their bytes. Record their Git blob hashes and SHA-256 hashes in
   `metadata/<id>.json`.
3. Add `papers/<id>/main.tex`, its compiled `main.pdf`, and any certificate data
   needed to explain or reproduce the argument. Use the common mathematical
   style. Give definitions, the exact result, the argument, references, and
   a contribution statement that distinguishes inherited work.
4. Add the entry to `catalogue.json` and the README index. Keep one citation file
   beside each note. Record which proof declarations the note discusses.
5. Prepare the Lean modules, build and audit the new proof, and compile its PDF.
   Inspect the rendered pages and resolve undefined references and overfull text.
6. Run `make catalogue` (or `python3 scripts/check_collection.py`) to check
   the catalogue, source hashes, merged-PR provenance, statement-review audit,
   citation fields, file coverage, local links, and PDF structure. This command
   requires Python 3.11 or later and Poppler's `pdfinfo`; it does not run Lean.

Keep the count fields in `catalogue.json` consistent with
`docs/validation/status-audit.json`. The authoritative review JSON and statement reviews determine inclusion; displayed profile totals or individual pages may lag. See AGENTS.md for resolving discrepancies.
Preserve any owner-requested exclusions in both records. Each per-paper
`README.md` should link its PDF, TeX source, accepted proof, original statement,
metadata, and `citation.bib`, and should identify prior work and AI assistance.

The commands for step 5 are:

```sh
python3 scripts/prepare_lean.py
python3 scripts/check_lean.py --build <id>
python3 scripts/build_pdfs.py <id>
```

Keep accepted source files immutable. If a correction is needed, retain its
upstream history and identify the corrected revision explicitly. A successful
Lean check establishes the formal theorem; the statement review and source
discussion establish which mathematical question it answers.

The mathematical notes use ordinary prose and displayed mathematics. Avoid
claims of priority unsupported by the source record. State any finite
certificate's coverage and soundness argument, and distinguish an exact
counterexample from a claim that it is the smallest one.

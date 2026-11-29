# AGENTS.md

Instructions for maintaining Jerry Jiaheng Chen's Lean Proof Collection. Read this file before editing. The repository is an archive of reviewed mathematical results, not a place to solve or claim new problems upstream.

## Inclusion and source of truth

- Start from the current [Left to Solve profile](https://lefttosolve.com/a/CubeJerry) and the merged proof PRs authored by `CubeJerry` in [lefttosolve2/open-math-agents](https://github.com/lefttosolve2/open-math-agents).
- Use the actual statement review, not merely a merged PR or a proof's existence. Read `content/open_review.json` and `lib/outcome.ts` at an exact upstream commit. The review logic gives flagged and known results precedence over confirmed ones. Cross-check against the profile and individual problem pages; cached page counts can lag. Record discrepancies, unavailable pages, commit SHA, review blob SHA, and the date in the audit. Do not invent live counts or review evidence.
- Include confirmed open-problem results only, irrespective of routine/substantive labels. Do not include pending reviews, known results, misstated versions, partial progress, or duplicated problem IDs. Count source problems, not theorem declarations.
- Permanently retain the owner-requested exclusion of `mo-394327` (MO394327), whose complete proof is credited to connoranderson. Do not add it unless the owner explicitly reverses that decision.
- For each eligible addition, verify the actual merged proof PR, author, exact changed file, and successful `check-proof` workflow at its PR head SHA. A statement-formalization PR alone is insufficient. Match `OMA.solution` (TRUE) or `OMA.disproof` (FALSE) to the exact registered target. Document conjunctions, restricted domains, counterexamples, and partial scope precisely.
- Recheck upstream immediately before finishing. Do not silently drop existing archived results if a later review changes; document the change and resolve inclusion explicitly.

## Per-result files

Use the existing canonical ID (for example `oeis-a099038`). Follow an existing entry's schema.

| File | Required contents |
|---|---|
| `upstream/statements/<id>.lean` | Exact original registered statement, including its upstream placeholder and credit |
| `upstream/proofs/<id>.lean` | Exact accepted proof or pinned upstream version |
| `metadata/<id>.json` | Source URLs, immutable source revision, Git blob SHA-1 and SHA-256 for both files, merged PR metadata and original model disclosure |
| `papers/<id>/main.tex` | Standalone mathematical exposition using `../proofcollection` |
| `papers/<id>/main.pdf` | PDF compiled from that exact LaTeX source |
| `papers/<id>/citation.bib` | Individually citable note |
| `papers/<id>/README.md` | Result, original question, PDF, TeX, Lean statement and proof, PR, metadata, citation, build commands, contributions |

Preserve source bytes. The current collection pins Lean 4.33.1, Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`, and the upstream snapshot recorded in `catalogue.json`. If a newer proof is absent from the pinned upstream commit, use a new explicit source revision and extend the metadata/checker to permit per-entry pins, or update the collection pin only after proving that every existing archived source still matches byte for byte. Do not rewrite or silently replace earlier proofs. If the upstream accepted PR and later snapshot differ, archive the original submission separately and explain the difference (see A395088). The checker currently assumes OEIS IDs; generalize it deliberately before adding non-OEIS entries.

## Mathematical notes and attribution

- Read the whole formal target and relevant proof lemmas. Write a self-contained natural-language argument with definitions, precise theorem, proof, sufficient certificates or reproducible companion data, and references. For a refutation, give the actual counterexample and why it works; never claim minimality without proof. Do not substitute a high-level proof sketch or a finite sample for a universal argument.
- Cite original problem sources, conjecture authors, relevant papers, known constructions and any borrowed formal methods. Preserve other contributors' credits, even if a PR is authored by the maintainer. Distinguish what was already known from what the submitted proof establishes. Do not imply that a Lean check establishes historical priority.
- Use **Jerry Jiaheng Chen** in the note author field, PDF author metadata, prose attribution and README. Use **J.J.Chen** in printed references; BibTeX must use `author = {Chen, J. J.}`. `CITATION.cff` uses the full given and family names. Keep the literal GitHub login only in URLs, original immutable sources and machine-readable historical PR provenance.
- Record AI assistance exactly as disclosed in the accepted PR (agent and model); note that the exposition is AI-assisted. Keep original credit headers unchanged.
- Use the existing mathematical style (`papers/proofcollection.sty`). Apply [no-ai-slop](https://github.com/petergyang/no-ai-slop/blob/main/skills/no-ai-slop/SKILL.md): concrete prose, no promotional claims, no generic filler or unnecessary decoration. Do not alter mathematical content for style.

### Length and counterexamples

- Match the length of each note to its mathematical substance, not to the size, runtime, or complexity of the Lean implementation. A complete proof can be brief; do not impose a minimum page count, abstract, or section structure.
- For a direct counterexample, aim for a one-page note whenever the statement, exact witness, decisive verification, attribution, and references fit. State why the witness violates the conjecture, including any required hypotheses. Cite or link complete certificate data and reproducible verification rather than printing long tables or explaining routine computation. Do not turn elementary facts such as the proper-divisor test or Fermat's little theorem into separate lemmas.
- Keep genuine mathematical insight about discovery: algebraic reductions, constructions, structural constraints, or search-space reductions that explain why a witness exists or how it was found. Include a discovery account only when supported by the original proof or search record; never invent a backstory. A longer note is justified when this material or the mathematical certification itself is substantial.
- Omit Lean-specific implementation narration (tactics, recursion fuel, batching, evaluator internals, generic repeated squaring, routine casts or bookkeeping), unless a detail is indispensable to the mathematical argument. Keep implementation and performance details in the code, companion data, README or validation records.
- Use [A092925](papers/oeis-a092925/main.pdf) as the model for a short computational counterexample with external certificates. [A294074](papers/oeis-a294074/main.pdf) is an example where additional length is justified by the mathematical reduction of the discovery search to divisors of a fixed integer and the nontrivial primality certificate. Preserve such explanatory substance, without padding.

## Update the index and evidence together

1. Add the new entries to `catalogue.json` in sorted canonical-ID order, with all paths, proof/statement declarations, credits, AI disclosure, verdict, and any scope notes.
2. Update `docs/validation/status-audit.json` from the verified source snapshot; preserve prior audit evidence. Keep counts, exclusions and IDs consistent with the catalogue.
3. Extend `docs/validation/upstream-ci-audit.json` with actual successful PR check run URLs and exact proof blob comparisons. Record new standalone CI evidence separately from historical runs; do not claim old CI covers new proofs.
4. Keep the README's results table at the top. Each row names the conjecture, has literal TRUE/FALSE, links to its result page, and offers direct PDF and Lean links. Update the total and proof/refutation counts and cutoff. Keep the remainder short and standard for a Lean repository.
5. Update `docs/validation/README.md` as needed. Do not invalidate old audit artifacts or present historical visual checks as checks of newly regenerated PDFs.

## Verification and release checklist

From the repository root:

```sh
python3 scripts/prepare_lean.py
lake exe cache get
python3 scripts/check_lean.py --build <id>
python3 scripts/build_pdfs.py <id>
python3 scripts/check_collection.py
```

- Run the Lean audit for every new proof (and the full CI matrix when appropriate). Keep the exact-target guard and transitive axiom checks; only `propext`, `Classical.choice`, and `Quot.sound` are allowed. Do not accept `sorryAx`, arbitrary added axioms, weakened targets, or `native_decide` in archived proofs. The statement templates' placeholders are intentional.
- Compile all added PDFs with latexmk. Check author metadata, visible names, citations, page counts, warnings, and render every new page; inspect for overfull boxes, clipped equations, missing references and malformed glyphs. Ensure any certificate fragments/data are included. Commit the PDFs, not just the sources or workflow artifacts.
- The [PDF regeneration workflow](https://github.com/CubeJerry/lean-proof-collection/actions/workflows/regenerate-pdfs.yml) can rebuild, check and commit PDFs when local tooling is unavailable. A queued or running job is not success. Confirm the resulting commit and PDF hashes in `docs/validation/pdf-regeneration.json`; state clearly whether visual review was actually performed.
- Run the catalogue checker on the finished tree; verify exact file coverage, all README links, metadata hashes, and counts. Inspect Git diff to ensure unrelated proofs are untouched. Keep existing license scopes and citation metadata; do not invent DOI values.
- Push a coherent change to the requested branch (default `main`), without force-pushing. For long CI runs report the precise status and links; distinguish completed upstream checks, local compilation, and the current collection's CI. Do not declare all work finished if any required PDF or verification is still missing.

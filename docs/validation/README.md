# Validation record

The initial 19 results passed the collection's Lean build, exact-statement check, and
transitive axiom audit at commit
[`3482be7f4f544a1318326a9dc926fa24ae6ca251`](https://github.com/CubeJerry/lean-proof-collection/commit/3482be7f4f544a1318326a9dc926fa24ae6ca251).
The [Lean workflow](https://github.com/CubeJerry/lean-proof-collection/actions/runs/46203543637)
and the [papers and catalogue workflow](https://github.com/CubeJerry/lean-proof-collection/actions/runs/46203543632)
both completed successfully on 29 November 2026 in Melbourne.

## Formal verification

[`ci-replay.json`](ci-replay.json) joins the seven CI reports and checks their
coverage against the original 19-entry catalogue. Every result appears exactly once. The theorem
names, root-qualified targets, proof hashes, and statement hashes match the
archived sources and metadata. Every reported axiom belongs to the allowed set
`propext`, `Classical.choice`, and `Quot.sound`; none depends on `sorryAx`.

The original statement templates contain `by sorry`. Their compiler warnings
are expected: the submitted theorems prove the target types independently, and
the axiom audit checks that independence. See
[the verification guide](../VERIFICATION.md) for the exact checks and commands.

The parsed group reports are preserved in [`ci-reports/`](ci-reports/), with
individual compiler and axiom logs in [`ci-logs/`](ci-logs/). The consolidated
record includes the GitHub artifact identifiers and verified ZIP digests, so
the evidence remains available here after the hosted artifacts expire.

A092925's complete build and audit took 865.435 seconds in this run. Its proof
contains 1,727 kernel-checked certificates. The compiler used one worker and
disabled asynchronous elaboration; the original proof bytes were unchanged.

## Collection refresh

A099038, A152191 and A241193 were added after the initial 19-result replay. On 6 December 2026, MO101886, A201089, A223840, A284245, A284350, A284545, A337758, and A385590 were added (30 results). On 17 December 2026, MO220631, A171775, A203286, A224041, A224042, A224160, A224258, A325597, and A344719 were added, bringing the collection to 39 results. All nine original upstream checks passed; eight match the base pinned upstream snapshot `25c70e1b` byte for byte, while `oeis-a203286` (merged shortly after `25c70e1b`) is pinned explicitly to its merge commit `1093d164`. The historical 19-result replay above does not cover subsequent additions; consult the local audit output and the collection's Lean workflow run for their standalone verification.

## Other checks

| Record | Scope |
|---|---|
| [`status-audit.json`](status-audit.json) | The latest inclusion audit: 40 confirmed source problems across 68 proof records, with MO394327 excluded at the owner's request (39 collection entries). |
| [`upstream-ci-audit.json`](upstream-ci-audit.json) | The original accepted submissions' workflow results and their relationship to the archived snapshots. |
| [`pdf-review.json`](pdf-review.json) | Source and PDF hashes, page counts, and visual review of all 75 pages across the original 19 notes. |
| [`pdf-regeneration.json`](pdf-regeneration.json) | Rebuilt PDF hashes, author checks and render records for the prior 30-entry regeneration run. |
| [`a092925-certificates.json`](a092925-certificates.json) | An independent arithmetic check of all 1,727 witnesses used in the A092925 refutation. |
| [`local-replay.json`](local-replay.json) | Local diagnostic attempts, including six completed results and resource-limited or interrupted runs. The complete 19-result verification is recorded in the CI reports above. |

These records establish the scope of the collection and document its checks.
Prior work and contributors are credited in the individual notes. Formal
verification does not determine historical priority.

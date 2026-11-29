# Citing and archiving this collection

`CITATION.cff` describes the software collection. Each mathematical note also
has a `citation.bib` file in its own directory. The notes cite the conjecture,
the accepted proof, and any earlier construction used in its argument.

A tagged repository release can be archived as one software record on Zenodo.
That archive contains the whole collection at the selected commit: Lean source,
metadata, LaTeX source, PDFs, and certificate data. Keep its version-specific
identifier with the release so a reader can recover the exact files cited.

For a separately citable mathematical note, create a separate publication
record containing its PDF, LaTeX source, and the relevant proof package. Link
that record to the collection archive and its exact source commit. A collection
identifier identifies the collection; use a note's own identifier when one has
been assigned to that note.

The collection is archived on Zenodo under DOI
[10.5281/zenodo.24641205](https://doi.org/10.5281/zenodo.24641205).
The DOI is recorded in `CITATION.cff` and the README. It identifies the
collection; individual notes retain their own citation records.
When archiving later releases, verify the registered version-specific and
concept DOIs before changing the citation metadata.

Before a public archive release, check the individual contribution statements
and the scoped licenses in `LICENSE.md` and `THIRD_PARTY.md`. Imported source
files retain their original terms.

## Zenodo's record and version model

Zenodo assigns a DOI to a published record version and a concept DOI that groups
its versions. A new version receives its own version DOI. A repository archive
therefore has collection-level identifiers; its individual PDFs do not each
receive a DOI merely because they are included in that archive. Separate note
records provide separate identifiers while the source can remain in this one
GitHub repository.

The existing `CITATION.cff` supplies collection metadata for GitHub
release archives. Zenodo supports this file directly. Add a `.zenodo.json` only
if Zenodo-specific fields are needed: when both files exist, Zenodo uses the
JSON metadata in preference to the CFF file.

Official guidance:

- [Enable a GitHub repository](https://help.zenodo.org/docs/github/enable-repository/).
- [Archive a release](https://help.zenodo.org/docs/github/archive-software/github-upload/).
- [Describe software and citation metadata](https://help.zenodo.org/docs/github/describe-software/).
- [DOI versioning](https://zenodo.org/help/versioning).

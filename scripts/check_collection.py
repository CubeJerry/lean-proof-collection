#!/usr/bin/env python3
"""Validate the catalogue, provenance, links, and PDF structure without running Lean.

Requires Python 3.11+ and pdfinfo (Poppler). This checks the collection's local
records; scripts/check_lean.py separately compiles the exact theorem and audits
its axioms. No network access or file mutation is performed here.
"""

from __future__ import annotations

from datetime import date, datetime
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tomllib
from urllib.parse import unquote, urlsplit

from check_lean import target_for

ROOT = Path(__file__).resolve().parents[1]
ID = re.compile(r"(?:oeis-a\d{6}|mo-\d+|mse-\d+)\Z")
SHA1 = re.compile(r"[0-9a-f]{40}\Z")
SHA256 = re.compile(r"[0-9a-f]{64}\Z")
LINK = re.compile(r"!?\[[^\]]*\]\(([^\s)]+)(?:\s+\"[^\"]*\")?\)")


def expected_source_url(problem_id: str) -> str:
    if problem_id.startswith("oeis-"):
        return f"https://oeis.org/{problem_id[5:].upper()}"
    if problem_id.startswith("mo-"):
        return f"https://mathoverflow.net/questions/{problem_id[3:]}"
    if problem_id.startswith("mse-"):
        return f"https://math.stackexchange.com/questions/{problem_id[4:]}"
    raise ValueError(f"Unsupported problem id: {problem_id}")


def expected_citation_key(problem_id: str) -> str:
    if problem_id.startswith("oeis-"):
        return f"chen2026{problem_id[5:]}"
    return f"chen2026{problem_id.replace('-', '')}"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def local_file(relative: str) -> Path:
    require(isinstance(relative, str) and bool(relative), "Empty or invalid file path")
    require(not Path(relative).is_absolute(), f"Expected repository-relative path: {relative}")
    path = (ROOT / relative).resolve()
    require(path.is_relative_to(ROOT), f"Path leaves the repository: {relative}")
    require(path.is_file(), f"Missing required file: {relative}")
    return path


def read_json(path: Path) -> dict:
    value = json.loads(path.read_text(encoding="utf-8"))
    require(isinstance(value, dict), f"Expected a JSON object: {path.relative_to(ROOT)}")
    return value


def check_markdown(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    for target in LINK.findall(text):
        parsed = urlsplit(target.strip("<>"))
        if parsed.scheme in {"http", "https", "mailto"} or not parsed.path:
            continue
        require(not parsed.scheme and not parsed.netloc,
                f"Unsupported local link in {path.relative_to(ROOT)}: {target}")
        destination = (path.parent / unquote(parsed.path)).resolve()
        require(destination.is_relative_to(ROOT) and destination.exists(),
                f"Broken local link in {path.relative_to(ROOT)}: {target}")


def check_pdf(path: Path) -> int:
    raw = path.read_bytes()
    require(raw.startswith(b"%PDF-") and b"%%EOF" in raw[-1024:],
            f"Incomplete PDF: {path.relative_to(ROOT)}")
    result = subprocess.run(["pdfinfo", str(path)], capture_output=True, text=True,
                            timeout=30, check=False, env={**os.environ, "LC_ALL": "C"})
    require(result.returncode == 0,
            f"Invalid PDF {path.relative_to(ROOT)}: {result.stderr.strip()}")
    pages = re.search(r"^Pages:\s+(\d+)\s*$", result.stdout, re.M)
    require(pages is not None and int(pages.group(1)) > 0,
            f"PDF has no readable pages: {path.relative_to(ROOT)}")
    require(not re.search(r"Syntax (?:Error|Warning)", result.stderr),
            f"PDF structural warning in {path.relative_to(ROOT)}: {result.stderr.strip()}")
    return int(pages.group(1))


def check_entry(entry: dict, catalogue: dict, reviewed: dict) -> int:
    problem_id = entry["id"]
    require(ID.fullmatch(problem_id) is not None, f"Invalid problem id: {problem_id}")
    require(isinstance(entry["title"], str) and bool(entry["title"].strip()),
            f"{problem_id}: missing title")
    paths = entry["paths"]
    expected = {"proof": f"upstream/proofs/{problem_id}.lean",
                "statement": f"upstream/statements/{problem_id}.lean",
                "metadata": f"metadata/{problem_id}.json"}
    expected.update({key: f"papers/{problem_id}/{name}" for key, name in
                    [("pdf", "main.pdf"), ("tex", "main.tex"),
                     ("readme", "README.md"), ("citation", "citation.bib")]})
    require(paths == expected, f"{problem_id}: inconsistent catalogue file paths")
    files = {key: local_file(value) for key, value in paths.items()}
    metadata = read_json(files["metadata"])
    environment = catalogue["environment"]
    require(metadata["id"] == problem_id and metadata["schema_version"] == 1,
            f"{problem_id}: metadata id/schema mismatch")
    require(metadata["upstream_repository"] == environment["upstream_repository"],
            f"{problem_id}: wrong upstream_repository")
    snapshot = entry.get("upstream_snapshot", environment["upstream_snapshot"])
    require(SHA1.fullmatch(snapshot) is not None and metadata["upstream_snapshot"] == snapshot,
            f"{problem_id}: wrong upstream_snapshot")
    upstream = environment["upstream_repository"]
    for kind in ("proof", "statement"):
        record = metadata[kind]
        raw = files[kind].read_bytes()
        blob = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
        require(record["path"] == paths[kind], f"{problem_id}: {kind} path mismatch")
        require(SHA1.fullmatch(record["git_blob_sha"]) is not None and
                record["git_blob_sha"] == blob, f"{problem_id}: {kind} Git blob hash differs")
        require(SHA256.fullmatch(record["sha256"]) is not None and
                record["sha256"] == hashlib.sha256(raw).hexdigest(),
                f"{problem_id}: {kind} SHA-256 differs")
        expected_url = f"https://github.com/{upstream}/blob/{snapshot}/{kind}s/{problem_id}.lean"
        require(record["url"] == expected_url, f"{problem_id}: {kind} source URL mismatch")
    pr = metadata["pull_request"]
    require(pr["merged"] is True and bool(pr["merged_at"]),
            f"{problem_id}: PR is not recorded as merged")
    datetime.fromisoformat(pr["merged_at"].replace("Z", "+00:00"))
    for field in ("head_sha", "merge_commit_sha"):
        require(SHA1.fullmatch(pr[field]) is not None, f"{problem_id}: invalid PR {field}")
    require(pr["number"] == entry["pr_number"] and pr["url"] == entry["pr_url"] ==
            f"https://github.com/{upstream}/pull/{pr['number']}",
            f"{problem_id}: pull-request cross-reference mismatch")
    require(pr["author"]["login"] == entry["credits"]["proof_submitter"],
            f"{problem_id}: submission credit mismatch")
    require(metadata["site_url"] == entry["site_url"] ==
            f"https://lefttosolve.com/p/{problem_id}", f"{problem_id}: site URL mismatch")
    require(entry["source_url"] == expected_source_url(problem_id),
            f"{problem_id}: source URL mismatch")
    review = reviewed[problem_id]
    require(review["status"] == "statement_confirmed" and
            review["proof_pr"] == pr["number"] and review["url"] == entry["site_url"],
            f"{problem_id}: statement-review evidence mismatch")
    require(entry["statement_status"] == "confirmed" and
            entry["status_checked_on"] == catalogue["checked_on"],
            f"{problem_id}: statement-review status/date mismatch")
    theorem, _ = target_for(problem_id, files["proof"])
    verdict = "proved" if theorem == "OMA.solution" else "refuted"
    require(entry["proof_declaration"] == theorem and entry["verdict"] == verdict,
            f"{problem_id}: verdict does not match accepted proof declaration")
    statement = "OMA.S_" + problem_id.replace("-", "_") + ".main"
    require(entry["statement_declaration"] == statement and
            f"type_of% @{statement}" in files["proof"].read_text(encoding="utf-8"),
            f"{problem_id}: statement target cross-reference mismatch")
    require(bool(entry["credits"]["prior_work"]) and entry["ai_assistance"]["exposition"] is True,
            f"{problem_id}: contribution/assistance record missing")
    model = re.search(r"^Model:\s*(.+)", pr["body"], re.M) or re.search(
        r";\s*model:\s*([^.\n]+)", pr["body"], re.I)
    require(model is not None and model.group(1).strip() == entry["ai_assistance"]["proof_model"],
            f"{problem_id}: model disclosure differs from PR")
    tex = files["tex"].read_text(encoding="utf-8")
    require("\\begin{document}" in tex and "\\end{document}" in tex,
            f"{problem_id}: incomplete LaTeX document")
    for name in re.findall(r"\\(?:input|include)\{([^}]+)\}", tex):
        fragment = files["tex"].parent / name
        require(fragment.is_file() or fragment.with_suffix(".tex").is_file(),
                f"{problem_id}: missing LaTeX input {name}")
    bib = files["citation"].read_text(encoding="utf-8")
    require(f"@misc{{{expected_citation_key(problem_id)}," in bib and
            "author = {Chen, J. J.}" in bib and "year = {2026}" in bib and
            f"version = {{{catalogue['version']}}}" in bib and problem_id in bib,
            f"{problem_id}: citation fields do not match the record")
    require(bib.count("{") == bib.count("}"), f"{problem_id}: unbalanced BibTeX braces")
    check_markdown(files["readme"])
    return check_pdf(files["pdf"])


def main() -> int:
    try:
        require(shutil.which("pdfinfo") is not None,
                "Install Poppler's pdfinfo (Ubuntu/Debian: apt-get install poppler-utils).")
        catalogue = read_json(local_file("catalogue.json"))
        require(catalogue["schema_version"] == 1, "Unsupported catalogue schema")
        date.fromisoformat(catalogue["checked_on"])
        environment = catalogue["environment"]
        require(local_file("lean-toolchain").read_text().strip() == environment["lean_toolchain"] ==
                "leanprover/lean4:v" + environment["lean"], "Lean version mismatch")
        lake = tomllib.loads(local_file("lakefile.toml").read_text(encoding="utf-8"))
        require(lake["version"] == catalogue["version"], "Lake/catalogue version mismatch")
        dependency = next(p for p in lake["require"] if p["name"] == "mathlib")
        require(dependency["rev"] == environment["mathlib_revision"] and
                dependency["git"] == environment["mathlib_repository"], "Mathlib pin mismatch")
        manifest = read_json(local_file("lake-manifest.json"))
        pinned = next(p for p in manifest["packages"] if p["name"] == "mathlib")
        require(pinned["rev"] == environment["mathlib_revision"], "Mathlib manifest mismatch")
        require(SHA1.fullmatch(environment["upstream_snapshot"]) is not None,
                "Invalid upstream snapshot")
        cff = local_file("CITATION.cff").read_text(encoding="utf-8")
        require(re.search(r"^version:\s*" + re.escape(catalogue["version"]) + r"\s*$", cff, re.M)
                is not None, "Collection citation version mismatch")
        entries = catalogue["entries"]
        ids = [entry["id"] for entry in entries]
        require(ids == sorted(set(ids)), "Catalogue ids must be unique and sorted")
        for directory, extension in [("metadata", ".json"), ("upstream/proofs", ".lean"),
                                     ("upstream/statements", ".lean")]:
            found = {p.stem for p in (ROOT / directory).glob("*" + extension)}
            require(found == set(ids), f"File coverage differs from catalogue in {directory}")
        folders = {p.name for p in (ROOT / "papers").iterdir() if p.is_dir()}
        require(folders == set(ids), "Paper folders differ from catalogue ids")
        audit = read_json(local_file(catalogue["status_audit_path"]))
        reviewed = {row["id"]: row for row in audit["rows"]}
        require(len(reviewed) == len(audit["rows"]), "Duplicate ids in statement-status audit")
        confirmed = {key for key, row in reviewed.items() if row["status"] == "statement_confirmed"}
        counts = catalogue["status_counts"]
        excluded = {item["id"] for item in counts["excluded"]}
        require(excluded == set(audit["excluded_at_user_request"]), "Exclusion record differs from audit")
        require(set(ids) == confirmed - excluded, "Catalogue differs from confirmed, included problems")
        require(counts["collection_entries"] == audit["eligible_collection_count"] == len(ids),
                "Collection count mismatch")
        require(counts["individually_confirmed_results"] == len(confirmed) ==
                audit["individual_page_counts"]["statement_confirmed"], "Confirmed count mismatch")
        require(counts["profile_displayed_results"] == audit["profile_counts"]["statement_confirmed"],
                "Displayed profile count mismatch")
        require(counts["profile_total_proofs"] == audit["profile_counts"]["lean_proofs"] ==
                len(reviewed), "Profile proof-record count mismatch")
        readme = local_file("README.md")
        readme_text = readme.read_text(encoding="utf-8")
        require("<!-- CATALOGUE_TABLE -->" not in readme_text, "README catalogue table is unfinished")
        proved = sum(entry["verdict"] == "proved" for entry in entries)
        refuted = sum(entry["verdict"] == "refuted" for entry in entries)
        require(f"**{len(entries)} results: {proved} proofs and {refuted} refutations**" in readme_text,
                "README result counts differ from catalogue")
        for entry in entries:
            for key in ("pdf", "proof", "readme"):
                require(f"({entry['paths'][key]})" in readme_text,
                        f"README omits {entry['id']} {key} link")
        check_markdown(readme)
        for path in (ROOT / "docs").rglob("*.md"):
            check_markdown(path)
        check_markdown(local_file("CONTRIBUTING.md"))
    except (KeyError, ValueError, OSError, StopIteration, TypeError) as exc:
        print(f"Collection check failed: {exc}", file=sys.stderr)
        return 1

    failures = []
    total_pages = 0
    for entry in entries:
        try:
            pages = check_entry(entry, catalogue, reviewed)
            total_pages += pages
            print(f"  {entry['id']}: {entry['verdict']}, confirmed, {pages} PDF pages")
        except (KeyError, ValueError, OSError, TypeError, subprocess.TimeoutExpired) as exc:
            failures.append(f"{entry.get('id', '<missing id>')}: {exc}")
    if failures:
        for message in failures:
            print(message, file=sys.stderr)
        print(f"Collection check failed for {len(failures)} entries.", file=sys.stderr)
        return 1
    print(f"Checked {len(entries)} entries, {2 * len(entries)} immutable Lean sources, "
          f"and {total_pages} PDF pages; provenance, citations, and local links agree.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

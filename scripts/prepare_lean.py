#!/usr/bin/env python3
"""Materialise byte-identical Lean modules from the archived accepted sources.

The upstream files retain their original names and are the canonical copies.
Only the paths change: OMA's statement imports require S_<sanitised-id>, and
Lake requires importable module names for the proof files.
"""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
ID_PATTERN = re.compile(r"(?:oeis-a\d{6}|mo-\d+|mse-\d+)\Z")


def module_suffix(problem_id: str) -> str:
    if not ID_PATTERN.fullmatch(problem_id):
        raise ValueError(f"Unsupported problem id: {problem_id!r}")
    return re.sub(r"[^A-Za-z0-9]", "_", problem_id)


def source_pairs() -> list[tuple[str, Path, Path]]:
    proofs = ROOT / "upstream" / "proofs"
    statements = ROOT / "upstream" / "statements"
    pairs = []
    for proof in sorted(proofs.glob("*.lean")):
        problem_id = proof.stem
        module_suffix(problem_id)
        statement = statements / proof.name
        if not statement.is_file():
            raise ValueError(f"Missing statement for {problem_id}")
        pairs.append((problem_id, statement, proof))
    if not pairs:
        raise ValueError("No source pairs in upstream/statements and upstream/proofs")
    unused = {p.stem for p in statements.glob("*.lean")} - {p[0] for p in pairs}
    if unused:
        raise ValueError(f"Statements without proofs: {', '.join(sorted(unused))}")
    return pairs


def materialise(check: bool = False) -> list[str]:
    expected: set[Path] = set()
    ids = []
    for problem_id, statement, proof in source_pairs():
        suffix = module_suffix(problem_id)
        for source, target in [
            (statement, ROOT / "OMAStatements" / f"S_{suffix}.lean"),
            (proof, ROOT / "ProofCollection" / f"P_{suffix}.lean"),
        ]:
            expected.add(target)
            raw = source.read_bytes()
            if check:
                if not target.is_file() or target.read_bytes() != raw:
                    raise ValueError(f"Generated copy differs or is absent: {target.relative_to(ROOT)}")
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                if not target.is_file() or target.read_bytes() != raw:
                    target.write_bytes(raw)
                if hashlib.sha256(target.read_bytes()).digest() != hashlib.sha256(raw).digest():
                    raise ValueError(f"Copy checksum failed: {target}")
        ids.append(problem_id)
    for directory in [ROOT / "OMAStatements", ROOT / "ProofCollection"]:
        stale = set(directory.glob("*.lean")) - expected
        if stale:
            if check:
                raise ValueError("Unexpected generated module(s): " + ", ".join(str(p.relative_to(ROOT)) for p in sorted(stale)))
            for path in stale:
                path.unlink()
    return ids


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check generated copies without changing them")
    parser.add_argument("--list", action="store_true", help="Print one problem id per line")
    args = parser.parse_args()
    try:
        ids = [p[0] for p in source_pairs()] if args.list else materialise(args.check)
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1
    print("\n".join(ids) if args.list else f"{'Checked' if args.check else 'Prepared'} {len(ids)} exact-source proof/statement pairs.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

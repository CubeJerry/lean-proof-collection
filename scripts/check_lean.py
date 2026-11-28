#!/usr/bin/env python3
"""Check exact theorem targets and allowed axioms in separate Lean processes.

Upstream submission names (OMA.solution and OMA.disproof) are deliberately
unchanged. Importing different submissions together would collide, so each
audit imports exactly one proof. Template theorems contain a placeholder;
the audit permits only propext, Classical.choice and Quot.sound, never sorryAx.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
import time

from prepare_lean import ROOT, materialise, module_suffix, source_pairs

ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def without_comments(text: str) -> str:
    """Drop Lean line comments and nested block comments, preserving newlines."""
    result = []
    i, depth = 0, 0
    while i < len(text):
        if depth == 0 and text.startswith("--", i):
            end = text.find("\n", i)
            i = len(text) if end == -1 else end
        elif text.startswith("/-", i):
            depth += 1
            i += 2
        elif depth and text.startswith("-/", i):
            depth -= 1
            i += 2
        else:
            if depth == 0 or text[i] == "\n":
                result.append(text[i])
            i += 1
    if depth:
        raise ValueError("Unterminated Lean block comment")
    return "".join(result)


def target_for(problem_id: str, proof: Path) -> tuple[str, str]:
    code = without_comments(proof.read_text(encoding="utf-8"))
    declarations = re.findall(r"\btheorem\s+OMA\.(solution|disproof)\s*:", code)
    if len(declarations) != 1:
        raise ValueError(f"{problem_id}: expected one OMA.solution or OMA.disproof")
    if re.search(r"\b(sorry|admit|axiom|native_decide|unsafe|implemented_by)\b", code):
        raise ValueError(f"{problem_id}: forbidden proof construct")
    kind = declarations[0]
    statement_name = f"OMA.S_{module_suffix(problem_id)}.main"
    target = f"type_of% @_root_.{statement_name}"
    if kind == "disproof":
        target = f"¬ ({target})"
    return f"OMA.{kind}", target


def process_usage(group: int) -> list[dict]:
    """Best-effort Linux progress data, useful when a large import is slow."""
    rows = []
    proc = Path("/proc")
    if not proc.is_dir():
        return rows
    ticks = os.sysconf("SC_CLK_TCK")
    page_size = os.sysconf("SC_PAGE_SIZE")
    for directory in proc.iterdir():
        if not directory.name.isdigit():
            continue
        try:
            raw = (directory / "stat").read_text()
            fields = raw[raw.rfind(")") + 2:].split()
            if int(fields[2]) == group:
                rows.append({"pid": int(directory.name), "state": fields[0],
                             "cpu_seconds": round((int(fields[11]) + int(fields[12])) / ticks, 2),
                             "resident_bytes": int(fields[21]) * page_size})
        except (FileNotFoundError, PermissionError, ValueError, IndexError):
            continue
    return rows


def run(command: list[str], timeout: int, log: Path) -> subprocess.CompletedProcess[str]:
    started = time.monotonic()
    heartbeat = log.with_suffix(".progress.json")
    with log.open("w", encoding="utf-8") as output:
        process = subprocess.Popen(command, cwd=ROOT, text=True, stdout=output,
                                   stderr=subprocess.STDOUT, start_new_session=True)
        while process.poll() is None:
            elapsed = time.monotonic() - started
            heartbeat.write_text(json.dumps({"command": command,
                "updated_at": datetime.now(timezone.utc).isoformat(),
                "seconds": round(elapsed, 2), "processes": process_usage(process.pid)}, indent=2) + "\n")
            if elapsed > timeout:
                os.killpg(process.pid, signal.SIGTERM)
                try:
                    process.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    os.killpg(process.pid, signal.SIGKILL)
                    process.wait()
                raise subprocess.TimeoutExpired(command, timeout)
            try:
                process.wait(timeout=min(10, max(0.1, timeout - elapsed)))
            except subprocess.TimeoutExpired:
                pass
    heartbeat.write_text(json.dumps({"command": command, "returncode": process.returncode,
        "seconds": round(time.monotonic() - started, 2),
        "completed_at": datetime.now(timezone.utc).isoformat()}, indent=2) + "\n")
    return subprocess.CompletedProcess(command, process.returncode, log.read_text(encoding="utf-8"))


def audit(problem_id: str, statement: Path, proof: Path, build: bool, timeout: int) -> dict:
    statement_bytes, proof_bytes = statement.read_bytes(), proof.read_bytes()
    theorem, target = target_for(problem_id, proof)
    suffix = module_suffix(problem_id)
    module = f"ProofCollection.P_{suffix}"
    if (ROOT / "OMAStatements" / f"S_{suffix}.lean").read_bytes() != statement_bytes or \
       (ROOT / "ProofCollection" / f"P_{suffix}.lean").read_bytes() != proof_bytes:
        raise ValueError(f"{problem_id}: generated source differs from the archive")
    directory = ROOT / ".lake" / "audits"
    directory.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    if build:
        result = run(["lake", "build", module], timeout, directory / f"{problem_id}.build.log")
        if result.returncode:
            raise ValueError(f"{problem_id}: build failed\n{result.stdout[-8000:]}")
    check_file = directory / f"{problem_id}.lean"
    check_file.write_text(
        f"import {module}\n\n"
        f"example : {target} := _root_.{theorem}\n"
        f"#print axioms _root_.{theorem}\n", encoding="utf-8")
    result = run(["lake", "env", "lean", "-j1", "-DElab.async=false", str(check_file.relative_to(ROOT))], timeout,
                 directory / f"{problem_id}.audit.log")
    if result.returncode:
        raise ValueError(f"{problem_id}: target/audit compilation failed\n{result.stdout[-8000:]}")
    match = re.search(r"'" + re.escape(theorem) + r"' depends on axioms: \[(.*?)\]", result.stdout, re.S)
    if match:
        axioms = {name.strip() for name in match.group(1).split(",") if name.strip()}
    elif re.search(r"'" + re.escape(theorem) + r"' does not depend on any axioms", result.stdout):
        axioms = set()
    else:
        raise ValueError(f"{problem_id}: missing axiom report\n{result.stdout[-8000:]}")
    forbidden = axioms - ALLOWED_AXIOMS
    if forbidden:
        raise ValueError(f"{problem_id}: forbidden axioms: {', '.join(sorted(forbidden))}")
    if statement.read_bytes() != statement_bytes or proof.read_bytes() != proof_bytes:
        raise ValueError(f"{problem_id}: archived source changed during verification")
    return {"id": problem_id, "module": module, "theorem": theorem,
            "target": target, "axioms": sorted(axioms), "status": "passed",
            "proof_sha256": hashlib.sha256(proof_bytes).hexdigest(),
            "statement_sha256": hashlib.sha256(statement_bytes).hexdigest(),
            "seconds": round(time.monotonic() - started, 3)}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ids", nargs="*", help="Problem ids; default: every archived pair")
    parser.add_argument("--build", action="store_true", help="Build each proof before auditing it")
    parser.add_argument("--timeout", type=int, default=3600, help="Per-process timeout in seconds")
    parser.add_argument("--report", type=Path, default=ROOT / ".lake" / "audits" / "report.json")
    args = parser.parse_args()
    results = []
    status = 0

    def checkpoint(state: str, current: str | None = None) -> None:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        temporary = args.report.with_suffix(args.report.suffix + ".tmp")
        temporary.write_text(json.dumps({
            "checked_at": datetime.now(timezone.utc).isoformat(),
            "allowed_axioms": sorted(ALLOWED_AXIOMS),
            "verification_phase": "serial-elaboration",
            "compiler_threads": 1,
            "asynchronous_elaboration": False,
            "scope": "selected" if args.ids else "all",
            "requested_ids": args.ids or None,
            "status": state, "current": current, "results": results,
        }, indent=2) + "\n", encoding="utf-8")
        temporary.replace(args.report)

    try:
        materialise(check=True)
        pairs = source_pairs()
        if args.ids:
            known = {pid for pid, _, _ in pairs}
            unknown = set(args.ids) - known
            if unknown:
                raise ValueError(f"Unknown problem ids: {', '.join(sorted(unknown))}")
            pairs = [p for p in pairs if p[0] in set(args.ids)]
        for problem_id, statement, proof in pairs:
            print(f"Checking {problem_id}", flush=True)
            checkpoint("running", problem_id)
            try:
                record = audit(problem_id, statement, proof, args.build, args.timeout)
                results.append(record)
                print(f"  passed; axioms: {', '.join(record['axioms']) or 'none'}", flush=True)
            except (ValueError, subprocess.TimeoutExpired) as exc:
                results.append({"id": problem_id, "status": "failed", "reason": str(exc)})
                print(str(exc), file=sys.stderr, flush=True)
                status = 1
            checkpoint("running")
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        status = 1
    checkpoint("passed" if status == 0 else "failed")
    return status


if __name__ == "__main__":
    raise SystemExit(main())

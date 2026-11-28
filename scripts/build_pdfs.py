#!/usr/bin/env python3
"""Build every papers/<problem-id>/main.tex with latexmk."""

from __future__ import annotations

import argparse
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ids", nargs="*", help="Problem ids; default: all papers")
    parser.add_argument("--clean", action="store_true", help="Delete LaTeX auxiliary files, preserving PDFs")
    args = parser.parse_args()
    if not shutil.which("latexmk"):
        print("Install latexmk and TeX Live (latex-extra, science, fonts-recommended).", file=sys.stderr)
        return 1
    sources = sorted((ROOT / "papers").glob("*/main.tex"))
    if args.ids:
        known = {p.parent.name for p in sources}
        unknown = set(args.ids) - known
        if unknown:
            print("Unknown paper ids: " + ", ".join(sorted(unknown)), file=sys.stderr)
            return 1
        sources = [p for p in sources if p.parent.name in set(args.ids)]
    if not sources:
        print("No LaTeX manuscripts found.", file=sys.stderr)
        return 1
    status = 0
    for source in sources:
        print(f"{'Cleaning' if args.clean else 'Building'} {source.parent.name}", flush=True)
        command = ["latexmk", "-c"] if args.clean else ["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error", "-file-line-error"]
        result = subprocess.run(command + ["main.tex"], cwd=source.parent,
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, check=False)
        if result.returncode:
            print(result.stdout[-12000:], file=sys.stderr)
            status = 1
        elif not args.clean and not source.with_suffix(".pdf").is_file():
            print(f"PDF missing for {source.parent.name}", file=sys.stderr)
            status = 1
    return status


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Recheck the complete A092925 certificate with exact integer arithmetic."""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path


def main() -> None:
    folder = Path(__file__).resolve().parent
    root = folder.parent.parent
    source = (root / "upstream/proofs/oeis-a092925.lean").read_text()
    match = re.search(r"def certificates : List ℕ := \[(.*?)\n\]", source, re.S)
    if match is None:
        raise ValueError("Cannot locate the original Lean certificate")
    original = [int(x) for x in re.findall(r"\d+", match.group(1))]
    with (folder / "certificates.csv").open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    if len(rows) != 1727 or len(original) != 1727:
        raise ValueError("The certificate must cover exactly 1727 candidates")
    try:
        import gmpy2
        modular_power = gmpy2.powmod
        backend = "GMP exact modular exponentiation"
    except ImportError:
        modular_power = pow
        backend = "Python exact modular exponentiation"
    product = 1
    factor_count = fermat_count = 0
    largest_fermat_bits = 0
    for k, row in enumerate(rows):
        divisor = int(row["divisor_or_zero"])
        if int(row["k"]) != k or divisor != original[k]:
            raise ValueError(f"Certificate/source mismatch at k={k}")
        product *= 1728 - k
        candidate = product - 1
        if divisor:
            if not (1 < divisor < candidate and candidate % divisor == 0):
                raise ValueError(f"Invalid proper divisor at k={k}")
            factor_count += 1
        else:
            if not (candidate < 2**17000 and modular_power(2, candidate, candidate) != 2 % candidate):
                raise ValueError(f"Invalid Fermat witness at k={k}")
            fermat_count += 1
            largest_fermat_bits = max(largest_fermat_bits, candidate.bit_length())
    print(json.dumps({
        "n": 1728, "checked": len(rows), "proper_divisors": factor_count,
        "fermat_witnesses": fermat_count, "largest_candidate_bits": candidate.bit_length(),
        "largest_fermat_candidate_bits": largest_fermat_bits,
        "all_certificates_valid": True, "backend": backend,
    }, indent=2))


if __name__ == "__main__":
    main()

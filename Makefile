.PHONY: prepare lean audit check pdf catalogue clean

prepare:
	python3 scripts/prepare_lean.py

lean: prepare
	lake build

audit:
	python3 scripts/check_lean.py

# Build one proof at a time to bound memory use, then check its exact target
# and its axiom dependencies. Mathlib's downloaded cache is reused.
check: prepare
	python3 scripts/check_lean.py --build

pdf:
	python3 scripts/build_pdfs.py

# Check records, preserved-source hashes, links, and committed PDFs without Lean.
catalogue:
	python3 scripts/check_collection.py

clean:
	lake clean
	python3 scripts/build_pdfs.py --clean

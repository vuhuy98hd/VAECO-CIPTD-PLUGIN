"""Classify a KPN workbook without changing the source file."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from openpyxl import load_workbook

from classifier_engine import (
    CLASSIFICATION_COLUMNS, classify_workbook, default_output_path,
    load_config, source_headers, validate_config,
)

DEFAULT_RULES = Path(__file__).resolve().parents[1] / "references" / "rules_config.json"


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--rules", type=Path, default=DEFAULT_RULES)
    parser.add_argument("--sheet")
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()
    output = args.output or default_output_path(args.input)
    if args.input.resolve() == output.resolve():
        parser.error("Output must not replace the input workbook.")
    if output.exists() and not args.overwrite:
        parser.error("Output already exists. Choose another name or authorize --overwrite.")
    cfg = load_config(args.rules)
    errors = validate_config(cfg)
    if errors:
        parser.error("; ".join(errors))
    wb = load_workbook(args.input, read_only=True)
    try:
        candidates = [
            ws.title for ws in wb.worksheets
            if {"Info", "Work Steps", "Description"}.intersection(source_headers(ws))
        ]
        if args.sheet:
            if args.sheet not in candidates:
                parser.error(f"Sheet lacks supported text headers. Candidates: {candidates}")
            sheet = args.sheet
        elif len(candidates) == 1:
            sheet = candidates[0]
        else:
            parser.error(f"Specify --sheet; supported data sheets: {candidates}")
        headers = source_headers(wb[sheet])
        present = [i for i, name in enumerate(headers) if name in CLASSIFICATION_COLUMNS]
        if present:
            start = min(present)
            if headers[start:start + len(CLASSIFICATION_COLUMNS)] != CLASSIFICATION_COLUMNS:
                parser.error("Existing classification columns are incomplete or reordered; normalize a copy first.")
    finally:
        wb.close()
    path, counts, total = classify_workbook(args.input, output, cfg, sheet_name=sheet)
    print(json.dumps({"output": str(path.resolve()), "sheet": sheet,
                      "total": total, "teams": dict(counts)}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

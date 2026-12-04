#!/usr/bin/env python3
"""Independent structural review for one 100-question bank material CSV."""

import argparse
import csv
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path

HEADERS = ["mapel", "kelas", "tingkat", "soal", "a", "b", "c", "d", "kunci", "bahasan", "gambar", "kesulitan"]
EXPECTED = {"mudah": 30, "sedang": 30, "sulit": 40}

def normalized(value):
    return " ".join(unicodedata.normalize("NFC", value).casefold().split())

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--mapel", required=True)
    parser.add_argument("--kelas", required=True)
    parser.add_argument("--case-sensitive-options", action="store_true",
                        help="Allow capitalization contrasts when case is the skill being assessed")
    args = parser.parse_args()
    with args.csv_path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        assert reader.fieldnames == HEADERS, "CSV headers differ from the bank import format"
        rows = list(reader)
    errors = []
    prompts = set()
    for number, row in enumerate(rows, 1):
        if row["mapel"] != args.mapel or row["kelas"] != args.kelas:
            errors.append(f"{number}: wrong subject or grade")
        if row["kesulitan"] not in EXPECTED:
            errors.append(f"{number}: invalid difficulty tag")
        if row["tingkat"] != ("advanced" if row["kesulitan"] == "sulit" else "basic"):
            errors.append(f"{number}: mismatched difficulty band")
        prompt = normalized(row["soal"])
        if len(prompt) < 20 or prompt in prompts:
            errors.append(f"{number}: short or duplicate question")
        prompts.add(prompt)
        if re.match(r"^(dengarkan|perhatikan gambar berikut|dini bercerita)\b", prompt):
            errors.append(f"{number}: stock question opening")
        options = [(" ".join(unicodedata.normalize("NFC", row[key]).split())
                    if args.case_sensitive_options else normalized(row[key])) for key in "abcd"]
        if any(not option for option in options) or len(set(options)) != 4:
            errors.append(f"{number}: blank or repeated choices")
        if row["kunci"] not in "ABCD" or len(row["kunci"]) != 1:
            errors.append(f"{number}: invalid answer key")
        if len(normalized(row["bahasan"])) < 25:
            errors.append(f"{number}: missing reasoning")
        if row["gambar"]:
            for name in row["gambar"].split("|"):
                if not (args.csv_path.parent / "gambar" / name.strip()).is_file():
                    errors.append(f"{number}: missing image {name.strip()}")
    counts = Counter(row["kesulitan"] for row in rows)
    if len(rows) != 100 or counts != EXPECTED:
        errors.append(f"wrong distribution: {len(rows)} rows, {dict(counts)}")
    report = {"path": str(args.csv_path), "rows": len(rows), "difficulty": dict(counts), "errors": errors}
    print(json.dumps(report, ensure_ascii=False))
    raise SystemExit(1 if errors else 0)

if __name__ == "__main__":
    main()

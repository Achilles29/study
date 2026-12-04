#!/usr/bin/env python3
"""Verify that facts and opinions draft export preserves source questions, keys, and explanations."""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / 'docs/kurikulum/kelas-02-sd/bank-soal/bahasa-indonesia/07-membedakan-fakta-sederhana-dan-pendapat'
rows = list(csv.DictReader((FOLDER / 'draf.csv').open(encoding='utf-8-sig', newline='')))
index = 0
for level, expected in [('mudah', 30), ('sedang', 30), ('sulit', 40)]:
    source = [line for line in (FOLDER / f'draf-{level}.md').read_text().splitlines() if re.match(r'^\d+\. ', line)]
    assert len(source) == expected, (level, len(source))
    for line in source:
        match = re.fullmatch(r'\d+\. (.*?) A\. (.*?); B\. (.*?); C\. (.*?); D\. (.*?)\s+\*\*Kunci ([ABCD])\.\*\* (.*)', line)
        assert match, (level, index + 1, line[:100])
        prompt, *rest = match.groups()
        choices, key, explanation = rest[:4], rest[4], rest[5]
        row = rows[index]
        assert row['soal'] == prompt, index + 1
        assert sorted(row[x] for x in 'abcd') == sorted(choices), index + 1
        assert row[row['kunci'].lower()] == choices['ABCD'.index(key)], index + 1
        assert row['bahasan'] == explanation and row['kesulitan'] == level, index + 1
        assert not re.search(r'\b(?:pilihan|opsi|jawaban)\s+[ABCD]\b', explanation, re.I), index + 1
        index += 1
assert index == len(rows) == 100
print('100 soal, pilihan, kunci, dan pembahasan sesuai draf sumber setelah pengacakan.')

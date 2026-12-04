#!/usr/bin/env python3
"""Check all exported questions and keyed choices against the reviewed source."""
import csv
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
folder = root / 'docs/kurikulum/kelas-02-sd/bank-soal/bahasa-indonesia/02-berbicara-sopan-dan-bertanya-untuk-klarifikasi'
rows = list(csv.DictReader((folder / 'draf.csv').open(encoding='utf-8-sig', newline='')))
i = 0
for level, expected in [('mudah', 30), ('sedang', 30), ('sulit', 40)]:
    lines = [line for line in (folder / f'draf-{level}.md').read_text().splitlines() if re.match(r'^\d+\. ', line)]
    assert len(lines) == expected
    for line in lines:
        start, sep, rest = line.partition('; B. ')
        before, marker, a = start.rpartition(' A. ')
        assert sep and marker
        prompt = re.sub(r'^\d+\. ', '', before)
        match = re.fullmatch(r'(.*?); C\. (.*?); D\. (.*?)\s+\*\*Kunci ([ABCD])\.\*\* (.*)', rest)
        assert match, i + 1
        b,c,d,key,explanation = match.groups()
        choices = [a,b,c,d]
        row = rows[i]
        assert row['soal'] == prompt, i + 1
        assert sorted(row[x] for x in 'abcd') == sorted(choices), i + 1
        assert row[row['kunci'].lower()] == choices['ABCD'.index(key)], i + 1
        assert row['bahasan'] == explanation and row['kesulitan'] == level, i + 1
        assert not re.search(r'\b(?:pilihan|opsi|jawaban)\s+[ABCD]\b', explanation, re.I), i + 1
        i += 1
assert i == len(rows) == 100
print('100 soal, pilihan, kunci, dan pembahasan sesuai sumber setelah pengacakan.')

#!/usr/bin/env python3
"""Check ordering constraints of selected paragraph questions against exported options.

This is a supplementary mathematical check, not a substitute for reviewing the
wording, the plausibility of alternatives, or the rest of the question bank.
"""
import csv
import re
from pathlib import Path

FILE = Path(__file__).resolve().parents[1] / 'docs/kurikulum/kelas-02-sd/bank-soal/bahasa-indonesia/06-menyusun-paragraf-pengalaman/draf.csv'
rows = list(csv.DictReader(FILE.open(encoding='utf-8-sig', newline='')))
# Relations refer to numbered sentences in each individual question.
constraints = {
    4: ([(2, 3), (3, 1), (1, 4)], []),
    9: ([(3, 2), (1, 4)], [(3, 2)]),
    15: ([(2, 1), (1, 4), (4, 3)], []),
    20: ([(2, 3), (3, 1), (1, 4)], []),
    21: ([(2, 1), (1, 3), (3, 4)], []),
    33: ([(2, 3), (1, 4)], []),
    39: ([(3, 4), (4, 2), (2, 1)], []),
}
for number, (before, adjacent) in constraints.items():
    row = rows[60 + number - 1]
    accepted = []
    for letter in 'abcd':
        option = row[letter].strip().rstrip('.')
        if not re.fullmatch(r'[1-4](?:–[1-4]){3}', option):
            raise ValueError(f'Soal {number}, pilihan {letter}: format urutan salah')
        order = [int(n) for n in option.split('–')]
        if len(set(order)) != 4:
            raise ValueError(f'Soal {number}, pilihan {letter}: nomor berulang')
        positions = {n: order.index(n) for n in order}
        if all(positions[a] < positions[b] for a, b in before) and all(positions[b] == positions[a] + 1 for a, b in adjacent):
            accepted.append(letter.upper())
    if accepted != [row['kunci']]:
        raise AssertionError(f'Soal sulit {number}: kunci {row["kunci"]}, urutan sah {accepted}')
# Soal 37: uji pertukaran sebagai nomor kalimat maupun posisi saat itu.
row = rows[60 + 37 - 1]
for by_label in (False, True):
    accepted = []
    for letter in 'abcd':
        swaps = re.findall(r'(?:kalimat )([1-4]) dengan ([1-4])', row[letter])
        if len(swaps) != 2:
            raise ValueError(f'Soal 37, pilihan {letter}: pertukaran tidak terbaca')
        order = [1, 2, 3, 4]
        for a, b in swaps:
            a, b = int(a), int(b)
            i, j = (order.index(a), order.index(b)) if by_label else (a - 1, b - 1)
            order[i], order[j] = order[j], order[i]
        positions = {n: order.index(n) for n in order}
        if all(positions[a] < positions[b] for a, b in [(2, 1), (1, 4), (4, 3)]):
            accepted.append(letter.upper())
    if accepted != [row['kunci']]:
        raise AssertionError(f'Soal sulit 37: kunci {row["kunci"]}, urutan sah {accepted}')
print(f'{len(constraints) + 1} soal urutan: tepat satu pilihan memenuhi batasan dan cocok dengan kunci.')

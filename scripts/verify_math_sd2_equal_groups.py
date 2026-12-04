#!/usr/bin/env python3
"""Check answer keys independently against arithmetic and finite enumeration."""
import csv
import itertools
import math
from pathlib import Path

FILE = (Path(__file__).resolve().parents[1] / 'docs/kurikulum/kelas-02-sd/bank-soal/matematika'
        / '03-perkalian-sebagai-kelompok-sama-banyak/draf.csv')
with FILE.open(encoding='utf-8-sig', newline='') as file:
    rows = list(csv.DictReader(file))

easy = [6,12,10,8,9,'3 kelompok berisi 4',10,8,15,12,14,16,18,16,15,4,20,18,12,24,14,
        '4 + 4 + 4','4 × 5',20,10,12,16,8,'Ketiga kelompok sama banyak','5 + 5']
medium = [24,20,7,21,36,'Kedua rak sama banyak',7,29,10,50,25,44,42,30,
          '6 kantong berisi 3 kartu',31,6,34,30,4,40,35,28,35,
          'Kelompok pertama, lebih banyak 1',24,35,14,2,23]
hard = [sum(24 % n == 0 for n in range(2,9)), 4*6-2*4, 5+5-1, 2**6,
        math.comb(6,2)*math.comb(4,2), 5*3, math.comb(4,2)*3*3, 4*4, 4*7+1,
        len({a*b for a in (3,4,5) for b in (4,5,6)}), 5*3*2, 2, 5, 3*3+4*2,
        16-8, math.factorial(3), 6, len({a*b for a,b in itertools.product((2,3,4),repeat=2)}),
        sum(sum(x)==12 for x in itertools.product((2,4,6,8),repeat=3)), 8, 9, 3,
        sum(2*a+5*b==20 for a in range(11) for b in range(5)), 6, math.comb(4,2),
        math.factorial(3)*2, 5, 8,
        sum(len(set(x))==2 for x in itertools.product(range(3),repeat=3)),
        3*math.comb(3,2), math.comb(4,2), math.comb(4,2)*2, math.comb(5,2), 10,
        math.factorial(4), 2*4*math.comb(4,2),
        sum(a*b==12 for a,b in itertools.permutations((1,2,3,4),2)), 5, 2, 2]
answers = easy + medium + hard
assert len(rows) == len(answers) == 100
errors = [(i, row[row['kunci'].lower()], str(answer)) for i, (row, answer) in enumerate(zip(rows, answers), 1)
          if row[row['kunci'].lower()] != str(answer)]
if errors:
    raise SystemExit(f'Answer mismatches: {errors}')
print('100 answer keys checked; no mismatch.')

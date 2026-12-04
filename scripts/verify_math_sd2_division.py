#!/usr/bin/env python3
"""Recalculate the sharing draft's answer keys, including finite cases."""
import csv
import itertools
import math
from pathlib import Path

FILE = (Path(__file__).resolve().parents[1] / 'docs/kurikulum/kelas-02-sd/bank-soal/matematika'
        / '04-pembagian-sebagai-berbagi-sama-banyak/draf.csv')
with FILE.open(encoding='utf-8-sig', newline='') as file:
    rows = list(csv.DictReader(file))

easy = [4,5,6,4,3,4,7,6,4,1,4,1,12,
        '12 benda dibagi rata kepada 3 anak, masing-masing mendapat 4','4 + 4 + 4 + 4',
        8,3,9,5,'Tiga anak hanya dapat menerima 9 apel jika masing-masing mendapat 3',
        7,2,4,'Masing-masing 3, sisa 1',4,3,2,3,
        'Empat anak memerlukan 16 kartu untuk mendapat masing-masing 4',8]
medium = [2,'5, sisa 2',6,4,3,5,6,6,6,1,10,1,'4 roti dan 6 apel',20,5,6,42,5,3,6,14,7,1,1,
          'Dua belas kancing dimasukkan 4 per kotak hingga habis',5,2,5,3,28]
hard = [
    next(n for n in range(16,30) if n%3==1 and n%4==1),
    math.comb(7,3),
    next(n for n in range(1,30) if n%5==2 and n%4==1),
    math.ceil(29/4), 'B dan C', (4-25%4)%4,
    next(n for n in range(11,30) if n%4==2 and n%5==3), math.comb(4,2), 4//2, '12 atau 24',
    next(b for b in range(6) if 4*(5-b)+5*b==23),
    sum(n%3==1 and n%2==0 for n in range(1,21)), 25%4, '2 kartu',
    sum(sum(x)==12 for x in itertools.product(range(2,7),repeat=4)), 8, 24,
    'Tidak mungkin', 2, 5, 1, 2,
    next(n for n in range(100) if n%3==1 and n%4==2 and n%5==3),
    sum(n%4==3 and n%5==4 for n in range(1,101)),
    sum(36%n==0 for n in range(2,10)), math.comb(5,2),
    next(n for n in range(1,100) if n%4==0 and n%6==0 and n//4-n//6==2),
    'Tidak ada', '35 atau 47', math.comb(5,2)-1,
    sum(n%2==1 and n%3==2 and n%4==3 for n in range(1,51)),
    20+4*2, 26//6-26//8,
    next(5*(x+1)+3 for x in range(1,30) if 5*(x+1)==6*x),
    len(set(itertools.permutations((4,4,3)))),
    sum(all(p[i]!=i for i in range(3)) for p in itertools.permutations(range(3))),
    next(3*x for x in range(2,30) if 3*x==4*(x-2)),
    sum(n//5==n%5 for n in range(1,30)),
    sum(k*k+1<30 for k in range(1,6)),
    next(6*x for x in range(1,30) if 6*x==4*(x+3)),
]
answers = easy + medium + hard
assert len(rows) == len(answers) == 100
errors = [(i, row[row['kunci'].lower()], str(answer)) for i, (row, answer) in enumerate(zip(rows, answers), 1)
          if row[row['kunci'].lower()] != str(answer)]
if errors:
    raise SystemExit(f'Answer mismatches: {errors}')
print('100 answer keys checked; no mismatch.')

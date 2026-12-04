#!/usr/bin/env python3
"""Check pattern and equality answers with arithmetic and finite enumeration."""
import csv
import itertools
import math
from pathlib import Path

FILE = (Path(__file__).resolve().parents[1] / 'docs/kurikulum/kelas-02-sd/bank-soal/matematika'
        / '06-pola-kesetaraan-dan-kalimat-matematika/draf.csv')
with FILE.open(encoding='utf-8-sig', newline='') as file:
    rows = list(csv.DictReader(file))

easy = ['merah','pendek','lingkaran','merah','merah','tepuk','bintang',5,4,4,10,11,4,4,3,
        '4 + 2 dan 5 + 1','nilai kedua sisi sama',0,0,10,9,9,'besar','hitam','=',10,9,'biru',
        '9 − 1 = 4 + 4','pendek']
medium = [7,7,5,7,5,'Kedua sisi tetap sama','Bilangan pertama naik 1 dan bilangan kedua turun 1',
          6,5,7,'merah','hijau','hentak','segitiga',11,9,14,5,'9 + 4',12,8,'12 = 7 + 5',
          'lingkaran',13,'Salah, karena sisi kiri 12 dan sisi kanan 13',7,'Kedua sisi bernilai 12',4,15,6]
cycle = lambda block, position: block[(position-1) % len(block)]
hard = [
    cycle(('merah','biru','hijau'),100),
    sum(cycle(('merah','merah','biru'),i)=='biru' for i in range(1,51)),
    sum((i-1)%2==0 and (i-1)%3==0 for i in range(1,51)),
    sum(cycle(('lingkaran','segitiga','segitiga','persegi'),i)=='segitiga' for i in range(1,20)),
    'ke-11', 1+4*2+3*3, sum((i-1)%3==0 and (i-1)%4==0 for i in range(1,51)),
    2+3*1+3*2, 'biru', sum(cycle(('merah','biru','kuning','hijau'),i)=='kuning' for i in range(1,32)),
    next(b for a,b,c in itertools.product(range(21),repeat=3) if a+b==14 and b+c==18 and a+c==16),
    next(a for a,b in itertools.product(range(21),repeat=2) if 2*a+b==20 and a+b==13),
    sum(1 for a in range(1,10) for b in range(1,10) if 10*a+b+10*b+a==77 and a>b),
    next(n+3 for n in range(20) if sum(range(n,n+4))==38),
    next(n for n in range(1,20,2) if n+(n+2)+(n+4)==39),
    next(a for a in range(21) for b in range(21) if a+b==20 and b+3==a-3+2),
    'Tidak ada bilangan cacah yang memenuhi',
    sum(x+3<15-x for x in range(21)),sum((x+4)%2==0 and (20-x)%2==0 and x+4>20-x for x in range(11)),
    3*(next(x for x in range(21) if 2*x+4==x+11)-2), 1, '1, 3, atau 5', 'Tidak ada susunan.',
    sum(sum(x)==9 for x in itertools.combinations(range(1,6),3)),
    next(t for t in range(11) if 2*t==5+t),next(t for t in range(13) if 3*t==12-t),
    19-4*(3-1),sum(15<2*x+3<20 for x in range(21)),
    sum(cycle(('merah','biru'),i)=='merah' and cycle(('merah','merah','hijau'),i)=='merah' for i in range(1,13)),
    max(n for n in range(1,100) if sum(cycle(('merah','merah','biru'),i)=='biru' for i in range(1,n+1))==16),
    sum(cycle(('merah','biru','kuning','hijau'),i) in ('merah','hijau') for i in range(1,20)),
    next(i for i in range(1,50) if cycle(('merah','biru','hijau'),i)=='biru' and cycle(('merah','merah','kuning','biru'),i)=='biru'),
    next(n for n in range(1,30) if cycle(('merah','biru','biru'),n)=='biru' and sum(cycle(('merah','biru','biru'),i)=='biru' for i in range(1,n+1))==5),
    9+11-10,(6+2)//2,'Tidak ada',sum(x+2==2+x for x in range(6)),
    'Tidak dapat dipastikan karena aturan yang berbeda dapat melanjutkannya dengan 8 atau 10',
    '3 atau 4.',math.comb(3,2),
]
answers = easy + medium + hard
assert len(rows) == len(answers) == 100
errors = [(i, row[row['kunci'].lower()], str(answer)) for i, (row, answer) in enumerate(zip(rows, answers), 1)
          if row[row['kunci'].lower()] != str(answer)]
if errors:
    raise SystemExit(f'Answer mismatches: {errors}')
print('100 answer keys checked; no mismatch.')

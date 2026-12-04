#!/usr/bin/env python3
"""Recalculate grade 2 geometry, position, measurement, and time keys."""
import csv
import itertools
import math
from pathlib import Path

FILE = (Path(__file__).resolve().parents[1] / 'docs/kurikulum/kelas-02-sd/bank-soal/matematika'
        / '07-bangun-posisi-pengukuran-dan-waktu/draf.csv')
with FILE.open(encoding='utf-8-sig', newline='') as file:
    rows = list(csv.DictReader(file))

easy = ['segitiga','persegi','persegi panjang','lingkaran','kubus','bola sepak','kerucut','lingkaran',
        'kanan','di atas','C','7 cm','merah','3 jengkal','Sari','satu putaran','30 menit',25,'09.00',
        'kotak sepatu',3,4,'buku lebih berat daripada pensil','Selasa','5 menit','timur','selatan',
        'keduanya sama panjang','10 cm','10 cm']
medium = ['segitiga','16 cm','26 cm','persegi',6,'persegi','persegi panjang','persegi',
          'selatan','utara','utara','tenggara','Rina','timur laut','utara','7 cm','11 cm','22 cm',
          '12 cm','Panjang keduanya belum dapat dibandingkan dari data itu','2 sedotan','80 cm',
          '08.50','30 menit','10.15','90 menit','25 menit','60 menit','15 menit','Minggu']
paths = set(itertools.permutations('TTUU'))
avoid = 0
for path in paths:
    x=y=0
    visited=[]
    for step in path:
        x += step=='T'
        y += step=='U'
        visited.append((x,y))
    avoid += (1,1) not in visited
hard = [sum((4-k)**2 for k in range(1,4)), math.comb(3,2)*math.comb(4,2), '10 cm','2 cm',
        2*3*4-2*2*3, sum(2*(a+b)==20 for a in range(1,10) for b in range(1,a)),
        '8 cm',len(paths),avoid,math.comb(5,2),'timur laut','selatan','selatan','20 cm','8 cm',
        '8 cm','4 cm','28 cm','Selesai 5 menit setelah tutup','09.25','12 cm',3,8,'barat laut',
        'timur','Tidak pernah tepat sama pada akhir giliran.',5,'08.30','00.40','95 menit',
        '25 menit','Selasa','20 menit','09.15','10.10','6 cm','32 cm','12 blok','08.10','08.16']
answers = easy + medium + hard
assert len(rows) == len(answers) == 100
errors = [(i, row[row['kunci'].lower()], str(answer)) for i, (row, answer) in enumerate(zip(rows, answers), 1)
          if row[row['kunci'].lower()] != str(answer)]
if errors:
    raise SystemExit(f'Answer mismatches: {errors}')
print('100 answer keys checked; no mismatch.')

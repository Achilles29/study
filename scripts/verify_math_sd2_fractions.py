#!/usr/bin/env python3
"""Recalculate keys for the grade 2 fraction draft."""
import csv
import itertools
import math
from pathlib import Path

FILE = (Path(__file__).resolve().parents[1] / 'docs/kurikulum/kelas-02-sd/bank-soal/matematika'
        / '05-pecahan-setengah-dan-seperempat/draf.csv')
with FILE.open(encoding='utf-8-sig', newline='') as file:
    rows = list(csv.DictReader(file))

easy = ['setengah isi kotak','seperempat kertas','setengah kue',2,4,
        'Tidak, karena kedua bagian tidak sama besar',4,2,5,3,6,4,3,5,3,
        'setengah pizza','1/2','1/4','sama besar','Setengah',1,2,18,9,7,10,'seperempat',3,
        'Tidak, karena ukuran kue asal berbeda','satu kue utuh']
medium = [4,6,15,4,8,16,12,12,18,'seperempat',10,8,2,2,3,2,'setengah pita',2,1,2,
          'Keduanya sama banyak',1,1,8,'seperempat',3,'Tidak dapat, karena jumlahnya 14',24,20,'seperempat kue']
rectangles = lambda area: sum((5-h)*(5-w) for h,w in itertools.product(range(1,5),repeat=2) if h*w==area)
hard = [3*4, (9//3*4)*2, 5*4, (8//2)*4,
        next(n for n in range(1,31) if n%4==0 and (n//4)%2==0 and (n//2)%3==0),
        sum(n%4==0 and n//2>6 for n in range(1,21)),
        20-(20//2+20//4-3), next(a for a in range(0,37,4) if a+(2*a)==36),
        'Tidak dapat ditentukan','Sama besar, masing-masing setengah persegi','seperempat',
        24//2//2,'1 sentimeter','seperempat dari kedua kue bersama-sama',
        next(n for n in range(4,41,4) if 3*n//4-2==n//4+2),
        '12 sentimeter','seperempat',math.comb(4,2)**2,3*4*2,4*4,
        'Tidak bisa, karena 18 tidak habis dibagi 4',2*next(n for n in range(4,41,4) if n//2+n//4==9),
        next(n for n in range(4,41,4) if (n-4)//2==n//4 and (n-4)%2==0),
        3,sum(2*a+b==6 for a in range(1,4) for b in range(1,7)),2**4,
        'Tidak, karena setengah terdiri atas dua kelompok seperempat yang sama banyak',
        'Tidak mungkin, karena 16 tidak habis dibagi 5',1,4*(16//4+3)-16,'Tidak mungkin.',
        16-16//4-(16-16//4)//4-16//2,12,36//(2+4)*2,56//(2+3*4)*4,
        4*3,rectangles(4)-rectangles(8),3-8//4,
        next(n for n in range(4,41,4) if n//2+3*n//4==15),'A 8, B 12']
answers = easy + medium + hard
assert len(rows) == len(answers) == 100
errors = [(i, row[row['kunci'].lower()], str(answer)) for i, (row, answer) in enumerate(zip(rows, answers), 1)
          if row[row['kunci'].lower()] != str(answer)]
if errors:
    raise SystemExit(f'Answer mismatches: {errors}')
print('100 answer keys checked; no mismatch.')

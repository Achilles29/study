#!/usr/bin/env python3
"""Check data and pictogram answer keys with arithmetic and enumeration."""
import csv
import itertools
import math
from pathlib import Path

FILE = (Path(__file__).resolve().parents[1] / 'docs/kurikulum/kelas-02-sd/bank-soal/matematika'
        / '08-data-dan-diagram-gambar/draf.csv')
with FILE.open(encoding='utf-8-sig', newline='') as file:
    rows = list(csv.DictReader(file))

easy = [3,'Dina',6,'kutilang','merah dan kuning',0,'mas','●●●●','Bola dipilih 4 anak',2,3,2,3,
        'biru',4,2,7,2,5,'kupu-kupu dan lebah','B','menggambar',4,'jeruk',4,5,
        'A dan B sama banyak',3,5,'merah, putih, biru']
medium = [2,14,2,4,2,5,5,'B, lebih banyak 2',10,4,12,7,6,6,'★★★★',16,
          'Merah dan biru sama banyak',2,4,4,3,'cerita, pengetahuan, komik',2,2,4,3,4,3,14,
          'Tidak dapat ditentukan dari data tersebut']
hard = [4,next(b for b in range(31) if b+(b+4)+(b+2)==30),15,
        sum(10+y<=18 for y in range(7,19)),
        next(b+1 for b in range(19) if (b+2)+b+(b+1)+(b-1)==18),
        max(0,8+7-10),20-(8+7-5),((12-4+4)//2)-1,
        sum(b+c==10 and b>c for b in range(1,11) for c in range(1,11)),
        'Keduanya sama banyak',12-3-2,math.ceil(13/3),
        min(max(x) for x in itertools.combinations(range(1,13),4) if sum(x)==12),
        (8-6)+(7-6),(10-6)//2,(4+2)//2,6//(4-2),8-(12-9),
        sum(r>b and y>g for r,b,g,y in itertools.permutations((1,2,3,4))),
        abs((7-2)-(3+2)),
        'Catatan tidak sesuai karena jumlah pilihan 8 melebihi 5 anak',
        len(range(max(0,8+7-10),min(8,7)+1)),3*4+3+4,2*math.comb(4,2),4**3,
        'Merah pasti paling banyak dipilih oleh seluruh murid sekolah.',
        'Data tidak dapat digambarkan tepat dengan aturan itu.',4,
        sum(b+g==9 and sum(v==max(6,b,g) for v in (6,b,g))==2 for b in range(10) for g in range(10)),
        'Belum dapat dibandingkan tanpa keterangan nilai gambar.',
        'Tepat dua buku yang sama dipindahkan dari A ke B.','Selasa dan Rabu',3,math.factorial(3),
        max(b for b in range(21) for g in range(4,21) if 6+b+g==20 and b>=g+2),
        sum(('merah','merah','biru')[i%3]=='merah' for i in range(4,12))-
        sum(('merah','merah','biru')[i%3]=='biru' for i in range(4,12)),
        sum(a>b>1 and a+b==7 for a in range(1,8) for b in range(1,8)),6+4+1,(17-(2*2+1)-3*2)//2,6]
answers = easy + medium + hard
assert len(rows) == len(answers) == 100
errors = [(i, row[row['kunci'].lower()], str(answer)) for i, (row, answer) in enumerate(zip(rows, answers), 1)
          if row[row['kunci'].lower()] != str(answer)]
if errors:
    raise SystemExit(f'Answer mismatches: {errors}')
print('100 answer keys checked; no mismatch.')

#!/usr/bin/env python3
"""Independently check minimum-edit spelling draft answers."""
from functools import lru_cache
import csv
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
FILE=ROOT/'docs/kurikulum/kelas-02-sd/bank-soal/bahasa-indonesia/05-menulis-kalimat-dengan-ejaan-awal/draf.csv'
with FILE.open(encoding='utf-8-sig',newline='') as f:rows=list(csv.DictReader(f))
def answer(n):
    row=rows[60+n-1]
    return row[row['kunci'].lower()]
def edit_cost(src,dst):
    @lru_cache(None)
    def visit(i,j):
        if i==len(src) and j==len(dst):return 0
        candidates=[]
        if i<len(src) and j<len(dst):
            a,b=src[i],dst[j]
            if a==b:candidates.append(visit(i+1,j+1))
            elif a.isalpha() and b.isalpha() and a.casefold()==b.casefold():candidates.append(1+visit(i+1,j+1))
            elif a in '.?' and b in '.?':candidates.append(1+visit(i+1,j+1))
        if j<len(dst) and dst[j]==' ':candidates.append(1+visit(i,j+1))
        return min(candidates,default=1000000)
    return visit(0,0)
checks=[
 (7,'sasa membaca buku diTaman?','Sasa membaca buku di taman.',4,'Empat.'),
 (11,'kiki datang. bima menyapa kiki.','Kiki datang. Bima menyapa Kiki.',3,'Tiga.'),
 (15,'ani pergi ke pasar? ia membeli roti?','Ani pergi ke pasar. Ia membeli roti.',4,'Empat.'),
 (18,'pada hari minggu, riko pergi ke Bogor.','Pada hari Minggu, Riko pergi ke Bogor.',3,'Tiga.'),
 (28,'aku membaca bukudi taman.','Aku membaca buku di taman.',2,'Dua.'),
 (39,'Sinta bertemu Beni pada hari jumat.','Sinta bertemu Beni pada hari Jumat.',1,'Satu.'),
]
for n,original,fixed,cost,expected in checks:
    assert edit_cost(original,fixed)==cost,(n,original)
    assert answer(n)==expected,(n,answer(n),expected)
target='Rini membaca di kelas.'
candidates=['Rini membaca di kelas.','rini membaca dikelas.','rini Membaca dikelas?','Rini membaca diKelas?']
assert [edit_cost(x,target) for x in candidates]==[0,2,4,3]
assert answer(33)=='rini membaca dikelas.'
assert edit_cost('rani pergi kesekolah?','Rani pergi ke sekolah.')==3
assert answer(40)=='Tidak, diperlukan sedikitnya tiga perbaikan.'
print('PASS: eight minimum-edit answers verified with an independent edit model')

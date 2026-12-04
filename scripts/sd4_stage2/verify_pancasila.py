"""Finite checks for new Pancasila planning/data cases, independent of authoring exports."""
from itertools import combinations,permutations,product
from pathlib import Path
import json,csv
ROOT=Path(__file__).resolve().parents[2];checks=[]
def check(name,actual,expected):
 assert actual==expected,(name,actual,expected);checks.append({'case':name,'actual':actual,'expected':expected,'passed':True})
check('judul-tertukar',[i for i,(a,b)in enumerate(zip(['pidato','UUD','piagam'],['pidato','piagam','UUD']),1)if a!=b],[2,3])
check('dua-kartu-dua-penulis-batas-rantai',max(3,(6+1)//2),3)
check('satu-penulis-enam-tahap',2*3,6)
check('kartu-antre-revisi',{'A':sum(v=='A'for v in {'01':'B','02':'A','03':'B'}.values()),'B':sum(v=='B'for v in {'01':'B','02':'A','03':'B'}.values())},{'A':1,'B':2})
check('empat-pemakai-tiga-pergantian',sum([2]*4)+len(list(zip(range(4),range(1,4)))),11)
check('jadwal-A-sebelumB-Cbukanpertama',[''.join(p)for p in permutations('ABC')if p.index('A')<p.index('B')and p[0]!='C'],['ABC','ACB'])
check('pasangan-peran',[(g,r)for g in 'AB'for r in 'AC'if g!=r],[('A','C'),('B','A'),('B','C')])
check('waktu-bersama',sorted(set(['pagi','siang'])&set(['siang','sore'])&set(['pagi','sore'])),[])
# Packages: P=(paper2,bottle1,cost4), Q=(1,2,3), R=(0,1,1).
possible=[(4*p+3*q+r,p,q,r)for p,q,r in product(range(8),repeat=3)if 2*p+q>=2 and p+2*q+r>=2 and 4*p+3*q+r<=7]
check('biaya-minimum-penanda',min(possible),(5,1,0,1))
check('anggota-berbeda',len(set(range(1,9))|{1,2,3,9,10,11,12}),12)
check('anggota-belum-tercatat',len(set(range(1,15))-(set(range(1,9))|{1,2,3,9,10,11,12})),2)
check('hanya-senin',len(set(range(1,9))-{1,2,3,9,10,11,12}),5)
# Earliest one-at-a-time inspections of two boards after both drawing tasks of length2.
check('dua-papan-satu-pemeriksa',max(2,1)+2,4)
check('satu-papan-sudah-siap',max(2,1)+1,3)
check('stok-siap-sebelum-dua-belum-diperiksa',12+4-1,15)
check('stok-siap-sesudah-dua-layak',12+4-1+2,17)
plans=[(a+b,a,b,3*a+2*b)for a in range(4)for b in range(5)if 11<=3*a+2*b<=12]
check('wadah-minimum-awal',min(plans),(4,3,1,11))
plans=[(a+b,a,b,3*a+2*b)for a in range(3)for b in range(5)if 11<=3*a+2*b<=12]
check('wadah-satu-kartu3-hilang-minimum-kartu',min(p[0]for p in plans),5)
check('wadah-satu-kartu3-hilang-semua-minimum',sorted(p for p in plans if p[0]==5),[(5,1,4,11),(5,2,3,12)])
check('koreksi-rumah-dua-desa',[5-1,3+1],[4,4])
base=ROOT/'docs/kurikulum/kelas-04-sd/bank-soal/pendidikan-pancasila';out={'date':'2026-11-17','status':'passed','checks':checks,'limit':'Pemeriksaan logika/hitungan terbatas; bukan bukti seluruh semantik atau kalibrasi empiris kesulitan.'};(base/'VERIFIKASI-INDEPENDEN.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print('Pancasila finite checks:',len(checks),'passed')

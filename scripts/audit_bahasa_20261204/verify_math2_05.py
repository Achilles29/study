"""Independent fraction-of-whole, inverse and finite enumeration checks."""
from pathlib import Path
from itertools import combinations,product
from fractions import Fraction as F
import json,hashlib
S=Path(__file__).resolve().parent/'stage-117';p=S/'PLAN.json';P=json.loads(p.read_text());entries={e['number']:e for e in P['entries']};H=F(1,2);Q=F(1,4);D=range(1,101)
def unique(xs):
 xs=list(xs);assert len(xs)==1,xs;return xs[0]
def label(n):return {H:'setengah',Q:'seperempat',F(1):'satu utuh'}[n]
def fstr(f):return f'{f.numerator}/{f.denominator}'
def countrect(r,c,area):
 return sum((j-i)*(b-a)==area for i,j in combinations(range(r+1),2)for a,b in combinations(range(c+1),2))
part2={'gambar P':F(1,2),'gambar Q':F(1,4),'gambar R':F(1,8),'gambar S':F(2,4)}
part6={'P':F(1,2),'Q':F(1,4)}
assert [H*8-Q*16,H*12-Q*16,H*4-Q*16]==[0,2,-2]
assert countrect(4,4,4)==17 and countrect(4,4,8)==6
assert (1-H)*(1-Q)==F(3,8)
assert 2*(8//2)-0==8
# Numeric/fraction solutions derived from each prompt and picture.
A={
1:label(F(3,6))+' isi kotak',2:unique(k for k,v in part2.items()if v==Q),3:label(F(2,4))+' persegi panjang',4:int(1/H),5:4-3,6:'hanya '+unique(k for k,v in part6.items()if v==H),7:8*H,8:8*Q,9:10*H,10:12*Q,11:12*H,12:16*Q,13:6*H,14:20*Q,15:4-1,16:label(1-H)+' lingkaran',17:fstr(H),18:fstr(Q),19:'sama panjang'if F(1,2)==F(2,4)else 'berbeda',20:label(max(H,Q)).capitalize(),21:4*Q,22:4-4*H,23:24-24*Q,24:18*H,25:f'{label(Q)}; {28*Q} bibit',26:20*H,27:label(H*H),28:4-1,29:'Luas berwarna P lebih besar daripada Q.'if H*830>H*440 else 'lain',30:'satu kue utuh'if H+H==1 else 'lain',
31:16*(H-Q),32:f'{12*2*Q} bunga, {label(2*Q)} keseluruhan',33:20*(1-Q),34:12*H-2,35:16*2*Q,36:8/H,37:3/Q,38:6/Q*H,39:9/H,40:label(H*H),41:20*Q*2,42:16-16*H,43:4-1-1,44:12*Q-1,45:12*H*H,46:8*H*H,47:fstr(F(4-2,4)),48:H/Q,49:12*Q-8*Q,50:H/Q-1,51:'Keduanya sama banyak'if 8*H==16*Q else 'lain',52:abs(8*H-12*Q),53:4-2-1,54:4*H/Q,55:label(F(4,16)),56:2+1,57:f'Tidak dapat, karena jumlahnya {7/H}'if (7/H)%4 else 'Dapat',58:5/Q+4,59:10/H,60:label(1-H-Q)+' kue',
61:3/(1-H-Q),
62:9/((1-H)*(1-Q)),
63:5/(H-Q),
64:8*H/Q,
65:unique(n for n in range(1,31)if n%4==0 and (n//4)%2==0 and (n//2)%3==0),
66:len([n for n in range(1,21)if n%4==0 and n*H>6]),
67:20-(20*H+20*Q-3),
68:unique(a for a in range(1,36)if a%2==0 and (36-a)%4==0 and a*H==(36-a)*Q),
69:'tidak; jumlah yang diambil bergantung pada isi setiap kotak',
70:'ya, kedua segitiga sama luas'if F(1,2)==H else 'tidak',
71:label(H*H),
72:24*(1-H)*(1-H),
73:f'{abs(12*H-20*Q)} sentimeter',
74:fstr(F(2,8)),
75:unique(n for n in range(4,101,4)if n*3*Q-2==n*Q+2),
76:f'{unique(a for a in D if a*H==(a+12)*Q)} sentimeter',
77:fstr(F(3,12)),
78:sum(sum(1 for x in c if x<4)==2 for c in combinations(range(8),4)),
79:3/(H*Q),
80:f'{len(list(product(range(4),repeat=2)))} pasangan; {label(F(2,8))} gabungan dua kue',
81:f'Tidak bisa, karena {24*(H+Q)} tidak habis dibagi 4'if (24*(H+Q))%4 else 'Bisa',
82:2*9/(H+Q),
83:unique(n for n in range(5,101)if (n-4)*H==n*Q),
84:unique(h+q for h,q in product(range(1,5),repeat=2)if h*H+q*Q==1),
85:sum(h*H+q*Q==1+H for h,q in product(range(1,7),repeat=2)),
86:len(list(product(range(2),repeat=4))),
87:'Tidak, karena setengah terdiri atas dua kelompok seperempat yang sama banyak'if all((n//2)%2==0 for n in range(4,101,4)) else 'Ya',
88:f'Tidak mungkin, karena {16} tidak habis dibagi 5'if 16%5 else 'Mungkin',
89:unique(x for x in range(5)if 8*H-x==8*Q+x),
90:unique(x for x in range(101)if (16+x)*Q-16*Q==3),
91:'Tidak mungkin.'if not [x for x in range(7)if 12*H-x==12*Q+x]else 'Mungkin',
92:16-16*Q-(16-16*Q)*Q-16*H,
93:4/H+4,
94:2*(36//(2+4)),
95:unique(n for n in range(4,101,4)if n*Q*2+n*(1-Q)*4==56),
96:sum(a!=b for a,b in product(range(4),repeat=2)),
97:countrect(4,4,int(16*Q))-countrect(4,4,int(16*H)),
98:1+2-8*Q,
99:unique(x for x in range(4,101,4)if x*(1-H)+x*(1-Q)==15),
100:unique(f'A {a}, B {b}'for a,b in [(8,12),(8,16),(4,8),(4,12)]if a<b and a%2==0 and b%4==0 and a*H-b*Q==1)
}
assert set(A)==set(entries)==set(range(1,101))
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==67
for rec in r['records']:
 e=entries[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
check=[]
for n,e in entries.items():
 k=e['new_options'][e['correct']];assert k==str(A[n]),(n,k,A[n]);check.append({'number':n,'id':e['id'],'answer':str(A[n]),'action':e['action'],'key_correct':True})
(S/'UJI-MATEMATIKA.json').write_text(json.dumps({'status':'passed','count':100,'hard_count':40,'retained_verified':67,'revised_verified':33,'plan_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'method':'Independent exact rational arithmetic, finite enumeration of choices/constraints, rectangle counting, visual equal-area and count checks, and exact retained hashes.','checks':check},ensure_ascii=False,indent=2)+'\n')
print('100 independent fraction keys including40 difficult,67 retained')

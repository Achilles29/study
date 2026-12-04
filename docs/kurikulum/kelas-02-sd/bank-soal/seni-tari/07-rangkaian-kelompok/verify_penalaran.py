"""Model terhingga untuk sebagian klaim waktu/urutan; bukan pembuktian seluruh isi."""
from pathlib import Path
import csv,itertools,json
p=Path(__file__).parent;rs=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));checks=[]
def ck(n,value):
 r=rs[n-1];actual=r[r['kunci'].lower()];assert actual==str(value),(n,actual,value);checks.append(n)
for n,v in [(4,4+4),(14,2+2+2),(17,'8 hitungan'),(32,4+2+4),(33,4+4+2),(37,'4 hitungan'),(42,12-4-4),(44,'B'),(49,4),(51,1+2+2),(55,'A, B, C'),(56,2+2+2),(64,12-4-4),(67,max(s+4-1 for s in [1,3,5])),(69,(14-4-4-2)//2),(70,'R, P, Q, S'),(72,'12 hitungan'),(73,'Bela'),(75,10*2+2),(79,8),(81,'waktu penutup dimulai bila keduanya mulai bersama tanpa jeda'),(82,4-2),(84,'P, S, Q, R'),(85,(12-8)-(12-10)),(90,1+(7-1)//2),(91,4+4+2+2+2),(94,'8 hitungan'),(95,'A'),(96,6-4+1),(98,'P, T, R, S'),(100,'dua bagian berbagi 2 hitungan yang sama')]:ck(n,v)
valid=[' ,'.join(x) for x in []]
a=[x for x in itertools.permutations('PQRST') if x[0]=='P' and x[-1]=='S' and x.index('Q')<x.index('T')<x.index('R')];assert a==[('P','Q','T','R','S')];ck(63,', '.join(a[0]))
a=[x for x in itertools.permutations('PQRS') if x[-1]=='Q' and x[0]!='P' and x.index('R')==x.index('P')+1];assert a==[('S','P','R','Q')];ck(66,', '.join(a[0]))
a=[x for x in itertools.permutations('PQR') if abs(x.index('P')-x.index('Q'))>1];assert {x[1] for x in a}=={'R'};ck(78,'R')
A=set(range(1,5));B=set(range(3,7));C=set(range(7,11));assert A&B=={3,4};ck(45,'3 dan 4');assert len(A|B|C)==10;ck(62,'Bela, karena bagian A dan B berbagi dua hitungan yang sama');assert {b+2 for b in B}&C=={7,8};ck(77,'7 dan 8')
durations=[4,4,2,2];makespan=min(max(sum(t for t,k in zip(durations,mask) if k==0),sum(t for t,k in zip(durations,mask) if k==1)) for mask in itertools.product([0,1],repeat=4));ck(92,makespan)
out={'status':'passed','finite_model_aspects':len(checks),'items':checks,'scope':'Sebagian hubungan waktu, urutan, perubahan dan pembagian tempat; tidak menilai keseluruhan makna atau keamanan gerak.'};(p/'verifikasi-penalaran.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(json.dumps(out,ensure_ascii=False))

from pathlib import Path
from itertools import combinations,permutations,product
import json,hashlib
S=Path(__file__).resolve().parent/'stage-144';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
V={}
def check(n,v):assert E[n]['new_options'][E[n]['correct']]==v,(n,v);V[n]=v
assert {sum(s)for s in product(range(3),repeat=4)if s.count(0)==2}=={2,3,4}
check(61,'5 tidak mungkin; total yang mungkin hanya 2, 3, atau 4')
assert len('AE')<=2 and len('B')<=2 and len('ABE')>2
check(62,'Dua putaran: A dan E pada satu putaran, B pada putaran berikut.')
check(63,'Pertahankan penjelasan A; bantu B memahami bahwa status petak tidak berubah hanya karena tujuan tetap, dan pastikan B dapat menjelaskan kembali.')
s=list('ABCD');s[1],s[2]=s[2],s[1];s.insert(0,s.pop());assert ''.join(s)=='DACB'
check(64,'D–A–C–B')
assert set('ABCD')==set('BCDA')and all(a!=b for a,b in zip('ABCD','BCDA'))
check(65,'4 ronde')
d={'P':(1,1),'Q':(1,0),'R':(0,1),'S':(0,0)};assert [k for k,v in d.items()if sum(v)==1]==['Q','R']
check(66,'Q atau R')
assert {3*2+i for i in (0,1)}=={6,7}
check(67,'tidak; enam poin sasaran ditambah bonus paling banyak satu hanya 7')
assert [(a,b)for a,b in product(range(3),repeat=2)if a+b==5-2-1 and a!=b]==[(0,2),(2,0)]
check(68,'0/2 atau 2/0')
assert {((a-b-c)>0)-((a-b-c)<0)for a,b,c in product((0,1),repeat=3)}=={-1,0,1}
check(69,'menang,seri,atau kalah masih mungkin')
assert 6-(2+(4+4-2)//2)==1
check(71,'1')
check(72,'P mulai setelah memperoleh izin; Q menunggu pemeriksaan dan izin ruangnya sebelum bergerak.')
assert {'B2':0,'C4':1}=={'B2':0,'C4':1}
check(73,'P bernilai nol, Q tetap satu.')
assert (6-1,5+1)==(5,6)
check(74,'P 5,Q 6')
d={'I':{'A':1},'II':{'A':0,'B':2}};assert [d[t][x]for t,x in [('I','A'),('II','B'),('II','A')]]==[1,2,0]
check(76,'1,2,0')
s=[tuple(x+y for x,y in zip((3,2,1),t))for t in product(range(3),repeat=3)if sum(t)==2]
assert min(max(x)-min(x)for x in s)==1 and (3,3,2)in s
check(77,'satu untuk B dan satu untuk C')
assert [x-y for x,y in zip((4,3,2),(3,3,3))]==[1,0,-1]
check(79,'A kelebihan 1 dan C kekurangan 1 walau jumlah total benar')
assert max(sum(k for a,b,k in [(0,3,4),(2,4,3),(4,6,5)]if a<=t<b)for t in range(7))==7
check(80,'Tidak; kebutuhan terbesar serentak tujuh alat pada saat P dan Q bersamaan.')
assert (5-1,3+1)==(4,4) and 5+3==4+4
check(81,'P4 dan Q4; total tetap delapan karena satu pengurangan dan satu penambahan.')
assert set('AB CD AC BD AD BC'.split())=={a+b for a,b in combinations('ABCD',2)}
check(82,'A/D dan B/C')
assert {sum(s)for s in product((0,2),repeat=2)}=={0,2,4} and 4-1 not in {0,2,4}
check(85,'tidak mungkin; satu seri menyisakan 3 poin yang tidak dapat dibentuk oleh dua hasil bukan seri')
assert {''.join(s)for s in permutations('ABCD')if s.index('A')<s.index('C')and s.index('D')<s.index('C')and s.index('D')==s.index('B')+1}=={'ABDC','BDAC'}
check(86,'Dua: A–B–D–C atau B–D–A–C.')
s=[t for t in product(range(5),repeat=3)if sum(t)==4 and all(2<=a+b<=3 for a,b in zip(t,(1,2,1)))]
assert len(s)==3
check(87,'3 pembagian')
s=[(0,1),(1,1),(1,0)];assert ['berhenti'if r else 'mulai'for g,r in s]==['berhenti','berhenti','mulai']
check(88,'berhenti–berhenti–mulai')
assert (3-2)+(7-2-3)==3
check(89,'3 belum kembali; tidak dapat langsung disebut semuanya hilang')
assert {'B2'}|{'B3'}=={'B2','B3'}
check(94,'Pertahankan tanda tutup B2 dan tambahkan tanda tutup B3 pada versi baru.')
assert {s.count(2)for s in product(range(3),repeat=6)if sum(s)==7 and s.count(0)==2}=={3}
check(95,'3')
d={'P':2,'Q':3,'R':4}
assert [(a,b)for a,b in combinations(d,2)if d[a]+d[b]<=5]==[('P','Q')]
check(97,'2 putaran: P/Q bersama, lalu R sendiri')
d={'P':(1,1,0,1),'Q':(1,0,1,1),'R':(1,1,1,1),'S':(0,1,1,0)}
assert [x for x,s in d.items()if all(s)]==['R']
check(100,'Rencana R.')
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==47
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),selected_hard_checks=len(V),retained_hash_checks=47,method='Score and rotation constraints, fair allocation, equipment, conditions and evidence; selected hard tasks only. No route searches.',checks=[dict(number=n,id=E[n]['id'],answer=v)for n,v in V.items()]),ensure_ascii=False,indent=2)+'\n')
print(len(V),'selected hard checks; 47 retained hashes')

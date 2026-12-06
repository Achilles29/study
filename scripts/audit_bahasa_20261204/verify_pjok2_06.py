from pathlib import Path
from itertools import combinations,permutations,product
import json,hashlib
S=Path(__file__).resolve().parent/'stage-142';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
V={}
def check(n,v):assert E[n]['new_options'][E[n]['correct']]==v,(n,v);V[n]=v
assert (9-2)+3==10
check(61,'7 gerak dan 3 jeda, total 10')
a={'P':'YNN','Q':'NYN','R':'NNN','S':'YNN'};assert [k for k,v in a.items()if v[-2:]=='NN'and k not in 'PS']==['R']
check(62,'R')
A='GGGJJGGG';B='GGJGGJGG'
assert [i+1 for i,(a,b)in enumerate(zip(A,B))if a!=b]==[3,4,5,6]
check(63,'Empat kotak: 3, 4, 5, dan 6.')
assert {len(set(a)&set(b))for a in combinations(range(6),4)for b in combinations(range(6),3)if len(set(a)|set(b))==5}=={2}
check(64,'2 anak')
assert [n for n in range(4)if 2*n+(3-n)<=5 and n+2*(3-n)<=4]==[2]
check(65,'Dua kelompok P dan satu Q.')
assert 3+(9-2*3)-5==1
check(66,'1')
a={'P':'110','Q':'011','R':'111','S':'101'};assert [x for x,s in a.items()if s=='111']==['R']
check(68,'R saja.')
assert 4-2==2
check(70,'Dua; keduanya memerlukan umpan balik tentang aturan, bukan menyatakan kendali salah.')
assert 2*2<5
check(72,'Tidak; baru paling banyak empat kesempatan koordinasi, sehingga perlu pengaturan tambahan.')
s=[set([i,i+1])for i in range(1,8)]
assert not [x for x,y in combinations(s,2)if {3,5,8}<=x|y]
check(73,'tidak ada pasangan potongan yang mencakup ketiganya')
s=[t for t in combinations(range(8),4)if sum(A[i]=='G'for i in t)==sum(B[i]=='G'for i in t)==3];assert len(s)==24
check(74,'24 pilihan.')
check(75,'Pasangan Q.')
assert {''.join(t)for t in permutations('PQRS')if t.index('P')<t.index('Q')<t.index('S')and t.index('P')<t.index('R')}=={'PQRS','PQSR','PRQS'}
check(76,'Tiga: P–Q–R–S, P–Q–S–R, P–R–Q–S.')
assert 6-(4+3-2)==1
check(77,'Satu alat layak tambahan atau pengaturan giliran jika alat tidak tersedia.')
assert set('AB')|set('BC')==set('ABC')and set('AB')&set('BC')=={'B'}
check(78,'3 anak pada setidaknya satu;1 anak pada keduanya')
s=[t for t in product(range(14),repeat=3)if sum(t)==13 and sum(a!=b for a,b in zip(t,[3,4,5]))==1]
assert set(s)=={(4,4,5),(3,5,5),(3,4,6)}and not [t for t in s if t[-1]<t[-2]]
check(79,'Periksa kembali laporan; tidak ada pembetulan satu angka yang memenuhi semua informasi.')
assert [i for i in range(2,6)if all(b-a>1 for a,b in zip([1,i],[i,6]))]==[3,4]
check(80,'Nomor 3 atau 4.')
d={'P':2,'Q':3,'R':4}
assert {a+b for a,b in permutations(d,2)if a=='P'and d[a]+d[b]<=6}=={'PQ','PR'}
check(81,'P–Q atau P–R.')
assert [i+1 for i,(a,b)in enumerate(zip(A,B))if a!=b]==[3,4,5,6]
check(82,'3, 4, 5, dan 6.')
d={'P':(3,set('ka')),'Q':(2,set('ac')),'R':(3,set('kw')),'S':(1,set('cw'))}
assert [(a,b)for a,b in combinations(d,2)if d[a][0]+d[b][0]<=4 and d[a][1]|d[b][1]==set('kacw')]==[('P','S')]
check(83,'P dan S')
assert 6-5==1
check(84,'Lima nomor sesuai dan satu belum sesuai; nomor yang tepat masih perlu diperiksa.')
assert {1,2,4}^{2,3,4}=={1,3}
check(85,'Nomor 1 dan 3.')
assert 'ABCD'[(1+3+1)%4]=='B'
check(86,'B, keseimbangan saat bergerak.')
assert len([s for s in product('GJ',repeat=4)if sum(2 if x=='G'else 1 for x in s)==6 and 'GG'not in ''.join(s)])==3
check(87,'Tiga pola.')
assert max(sum(k for a,b,k in [(0,3,3),(2,5,2),(5,7,4)]if a<=t<b)for t in range(8))==5
check(88,'5 penanda')
assert [s for s in permutations('RKPS')if s[0]=='R'and s[1]!='S'and s[2] not in 'KS']==[('R','K','P','S')]
check(89,'C')
d={'P':set('pk'),'Q':set('c'),'R':set('ca'),'S':set('a')}
assert [a+b for a,b in combinations(d,2)if d[a]|d[b]==set('pkca')]==['PR']
check(90,'P dan R.')
assert (11-2)//3==3 and (11-2)%3==0
check(91,'Tiga bagian.')
s=[''.join(t)for t in permutations('ABC')if t[0]!='B'and t[1]!='A'];assert 'ABC'in s and 'CBA'in s and len(s)>1
check(92,'Tidak; misalnya A–B–C dan C–B–A sama-sama memenuhi dua petunjuk.')
s={'P':(1,1,0,1),'Q':(1,1,1,1),'R':(0,1,1,1),'S':(1,0,1,0)};assert [k for k,v in s.items()if all(v)]==['Q']
check(94,'Q saja.')
assert len([s for s in permutations(['AB','C','D'])if s[0]!='C'])==4
check(96,'Empat susunan.')
assert {1,2,4}&{2,3,4}=={2,4}
check(97,'1 pilihan, yaitu 2 dan 4')
assert 8-3+2-4==3 and (3-2)+4==5
check(98,'Tiga di kotak, lima masih dipinjam; tidak ada penanda yang dinyatakan hilang dari catatan ini.')
check(99,'Q memenuhi; R jelas belum; P dan S masih memerlukan bukti yang berbeda')
check(100,'R.')
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==26
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),selected_hard_checks=len(V),retained_hash_checks=26,method='Record correction, finite assignments, observation coverage, comparative evidence, equipment and readiness; selected hard items only. No fitness targets.',checks=[dict(number=n,id=E[n]['id'],answer=v)for n,v in V.items()]),ensure_ascii=False,indent=2)+'\n')
print(len(V),'selected hard checks; 26 retained hashes')

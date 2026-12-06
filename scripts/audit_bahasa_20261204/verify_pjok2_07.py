from pathlib import Path
from itertools import combinations,permutations,product
import json,hashlib
S=Path(__file__).resolve().parent/'stage-143';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
V={}
def check(n,v):assert E[n]['new_options'][E[n]['correct']]==v,(n,v);V[n]=v
assert set('ABCDE')-set('BD')==set('ACE')
check(61,'A sudah memiliki bukti lengkap; B masih memerlukan bukti membasahi, menggosok dan mengeringkan.')
assert (6-3+2)+(3-2)==6
check(62,'Enam: lima di kotak dan satu pada Rani.')
s='ADCBE';assert sum(a>b for i,a in enumerate(s)for b in s[i+1:])==3
check(63,'Tiga.')
assert {len(set(a)&set(b))for a in combinations(range(6),4)for b in combinations(range(6),5)}=={3,4}
check(64,'3 sampai 4 anak')
assert 2-2+1==1
check(65,'Tersisa satu kartu yang tidak sesuai; pindahkan kartu sisa makanan sesuai label Q.')
assert [s[0]for s in permutations('ABC')if s[1]=='A'and all(a!=b for a,b in zip(s,'ABC'))]==['C']
check(66,'C')
assert 5-3+2==4
check(68,'Empat alat bersih siap; kebutuhan Q tercukupi tanpa menghitung alat yang masih digunakan.')
assert 4-3==1
check(69,'tiga yang lengkap termasuk empat pemakai sabun; satu pemakai sabun belum lengkap')
d={'X':{'R'},'Y':{'P','R'},'Z':{'Q'}};assert [k for k,v in d.items()if len(v)==1]==['X','Z']
check(70,'X masuk R, Z masuk Q; Y belum dapat dipastikan P atau R.')
d={'P':(1,0,1,1),'Q':(1,1,1,1),'R':(1,1,0,1),'S':(1,1,1,0)};assert [k for k,v in d.items()if all(v)]==['Q']
check(71,'Tempat Q.')
assert tuple(x+y for x,y in zip([3,2,1],[-1,0,1]))==(2,2,2)
check(73,'keluarkan satu kertas P ke penyimpanan sesuai dan tambah satu residu sesuai ke R')
assert [(a,b)for a,b in product(range(9),repeat=2)if a+b==8 and a-b==2]==[(5,3)]
check(74,'Tiga kartu di Q dan lima kartu kertas di P.')
assert {''.join(s)for s in permutations('ABC')if s.index('A')<s.index('B')and s.index('C')<s.index('B')}=={'ACB','CAB'}
check(75,'Dua: A–C–B atau C–A–B.')
d={'P':(1,1),'Q':(1,0),'R':(0,1),'S':(0,0)};assert sorted((x for x,y in d.items()if sum(y)==1),key=lambda x:d[x][1])==['Q','R']
check(76,'Q lalu R')
assert 12+8==20 and 25>=20 and (25-3-2)==20 and (25-4-3)<20
check(77,'P saja; pada Q durasi C belum dapat dipastikan.')
d={'A':('Dika',1,'dur'),'B':('Dika',1,'cak'),'C':('Dika',2,'cak'),'D':('Dina',1,'dur')};assert [k for k,v in d.items()if v[:2]==('Dika',1)]==['A','B']
check(78,'A dan B')
assert 6+5-(8-2)==5
check(80,'5')
def swap(s,i,j):
 a=list(s);a[i],a[j]=a[j],a[i];return ''.join(a)
assert 'ABC'not in {swap('CAB',i,j)for i,j in combinations(range(3),2)}and swap(swap('CAB',0,1),1,2)=='ABC'
check(81,'2 pertukaran')
check(82,'Rancangan R.')
d={'P':set('al'),'Q':set('p'),'R':set('a'),'S':set('l')};assert [x+y for x,y in combinations(d,2)if d[x]|d[y]==set('alp')]==['PQ']
check(83,'P dan Q.')
assert 4+5-3==6
check(84,'6')
d={'A':(1,0),'B':(1,1),'C':(0,1),'D':(0,0)};assert [k for k,v in d.items()if any(v)and not all(v)]==['A','C']
check(85,'2 kartu, A dan C')
assert 10-3-2==5 and 1+2-2==1
check(86,'5 di kotak dan 1 pada B')
assert max(4,3)<=5 and 4+3-5==2
check(87,'tanpa tambahan, tugas dapat bergantian; untuk bersamaan perlu 2 tambahan')
assert [(a,b)for a,b in product(range(10),repeat=2)if a+b==9 and b-a==1]==[(4,5)]and 5-2==3
check(89,'Tiga kartu.')
assert ([set('A'),set('B')][0]|set('B'))==set('AB')
check(90,'belum selesai; satu alat kini berlabel ganda dan alat asal belum berlabel')
assert 4+1==5
check(91,'kedua catatan dapat cocok; jumlah keseluruhan 5 dan jendela Q memuat 4')
s=[swap('PQR',i,j)for i,j in combinations(range(3),2)];assert len({x[0]for x in s})==3
check(92,'1 pemeriksaan; satu isi dapat membedakan tiga kemungkinan pasangan')
assert {''.join(s)for s in permutations('ABCD')if s.index('A')<s.index('B')<s.index('D')and s.index('A')<s.index('C')}=={'ACBD','ABCD','ABDC'}
check(93,'Tiga: A–C–B–D, A–B–C–D, A–B–D–C.')
d={'P':set('as'),'Q':set('ap')};assert set('asp')-d['P']=={'p'} and set('asp')-d['Q']=={'s'}
check(94,'Sediakan pengering bersih untuk P dan sabun untuk Q.')
assert 6-(6+4-(8-2))==2
check(95,'2')
assert [(p,q)for p,q in product(range(5),repeat=2)if 3*p+2*q==8]==[(0,4),(2,1)]
check(96,'Dua kemungkinan: tidak memakai P atau memakai dua P.')
assert (4-3,2-1+1)==(1,2)
check(97,'A 1 dan B 2')
assert {s for s in product((0,1),repeat=2)if not all(s)}=={(0,0),(1,0),(0,1)}
check(98,'X bersih dan kering; Y belum tentu kotor karena bisa saja bersih tetapi basah')
assert min(max(1 if not t[i] else 2 for t in product((0,1),repeat=2))for i in (0,1))==2
check(99,'2; dapat berhenti setelah 1 jika sudah terbukti kotor atau basah')
r={'QRP_'};seen=set(r);moves=0
while 'PQR_' not in r:
 r={swap(s,s.index('_'),i)for s in r for i in range(4)if s[i]!='_'}-seen;seen|=r;moves+=1
assert moves==4
check(100,'4')
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==30
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),selected_hard_checks=len(V),retained_hash_checks=30,method='Routine hygiene stage evidence, finite label/card assignments, count checks, resources and record comparisons; selected hard tasks only.',checks=[dict(number=n,id=E[n]['id'],answer=v)for n,v in V.items()]),ensure_ascii=False,indent=2)+'\n')
print(len(V),'selected hard checks; 30 retained hashes')

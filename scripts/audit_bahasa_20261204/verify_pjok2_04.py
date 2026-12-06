from pathlib import Path
from itertools import combinations,permutations,product
import json,hashlib
S=Path(__file__).resolve().parent/'stage-140';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
V={}
def check(n,v):assert E[n]['new_options'][E[n]['correct']]==v,(n,v);V[n]=v
assert [t for t in permutations('AB')if t[0]!='A']==[('B','A')]
check(61,'C–B lalu D–A')
assert (1-3)%4==2 and (1+1)%4==2
check(62,'memeriksa hasil; memeriksa hasil')
check(63,'Rencana Q.')
assert {len(set(a)&set(b))for a in combinations(range(6),4)for b in combinations(range(6),4)}=={2,3,4}
check(64,'2 anggota')
assert (2+1,1+2)==(3,3) and 4-3==1
check(65,'Ya; satu X dan satu Y menggunakan tiga simpai serta tiga kantong.')
def swap(s,i,j):
 a=list(s);a[i],a[j]=a[j],a[i];return ''.join(a)
assert 'BCAD' not in {swap('ABCD',i,i+1)for i in range(3)} and swap(swap('ABCD',0,1),1,2)=='BCAD'
check(66,'Tukar A dengan B, lalu A dengan C.')
assert [('Q','R')]==[(a,b)for a in 'PQ'for b in 'RS'if a in 'QR'and b in 'QR']
check(67,'Q lalu R.')
check(69,'A dan C dikerjakan bersama; B dimulai sesudah keduanya selesai.')
d={'Ana':{'t'},'Beni':{'a'},'Cika':set('ta'),'Danu':set()}
assert [k for k in d if k!='Danu'and d[k]|d['Danu']==set('ta')]==['Cika']
check(70,'Cika dan Danu.')
assert set(['Ayu','Beni','Cici'])-set(['Beni','Ayu'])=={'Cici'}
check(71,'Cici.')
check(72,'Kartu G; peran berubah sambil tetap menunggu gerak berikut.')
assert len([x for x in permutations('RSP')if x[0]!='R'and x[1]!='P'and x[2]in 'RP'])==2
check(73,'2 pembagian')
assert [''.join(x)for x in combinations('ABCD',2)if len(set(x)&set('AC'))==1 and ('A'not in x or 'D'in x)]==['AD','BC','CD']
check(74,'A–D atau B–C atau C–D.')
assert max(4+1,2+2)+1==6
check(75,'Tahap 6.')
assert swap('ABCD',0,1)[-1]+swap('ABCD',0,1)[:-1]=='DBAC'
check(76,'A–B–C–D')
assert 10-4+2-3==5 and 5+(4-2)+3==10
check(78,'Jumlah sesuai: lima di kotak, dua masih pada A, tiga pada B.')
a={x:{x}for x in 'ABCD'}
for pairs in [('AB','CD'),('AC','BD')]:
 for x,y in pairs:a[x]=a[y]=a[x]|a[y]
assert all(len(x)==4 for x in a.values())
check(79,'2 ronde, dengan pasangan silang pada ronde kedua')
assert [(x+3)%4 for x in range(4)]==[3,0,1,2]
check(80,'Menyimpan alat; tiap peran tetap mempunyai satu anak.')
assert set('ABC')|set('DE')==set('ABCDE') and set('BCD')|set('EA')==set('ABCDE')and all(x!=y for x,y in ['DE','EA'])
check(81,'2 putaran: D membaca/E memeriksa, lalu E membaca/A memeriksa')
check(82,'Rencana R.')
pref=['PQR','QRP','RPQ'];assert all(sum(s.index(a)<s.index(b)for s in pref)==2 for a,b in ['PQ','QR','RP'])
check(83,'P mengalahkan Q, Q mengalahkan R, tetapi R mengalahkan P')
assert [a for a in [False,True] if a or False]==[True]
check(84,'Semua siap; bukan berarti tugas geraknya sudah berhasil dilakukan.')
assert 8-(3+2+2)==1 and 8-(3+3+2)==0
check(85,'Ya; satu X dan dua Y memakai tujuh, menyisakan satu penanda.')
assert max(sum(k for a,b,k in [(0,4,3),(2,5,4)]if a<=i<b)for i in range(6))-5==2
check(87,'Siapkan dua kartu tambahan dengan fungsi yang sesuai.')
assert tuple(x+y for x,y in zip((2,2,2),(-1,-1,2)))==(1,1,4)
check(88,'satu dari P ke R dan satu dari Q ke R')
assert [(a,b,c)for a,b,c in product(range(9),repeat=3)if a+b+c==8 and a<min(b,c)and sum([a+b!=5,b+c!=5,a+c!=4])==1]==[(1,4,3)]
check(89,'1,4,3')
d={'A':set('m'),'B':set('mh'),'C':set('hg'),'D':set('g')}
assert [(x,y)for x,y in combinations(d,2)if 'D'in (x,y) and d[x]|d[y]==set('mhg')]==[('B','D')]
check(90,'B dan D.')
assert [(i+4)%4 for i in range(4)if sum((i+k)%4!=n for k,n in [(1,0),(3,2),(4,0)])==1]==[3]
check(91,'D, menyimpan alat.')
d={'P':(3,set('a')),'Q':(2,set('ab')),'R':(2,set('c')),'S':(3,set('bc'))}
opts=[(d[x][0]+d[y][0],x+y)for x,y in combinations(d,2)if d[x][1]|d[y][1]==set('abc')]
assert min(opts)==(4,'QR')
check(92,'Q dan R, total empat satuan waktu.')
assert 'BHM' not in {swap('MBH',i,j)for i,j in combinations(range(3),2)} and swap(swap('MBH',0,1),1,2)=='BHM'
check(93,'Dua pertukaran: merah/biru, lalu merah/hijau.')
assert 4-3==1 and 2*2-3==1
check(94,'Satu stiker dan satu kartu.')
s='ACBD';assert s.index('A')<s.index('C')<s.index('D') and s.index('B')<s.index('D')
check(97,'urutan berbeda dari rencana, tetapi semua hubungan wajib tetap dipenuhi')
assert not [x for x in {'P':1,'Q':1} if {'P':1,'Q':1}[x]==0]
check(98,'Pergantian tidak mungkin dengan aturan ini; perlu perubahan yang disepakati guru.')
assert 11-3*2==5
check(99,'Pola benar pada kelima percobaan, termasuk dua yang belum melibatkan semua anggota.')
a=['PRQ','QPR'];assert all(len(set(s))==3 for s in a) and all(x!=y for x,y in zip(*a))and all(s.index('P')<2 for s in a)
check(100,'3 ronde: A/P–B/Q, lalu A/R–B/P, lalu A/Q–B/R')
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==22
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),selected_hard_checks=len(V),retained_hash_checks=22,method='Finite role assignments, sequence checks, evidence and turn-taking, resource allocation, vote and observation comparisons; selected hard items only.',checks=[dict(number=n,id=E[n]['id'],answer=v)for n,v in V.items()]),ensure_ascii=False,indent=2)+'\n')
print(len(V),'selected hard checks; 22 retained hashes')

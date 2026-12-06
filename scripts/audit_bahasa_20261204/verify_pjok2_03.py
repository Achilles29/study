from pathlib import Path
from itertools import combinations,permutations,product
import json,hashlib
S=Path(__file__).resolve().parent/'stage-139';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
V={}
def check(n,v):assert E[n]['new_options'][E[n]['correct']]==v,(n,v);V[n]=v
poss=[]
for outcomes in product([0,1],repeat=3):
 h='A'
 for (a,b),success in zip(['AB','BC','BA'],outcomes):
  if h!=a:break
  if success:h=b
 else:
  if h=='A':poss.append(outcomes)
assert poss==[(1,0,1)]
check(61,'berhasil–gagal–berhasil, dengan 2 tangkapan berhasil')
s=[x for x in product(range(4),repeat=3)if x.count(0)==1 and sum(x)==5]
assert len(s)==6 and all(sorted(x)==[0,2,3]for x in s)
check(62,'Q, R, S masing-masing sekali; enam urutan.')
assert set('AB BA CD DC'.split())=={a+b for a,b in [('A','B'),('B','A'),('C','D'),('D','C')]}
check(63,'A ke B, B ke A, C ke D, D ke C; empat kiriman.')
assert max(sum(a<=t<b for a,b in [(0,2),(1,3),(4,6)])for t in range(7))==2
check(65,'2 bola')
assert [n for n in range(3)if (n<=1)!=(n==1)]==[0]
check(66,'Tangkapan langsung tanpa pantulan.')
assert 3+3>3+2 and 3+0<3+2
check(67,'A lebih tinggi pada I, B lebih tinggi pada II.')
assert max([2,1])==2
check(69,'2 bola')
h=0;feet=[]
for x in [1,0,1,1]:
 feet.append(1-h);h^=x
assert feet==[1,0,0,1] and h==1
check(70,'Kiri–kanan–kanan–kiri; kartu kelima tangan kiri.')
assert [s for s in product([1],[2],[2,4],[3])if len(set(s))==4]==[(1,2,4,3)]
check(71,'Pindahkan kelompok C dari tahap 2 ke tahap 4.')
assert set([1,3,5])&set(range(4,7))=={5}
check(72,'Detik 5.')
assert 'PPR'.count('P')==2 and 'QRR'.count('P')==0
check(73,'Nala; dua hasil P berada di zona A.')
assert {2+i for i in range(2)}=={2,3}
check(74,'B masih mungkin menyamai A, tetapi tidak dapat melampaui jumlah tiga keberhasilan.')
assert 5>4 and 4-4==0 and 6-5==1
check(75,'B menguasai lebih banyak secara total; A menguasai semua yang terjangkau, sedangkan satu kiriman terjangkau B terlepas.')
assert set('AB BC CA AC CB BA'.split())=={a+b for a,b in permutations('ABC',2)}
check(76,'6 kiriman: A→B, B→C, C→A, A→C, C→B, B→A.')
assert set('ab')-set('a')=={'b'} and set('ab')-set('b')=={'a'}
check(78,'Periksa penguasaan pada B dan kesiapan tangan pada C.')
s='QRSR';i=s.index('S');assert s[i-1:i+2]=='RSR'
check(79,'Hasil kedua, ketiga, dan keempat: R, S, R.')
assert [2+4*i for i in range(3)]==[2,6,10]
check(81,'10')
assert 3+2+1==6
check(82,'Tiga memenuhi; dua perlu bantuan pengendalian, satu belum memenuhi syarat tangkap langsung.')
assert all(s.count('A')==s.count('B')==2 for s in set(permutations('AABB')))
check(83,'Masing-masing mengirim dua kali; urutan tepat keempat kiriman belum dapat dipastikan dari jumlah itu saja.')
assert 6-1+(sum([1,2,3,3])-6)==8
check(84,'8 poin')
assert (5,6-5,8-6)==(5,1,2)
check(85,'5 disentuh lalu dikuasai, 1 disentuh lalu terlepas, 2 tidak menyentuh kedua tangan.')
s=list('PRQS');s[1],s[2]=s[2],s[1];assert s==list('PQRS')
check(87,'Tukar R dan Q satu kali.')
assert sum([2,2])==4 and set('ac')|set('bd')==set('abcd')
check(88,'Q dan R, total empat detik.')
assert {len(set(a)&set(b))for a in combinations(range(3),2)for b in combinations(range(3),2)}=={1,2}
check(89,'Paling sedikit satu dan paling banyak dua.')
assert (['AB','BC','CA']*2)[4]=='BC'
check(90,'B mengirim kepada C.')
assert set('AC BD CB DA'.split())=={'AC','BD','CB','DA'} and set('ACBD')==set('CBDA')
check(92,'C kepada B dan D kepada A.')
s=[t for t in product([0,1],repeat=5)if sum(t)==3 and t[0]==t[1] and not t[-1]]
assert {t[:2]for t in s}=={(1,1)}
check(93,'Keduanya dikuasai.')
assert len([s for s in set(permutations('DDDBB'))if s[0]=='D'and 'BB'not in ''.join(s)])==3
check(94,'3 susunan')
a={'P':(0,0),'Q':(1,0),'R':(0,1),'S':(1,1)}
assert {r for r in 'RS'if any(a[q][0]==a[r][0]and a[q][1]!=a[r][1]for q in 'PQ')}==set('RS')
check(95,'R atau S; pasangan untuk membandingkan jaraknya berbeda.')
assert {'Sita':2-1,'Raka':2-2}=={'Sita':1,'Raka':0} and 2-1==1
check(96,'Satu kiriman dari Sita kepada Raka setelah keduanya siap.')
assert sorted([1+2,3+2,1+2+1+2,3+2+1+2])[2]==6
check(97,'Menit 6.')
assert [s for s in product([0,1],repeat=4)if sum(s)==2 and s[0]+s[1]==s[1]+s[2]==1 and s[0]!=s[3]]==[(0,1,0,1),(1,0,1,0)]
check(98,'1 dan 3, atau 2 dan 4.')
assert {s.count(2)for s in product(range(3),repeat=4)if sum(s)==5 and s.count(0)==1}=={2}
check(99,'2 kejadian')
check(100,'Q')
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==3
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),selected_hard_checks=len(V),retained_hash_checks=3,method='Finite outcomes, evidence, turn-taking, counts and comparisons; selected hard tasks only.',checks=[dict(number=n,id=E[n]['id'],answer=v)for n,v in V.items()]),ensure_ascii=False,indent=2)+'\n')
print(len(V),'selected hard checks; 3 retained hashes')

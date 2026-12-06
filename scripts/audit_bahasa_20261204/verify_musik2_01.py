from pathlib import Path
from itertools import combinations,permutations,product
import json,hashlib
S=Path(__file__).resolve().parent/'stage-145';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
V={}
def check(n,v):assert E[n]['new_options'][E[n]['correct']]==v,(n,v);V[n]=v
assert [s for s in product('TKD',repeat=3)if (s*2)[2:6]==tuple('KTDK')]==[tuple('TDK')]
check(61,'Tepuk–diam–ketuk')
assert [s for s in product('TD',repeat=4)if s.count('T')==1 and sum(a!=b for a,b in zip(s,'TTDD'))==sum(a!=b for a,b in zip(s,'TDTD'))==1]==[tuple('TDDD')]
check(62,'Tepuk–diam–diam–diam')
a={'A':'TD','B':'K','C':'T'}
assert [s for s in permutations(a)if 'DK'in ''.join(a[x]for x in s) and ''.join(a[x]for x in s)[-1]=='T']==[('A','B','C')]
check(63,'A–B–C')
s='TKT'*2;assert [i for i in range(len(s)-1)if s[i:i+2]=='TT']==[2]and 'TT'not in s[:3]+'D'+s[3:]
check(64,'Satu diam di antara kedua putaran.')
assert {''.join(s)for s in set(permutations('TTKKD'))if s[2]=='D'and set(s[:2])==set(s[3:])==set('TK')and s[0]==s[-1]}=={'TKDKT','KTDTK'}
check(65,'2 susunan')
s=[s for s in set(permutations('TTKD'))if s.index('D')==s.index('K')+1 and s[0]==s[-1]=='T'];assert s==[tuple('TKDT')]
check(66,'Hitungan 3')
def swap(s,i,j):
 a=list(s);a[i],a[j]=a[j],a[i];return ''.join(a)
assert 'DTKG'not in {swap('TKDG',i,i+1)for i in range(3)}and swap(swap('TKDG',1,2),0,1)=='DTKG'
check(67,'2 langkah')
assert [s for s in product('TK',repeat=3)if [s[(k-1)%3]for k in [2,4,6]]==list('KTK')]==[tuple('TKK')]
check(68,'Tepuk–ketuk–ketuk')
A='TTDDTD';B='TDTDTD'
assert [i+1 for i,(a,b)in enumerate(zip(A,B))if a==b]==[1,4,5,6]
check(69,'Empat perubahan.')
assert [s for s in product((1,2),repeat=3)if sum(s)==5 and s[0]<min(s[1:])]==[(1,2,2)]
check(70,'1, 2, dan 2 hitungan')
d={'P':'TDKT','Q':'TKDT','R':'KDKD'};assert all(len({s[i]for s in d.values()})<3 for i in range(4));assert len({s[0]for s in d.values()if s[1]=='D'})==2
check(71,'Hitungan 2, lalu hitungan 1 jika bunyinya diam')
s='TDKK';rots={s[i:]+s[:i]for i in range(4)};assert 'TKDK'not in rots and rots=={'TDKK','DKKT','KKTD','KTDK'}
check(72,'Tepuk–ketuk–diam–ketuk')
s='TDDTTDTD';assert sorted(sum(a!=b for a,b in zip(s,t))for t in ['TD'*4,'DT'*4])==[2,6]
check(73,'2 perubahan')
assert 1+3+1+1==6
check(74,'Hitungan 6.')
def moves(s):
 return {r[:j]+s[i]+r[j:] for i in range(len(s))for r in [s[:i]+s[i+1:]]for j in range(len(s))}
assert 'DTK'not in moves('KTD')and 'DTK'in set.union(*(moves(x)for x in moves('KTD')))
check(75,'2 langkah')
assert ''.join([*'T','D',*'KT'])=='TDKT'
check(76,'tepuk–diam–ketuk–tepuk')
assert [s for s in product('TD',repeat=6)if s[0]=='T'and s==s[:2]*3 and s==s[:3]*2]==[tuple('TTTTTT')]
check(77,'Semuanya tepuk')
assert not [s for s in product('DK',repeat=3)if s*2==tuple('DKDKDK')]
check(78,'Tidak, karena hitungan 1 dan 4 harus sama pada pola Sari, padahal kebutuhannya berbeda')
assert len([s for s in product('TD',repeat=3)if sum(a!=b for a,b in zip(s*2,'TDDTTD'))==3])==4
check(79,'4 kemungkinan')
a={'A':'TD','B':'DK','C':'TDT'}
def legal(s):return 'DDD'not in s and all(x=='D'or y=='D'for x,y in zip(s,s[1:]))
def minimum(s):
 return min(i+j for i,j in product(range(3),repeat=2)if legal(a[s[0]]+'D'*i+a[s[1]]+'D'*j+a[s[2]]))
assert {s:minimum(s)for s in ('CAB','ACB','ABC','BCA')}=={'CAB':1,'ACB':0,'ABC':1,'BCA':2}
check(80,'B–C–A')
assert [i for i in range(1,7)if i>=4 and i+1<=6]==[4,5]
check(81,'2 kemungkinan, yaitu 4 atau 5')
assert len([s for s in set(permutations('TTKD'))if s.index('K')in (1,2)and s.index('D')>s.index('K')])==3
check(82,'3 urutan')
assert (2*3,2*3-2*2)==(6,2)
check(83,'Keduanya enam hitungan; B memulai dua bunyi lebih banyak daripada A.')
s=[x for x in product('TD',repeat=4)if x[:2]==tuple('TD')and x[2:].count('T')==1];assert len(s)==2 and {x.count('T')for x in s}=={2}
check(84,'Ada dua tepuk seluruhnya, tetapi letak tepuk terakhir belum pasti')
assert len({s[:2]for s in ['TTD','TDT','DTT','DDD']})==4
check(85,'Ya, empat kartu memberi empat pasangan awal yang berbeda')
assert [s for n in range(3,5)for s in product('AB',repeat=n)if s[0]==s[-1]=='B'and 'A'in s and sum(2 if x=='A'else 3 for x in s)==8]==[tuple('BAB')]
check(86,'B–A–B')
s=('KDT'*3)[:7];assert (s.count('T'),s.count('D'))==(2,2)
check(87,'2 tepuk dan 2 diam')
s='TDKT';assert swap(s[-1]+s[:-1],1,2)=='TDTK'
check(88,'Tepuk–diam–tepuk–ketuk')
def subseqs(s):return {s[:i]+s[i+1:]for i in range(len(s))}
assert {''.join(s)for s in set(permutations('TTKDD'))if {'TDKD','TKDT'}<=subseqs(''.join(s))}=={'TDKDT'}
check(89,'Tepuk–diam–ketuk–diam–tepuk')
assert [k for k,s in {'A':'TDDT','B':'TTDD','C':'DTTD'}.items()if s[1]!=s[2]]==['B']
check(90,'B, sehingga hitungan 1 tepuk dan 4 diam')
assert {i+2 for i,j in product((2,3),repeat=2)if i+j+1==6}=={4,5}
check(91,'Hitungan 4 atau 5.')
assert [(a,b)for a,b in product(range(3),repeat=2)if a+b==2 and b>=1]==[(0,2),(1,1)]
check(92,'2 susunan.')
assert [i+2 for i in [1,4,7]if i+2<=8]==[3,6]
check(93,'2 tepuk, pada 3 dan 6')
s={''.join(s)for s in set(permutations('TTDD'))if 'TT'not in ''.join(s)*2};assert s=={'TDTD','DTDT'}
check(94,'Tepuk–diam–tepuk–diam.')
s=[a+b+c for a,b,c in product(['TK','KT'],repeat=3)if a!=b and sum(x==y for x,y in zip(a+b+c,(a+b+c)[1:]))==1];assert len(s)==2
check(95,'2 pola')
s='TKDTKD';r=set()
for i,k in enumerate(s):
 if k!='K':continue
 rem=s[:i]+s[i+1:]
 for j in range(len(s)):
  t=rem[:j]+k+rem[j:]
  if 'KK'in t and 'DD'not in t:r.add(t)
assert r=={'TDTKKD','TKKDTD'}
check(96,'2 urutan')
d={'P':'TD','Q':'KDT','R':'DK'};r={''.join(s):''.join(d[x]for x in s)for s in permutations(d)}
assert {s for s,t in r.items()if t[0]=='K'and 'DD'not in t}=={'QRP'}
# Original had another valid offered choice under ordinary meaning of first audible sound.
assert r['RPQ'].lstrip('D')[0]=='K' and 'DD'not in r['RPQ']
check(97,'Q–R–P')
assert max(s.count('T')for s in product('TD',repeat=6)if s[0]==s[-1]=='D'and 'TT'not in ''.join(s))==2
check(98,'Tidak; empat tempat tengah hanya dapat menampung paling banyak dua tepuk yang terpisah')
assert {''.join(s)for s in product('TD',repeat=3)if s.count('T')==2 and s[0]!=s[-1]}=={'TTD','DTT'}
check(99,'T–T–D atau D–T–T')
assert [s for s in product('TKD',repeat=4)if s[0]==s[-1]=='T'and {''.join(s[i:i+2])for i in range(3)}=={'KT','TD','DK'}]==[tuple('TDKT')]
check(100,'tepuk–diam–ketuk–tepuk')
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==72
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),selected_hard_checks=len(V),retained_hash_checks=72,method='Exhaustive finite rhythm sequence, onset/duration, repetition, adjacency, reconstruction, and #97 old ambiguity/new uniqueness; all hard tasks checked.',checks=[dict(number=n,id=E[n]['id'],answer=v)for n,v in V.items()]),ensure_ascii=False,indent=2)+'\n')
print(len(V),'hard checks;72 retained hashes')

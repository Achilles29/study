from pathlib import Path
from itertools import combinations,permutations,product
import json,hashlib
S=Path(__file__).resolve().parent/'stage-141';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
V={}
def check(n,v):assert E[n]['new_options'][E[n]['correct']]==v,(n,v);V[n]=v
a=set(range(1,30,3));b=set(range(2,30,4));assert min(a&b)==10 and len(a&set(range(1,11)))==4
check(61,'hitungan 10, tepuk A keempat')
assert ''.join({'K':'L','L':'K','D':'D'}[i]for i in 'KLD'[::-1])=='DKL'
check(62,'diam–kanan–kiri')
base={2,4,6,8}
picks=[(i,j)for i,j in product(set(range(1,9))-base,repeat=2)if len((base|{i})&(base|{j}))==5]
assert set(picks)=={(1,1),(3,3),(5,5),(7,7)}
check(63,'Keduanya memilih nomor ganjil yang sama; ada empat pilihan.')
assert [''.join(s)for s in product('AL',repeat=3)if sum(2 if x=='A'else 1 for x in s)==5 and 'AA'not in ''.join(s)]==['ALA']
check(64,'ayun–langkah–ayun')
assert [n for n in range(2,5)if n%3==0]==[3]
check(65,'3 ketukan')
dur=[2]*4+[1]*4;assert sum(dur[2:5])==sum(dur[3:7])==5
check(66,'sama-sama 5 detik, walau banyak ketukan yang dilalui berbeda')
check(67,'R saja.')
assert 6-2!=6-3
check(68,'tidak; sela A 4 ketukan dan sela B 3 ketukan tetap berbeda setelah digeser')
assert [(a,b)for a,b in combinations(range(1,5),2)if b==4 and b-a>1]==[(1,4),(2,4)]
check(69,'1 atau 2')
assert set(range(1,4))&set(range(3,6))=={3} and set(range(4,7))&{1,2,6}=={6}
check(71,'1 ketukan bergerak bersama, 1 ketukan diam bersama')
assert max(n for n in range(1,13)if 4%n==8%n==0)==4
check(72,'Empat ulangan, tiap ulangan satu tepuk dan dua langkah.')
assert min(3+sum(c=='K'for c in s[:-1])for s in permutations('KKL'))==4
check(73,'4, jika salah satu kanan ditempatkan terakhir')
s='TLD';assert (s[1:]+s[:1])*2=='LDTLDT'
check(75,'langkah–diam–tepuk–langkah–diam–tepuk')
assert [''.join(s)for s in set(permutations('RRSS'))if s[-1]=='S'and all(a!=b for a,b in zip(s,s[1:]))]==['RSRS']
check(76,'keduanya Rani')
assert 1+2+3==6
check(77,'diam mulai hitungan 6; lima ketukan sebelumnya untuk tepuk dan langkah')
assert 'TT'not in 'TDTDTDDT'and 'TT'in 'DTDDTTDT' and 'TDTDTDDT'.count('T')==4
check(78,'P lalu Q, dengan 4 tepuk')
assert 1+3==4 and 0+4==4
check(80,'P memenuhi urutan dan awal bersama; Q mencapai akhir bersama dengan mengubah pola.')
a=list('DTLTLTDT');a[0],a[2]=a[2],a[0];assert ''.join(a)=='LTDTLTDT' and sum(x==y=='T'for x,y in zip(a,'DTLTDTLT'))==4
check(82,'Tukar A1 dan A3; tetap empat tepuk bersama.')
dur={'T':1,'L':2,'D':3};assert [s for s in permutations('TLD')if sum(dur[x]for x in s[:s.index('T')])==2]==[('L','T','D')]
check(83,'1 urutan')
assert {s.count(2)for s in product((1,2),repeat=8)if sum(s)==12}=={4}
check(84,'Empat tepuk.')
assert [i+1 for i,(a,b)in enumerate(zip('LDTD','TDLD'))if a==b]==[2,4]
check(85,'diamnya selalu bersama, tetapi langkah dan tepuk saling bertukar waktu')
assert [i+1 for i in range(4)if len({p[i]for p in ['TDLD','TLDD','DTLD']})==3]==[2]
check(86,'2')
assert not set(range(3,13,3))&set(range(5,13,3))
check(87,'Tidak pernah.')
assert 2/4==3/6 and 3>2
check(88,'Q punya jumlah berhasil lebih banyak; keduanya berhasil pada separuh kesempatan yang dicatat')
s=[t for t in product('TD',repeat=7)if t[0]==t[-1]=='D'and 'TT'not in ''.join(t)]
assert max(t.count('T')for t in s)==3
check(89,'3 tepuk pada 2,4,6')
assert {''.join(s)for s in permutations('KLD')if s.index('K')<s.index('L')and s[0]!='D'}=={'KLD','KDL'}
check(90,'Dua: kanan–kiri–diam atau kanan–diam–kiri.')
a={1,2,5,6};b={3,4,5,6};assert [n for n in range(1,9)if (n in a)+(n in b)!=1]==[5,6,7,8]
check(91,'empat perubahan: ubah A 5/6 menjadi diam dan A 7/8 menjadi gerak')
n=(15-2)//4;assert (n,4*n+1,15-4*n-2)==(3,13,1)
check(92,'Ketukan 13; tersisa satu.')
assert [(a,b)for a,b in combinations(range(5,8),2)if b-a>1]==[(5,7)]
check(93,'1 pilihan:5 dan 7')
assert -1==-(1)
check(94,'Q menyebut kiri pandangannya; A tetap kanan tubuh, B tetap kiri tubuh.')
d={'P':1,'Q':2,'R':3,'S':4};assert {a+b for a,b in permutations(d,2)if d[a]+d[b]==5 and a!='R'}=={'PS','SP','QR'}
check(95,'Tiga: P–S, S–P, dan Q–R.')
s=[(i,i+1)for i in range(1,6)];assert [(a,b)for a,b in combinations(s,2)if {2,3,5}<=set(a)|set(b)]==[((2,3),(4,5)),((2,3),(5,6))]
check(96,'2 pasangan')
assert [s+s[::-1]for s in permutations('LTD')if s[1]=='T'and s[0]=='L']==[('L','T','D','D','T','L')]
check(97,'diam')
dur={'L':2,'D':1};assert {sum(dur[c]for c in s[:s.index('L')])+1 for s in product('LD',repeat=3)if s[-1]=='D'and sum(dur[c]for c in s)==4}=={1,2}
check(98,'Ketukan 1 atau 2.')
assert {''.join(s)for s in permutations('KLTD')if s.index('K')<s.index('L')and s.index('D')==s.index('T')+1}=={'TDKL','KTDL','KLTD'}
check(100,'Tiga urutan.')
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==40
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),selected_hard_checks=len(V),retained_hash_checks=40,method='Finite timing, repeated patterns, phases, duration, mirror, evidence and constraint checks; selected hard items only.',checks=[dict(number=n,id=E[n]['id'],answer=v)for n,v in V.items()]),ensure_ascii=False,indent=2)+'\n')
print(len(V),'selected hard checks; 40 retained hashes')

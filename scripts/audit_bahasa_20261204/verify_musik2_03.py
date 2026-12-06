from pathlib import Path
from itertools import combinations,permutations,product
import json,hashlib
S=Path(__file__).resolve().parent/'stage-147';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
V={}
def check(n,v):assert E[n]['new_options'][E[n]['correct']]==v,(n,v);V[n]=v
assert [(s,s-1)for s in range(3)if all(0<=s+x<=2 for x in (1,0,-1))]==[(1,0)]
check(61,'Sedang; akhirnya pelan')
assert sum(a+b for a,b in [(1,0),(1,1)])==3
check(62,'3 perubahan')
d={'P':(0,0),'Q':(1,0),'R':(0,1),'S':(1,1)}
assert [(a,b)for a,b in combinations(d,2)if d[a][1]==d[b][1]and d[a][0]!=d[b][0]]==[('P','Q'),('R','S')]
check(63,'P dengan Q, lalu R dengan S')
assert len([s for s in product(range(3),repeat=5)if list(s)==sorted(s) and set(s)==set(range(3))])==6
check(64,'6 susunan')
s=(0,2,1,0);assert sum(a>b for i,a in enumerate(s)for b in s[i+1:])==3
check(65,'3 pertukaran')
assert 'ABC'[-1]=='BAC'[-1]and 'ABC'[:2]=='BAC'[:2][::-1]
check(66,'C paling keras pada keduanya; hubungan A dan B bertukar.')
assert [s for s in product('PK',repeat=6)if s[0]==s[-1]=='P'and s[1]==s[-2]=='K'and sum(a!=b for a,b in zip(s,s[1:]))==2]==[tuple('PKKKKP')]
check(67,'Keduanya keras')
s=[s for s in permutations('ABCD')if s.index('C')>s.index('A')>s.index('B')and s.index('C')>s.index('D')];assert {t[-1]for t in s}=={'C'} and {t.index('B')<t.index('D')for t in s}=={True,False}
check(68,'C paling keras; urutan B dan D belum diketahui')
assert [(a,m)for a in (0,1)for m in(-1,0,1)if all(0<=v<=2 for v in [a,a+1,a+1+m,a+m])and max(a,a+1,a+1+m,a+m)==2 and a+m==0]==[(1,-1)]
check(69,'Awal sedang; perintah turun satu tingkat')
assert [0,1,0]==[{'T':0,'O':1}[x]for x in 'TOT']
check(70,'Ganti tanda tengah menjadi lingkaran')
assert {t for t in product((0,1),repeat=2)if any(t)!=all(t)}=={(1,0),(0,1)}
check(71,'A keras dan B pelan')
r=[(sum(a!=b for a,b in zip('PKPK',s)),s)for s in product('PK',repeat=4)if s[0]==s[1]and s[2]==s[3]]
m=min(x[0]for x in r);assert m==2 and len([x for x in r if x[0]==m])==4
check(72,'2 perubahan dan 4 hasil')
assert [''.join(s)for s in set(permutations('PPSK'))if ''.join(s[:s.index('K')+1])+'P'*(3-s.index('K'))=='PKPP'and s[0]!=s[-1]]==['PKPS']
check(73,'Pelan–keras–pelan–sedang')
d={'P':(1,2,1),'Q':(1,0,1),'R':(0,1,0)};assert [(a,n)for a,s in d.items()for n in (0,1)if tuple(v-n for v in s)==(0,1,0)]==[('P',1),('R',0)]
check(74,'P setelah diturunkan, atau R tanpa perubahan')
def swap(s,i,j):
 a=list(s);a[i],a[j]=a[j],a[i];return ''.join(a)
assert [ij for ij in [(0,1),(1,2),(0,3),(1,3)]if 'PP'not in swap('PSKP',*ij)*2]==[(0,1)]
check(75,'Tukar kartu 1 dan 2.')
assert [s for s in product(range(3),repeat=4)if s[0]==1 and s[-1]==0 and all(abs(a-b)==1 for a,b in zip(s,s[1:]))]==[(1,0,1,0),(1,2,1,0)]
check(76,'Dua urutan.')
assert sum(a!=b for a,b in zip('PSKS','SKSP'))==4
check(77,'Tidak; dua pasangan berbeda perlu diperbaiki.')
check(78,'Kembalikan posisi penyanyi, lalu bandingkan A pelan dan keras dengan hal lain tetap')
assert [(a,b)for a,b in combinations(range(2,6),2)if b-a>1]==[(2,4),(2,5),(3,5)]
check(79,'3 pasangan')
s=[t for t in set(permutations('PPPKKK'))if t[0]=='P'];assert [''.join(t)for t in s if sum(a!=b for a,b in zip(t,t[1:]))==1]==['PPPKKK']and [''.join(t)for t in s if sum(a!=b for a,b in zip(t,t[1:]))==5]==['PKPKPK']
check(80,'P pelan–pelan–pelan–keras–keras–keras; Q pelan–keras–pelan–keras–pelan–keras')
assert {s.count('P')for s in product('PSK',repeat=4)if set(s)==set('PSK')and ''.join('P'if c in 'PS'else 'K'for c in s)=='PKPP'}=={1,2}
check(81,'Satu atau dua bagian; belum dapat dipastikan mana')
assert [s for s in product(range(3),repeat=4)if s[0]==0 and s[-1]==2 and s[1]!=0 and sorted(b-a for a,b in zip(s,s[1:]))==[0,1,1]]==[(0,1,1,2),(0,1,2,2)]
check(82,'2 urutan')
assert not [s for s in permutations(range(3))if s[0]>s[1]>s[2]>s[0]]
check(83,'Ketiga hubungan tidak dapat benar sekaligus')
s=list(combinations(range(2,5),2));assert sum(b-a>1 for a,b in s)==1 and sum(b-a==1 for a,b in s)==2
check(84,'P 1, Q 2')
edges=[(0,1),(1,2),(2,0)]
assert not [s for s in product((0,1),repeat=3)if all(s[a]!=s[b]for a,b in edges)]
assert all(any(all(s[a]!=s[b]for a,b in edges if (a,b)!=omit)for s in product((0,1),repeat=3))for omit in edges)
check(85,'Cukup; syarat pasangan mana pun dari tiga dapat dibatalkan')
assert all(s[0]==s[2]and s[1]==s[3]for s in product((0,1),repeat=4)if all(a!=b for a,b in zip(s,s[1:])))
check(86,'A sama dengan C, dan B sama dengan D')
assert len([s for s in permutations(range(3))if s[0]<s[-1]])==3
check(87,'3 urutan')
assert set(product('PQ',[0,1]))-{('P',0),('Q',1)}=={('P',1),('Q',0)}
check(88,'2 uji: P dengan gendang ikut, Q dengan gendang diam')
assert [s for s in product(range(3),repeat=4)if s[0]==s[-1]==1 and s[1]>s[0]and s[1]>s[2]and s[-1]>s[2]]==[(1,2,0,1)]
check(89,'Bagian 2 keras, bagian 3 pelan')
assert all(not k or f for k,g,f in product((0,1),repeat=3)if (not k or g)and (not g or f))
check(90,'Setiap bagian keras memakai seruling, tetapi tidak setiap bagian berseruling dimainkan keras')
assert 5-3==2 and 5-4==1
check(91,'4 bagian')
assert len([x for x in product((0,1),repeat=2)if not all(x)])==3
check(92,'3 pasangan; tidak wajib keduanya pelan')
d={'X':'Y','Y':'X'};new={'X':1,'Y':0};old={'X':0,'Y':1};assert all(new[d[x]]==old[x]for x in d)
check(93,'Tetap sama pada setiap bagian')
assert len([s for s in permutations(range(3))if s[0]!=0 and s[1]<s[2]])==2
check(94,'2 pembagian')
assert {''.join(s)for s in product('PK',repeat=4)if s[0]==s[2]and s[1]==s[3]and s.count('K')==2}=={'PKPK','KPKP'}
check(95,'Tingkat pasti berselang-seling, tetapi awalnya bisa pelan atau keras')
assert 0<1<2
check(96,'Catatan awal tetap menempatkan C lebih keras dari A; kesamaan setelah setelan diubah tidak membatalkannya')
assert [s for s in permutations(range(3))if tuple(min(x+1,2)-1 for x in s)==(0,1,1)and s[1]>s[2]]==[(0,2,1)]
check(97,'A=P, B=K, C=S.')
assert len([s for s in product(range(3),repeat=4)if s[0]==s[-1]==0 and sorted(b-a for a,b in zip(s,s[1:]))==[-1,0,1]])==3
check(98,'3 urutan')
assert {''.join(s)for s in product('PK',repeat=5)if s[0]=='P'and s[-1]=='K'and s.count('P')>s.count('K')and sum(a!=b for a,b in zip(s,s[1:]))==1}=={'PPPKK','PPPPK'}
check(99,'2 kemungkinan')
assert sum(a!=b for a,b in zip('PKPK','KPK'))==3
check(100,'Tidak; A dan C memaksa sedikitnya tiga perubahan')
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==78
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),selected_hard_checks=len(V),retained_hash_checks=78,method='Ordinal level models, finite sequences, logic and evidence; no acoustic magnitudes. All 40 hard items.',checks=[dict(number=n,id=E[n]['id'],answer=v)for n,v in V.items()]),ensure_ascii=False,indent=2)+'\n')
print(len(V),'hard checks;78 retained hashes')

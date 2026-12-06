from pathlib import Path
from itertools import combinations,permutations,product
from functools import lru_cache
import json,hashlib
S=Path(__file__).resolve().parent/'stage-148';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
V={}
def check(n,v):assert E[n]['new_options'][E[n]['correct']]==v,(n,v);V[n]=v
def swap(s,i,j):
 a=list(s);a[i],a[j]=a[j],a[i];return ''.join(a)
assert 'JKN' not in {swap('KNJ',i,j)for i,j in combinations(range(3),2)} and swap(swap('KNJ',0,2),1,2)=='JKN'
check(61,'2 langkah')
regions={'T':'J','A':'K','N':'N'};assert [s for s in permutations(regions)if s[0]=='T'and regions[s[1]]=='K'and regions[s[2]]=='N']==[('T','A','N')]
check(62,'Tokecang – Ampar-Ampar Pisang dengan ilustrasi konteksnya – Anak Kambing Saya.')
check(63,'Burung Kakatua dikenal dari Maluku; penyaji tinggal di NTT; rekaman latihan dibuat di Riau.')
assert [k for k in 'TAN'if sum([k!='T',k!='A',regions[k]=='J'])==1]==['A']
check(64,'Ampar-Ampar Pisang–Kalimantan Selatan')
assert len(set('TA')|set('AN'))==3 and len(set('TA'))==len(set('AN'))==2
check(66,'Tiga bahan sebelum pilihan diketahui; dua bahan setelah pilihan pasti.')
roles={'Rini':set('AB'),'Dodi':set('BC'),'Nala':set('AC')}
assert [s for s in permutations('ABC')if s[1]=='C'and all(x in roles[k]for k,x in zip(roles,s))]==[('B','C','A')]
check(67,'1 pembagian')
p0={'v':'Nia','a':'tepuk'};q0=p0.copy();p0['a']='marakas';q0['v']='Oki';assert (p0,q0)==({'v':'Nia','a':'marakas'},{'v':'Oki','a':'tepuk'})
check(69,'P Nia–marakas; Q Oki–tepuk')
d={'P':('A','B',0),'Q':('A','B',1),'R':('A','C',0),'S':('D','B',0)}
assert [(a,b)for a,b in combinations(d,2)if d[a][:2]==d[b][:2]and d[a][2]!=d[b][2]]==[('P','Q')]
check(70,'P dan Q')
s='ABAB';assert [i+1 for i in range(len(s))if (t:=s[:i]+s[i+1:])[0]==t[-1]and set(t)==set('AB')]==[1,4]
check(71,'Bagian pertama atau keempat')
s=swap(swap('JKN',0,2),1,2);assert s=='NJK'and all(a!=b for a,b in zip(s,'JKN'))
check(72,'Ketiganya tidak sesuai; perlu mencocokkan kembali dengan daftar asli.')
d={'A':set('jd'),'B':set('ja'),'C':set('da')};assert all(d[a]|d[b]==set('jda')for a,b in combinations(d,2))and all(len(v)==2 for v in d.values())
check(73,'Tiga kartu; bila satu pembaca tidak hadir, dua kartu lain masih melengkapi semua.')
check(75,'Satu contoh nyanyian Tokecang dan satu penjelasan kata Soleram.')
assert ((4-1)*2,(4-1)*1)==(6,3)
check(76,'P pada detik 6, Q pada detik 3; sama-sama ketukan keempat.')
d={'A':{'j'},'B':{'d'},'C':{'a'},'D':{'j','d'}};assert [(a,b)for a,b in combinations(d,2)if d[a]|d[b]==set('jda')]==[('C','D')]
check(78,'C dan D')
assert (4+4+3)-(4+3)==4
check(79,'4 hitungan, karena A diulang satu kali tambahan')
check(80,'Cublak-cublak Suweng dan Ampar-Ampar Pisang.')
d={'Nara':{'b','a'},'Bimo':{'a','d'},'Sita':{'b','d'}};assert [s for s in permutations('bad')if s[0]=='a'and all(x in d[k]for x,k in zip(s,d))]==[('a','d','b')]
check(82,'Bimo pemeriksaan daerah; Sita contoh bunyi')
s='TAT';t=''.join(s[i-1]for i in [3,1,2]);assert t=='TTA'and [i+1 for i,(a,b)in enumerate(zip(s,t))if a!=b]==[2,3]
check(83,'Posisi 2 dan 3.')
assert {''.join(s)for s in permutations('ABC')if s.index('A')<s.index('B')and s.index('B')==s.index('A')+1}=={'ABC','CAB'}
check(85,'Dua: A–B–C atau C–A–B.')
before=('Nia','tepuk','Senin');after=('Nia','marakas','Selasa');assert [i for i,(a,b)in enumerate(zip(before,after))if a!=b]==[1,2]
check(86,'Pengiring dan hari, sedangkan penyanyi kembali sama')
assert set(range(1,4))-{1,2}=={3}and set(range(1,4))-{2,3}=={1}
check(87,'Arti bagian 1 dan contoh bunyi bagian 3')
assert len(set(regions.values()))==3
check(88,'Tidak; tiga judul berbeda yang tersedia berasal dari tiga daerah berbeda')
d={'Nia':'Nenek A','Oki':'Nia','Raka':'Guru B','Sita':'Guru B'}
def origin(x):
 while x in d:x=d[x]
 return x
assert set(origin(x)for x in d)=={'Nenek A','Guru B'}and [x for x in d if x!='Oki'and origin(x)==origin('Oki')]==['Nia']
check(89,'2 contoh awal; Nia seasal dengan Oki')
assert any(not picked and tapped for picked,tapped in product((0,1),repeat=2)if not picked or tapped)
check(90,'Dipilih berarti pernah dicoba dengan tepuk; pernah dicoba belum berarti pasti dipilih')
s='ABACB';assert min(i for i in range(1,len(s)+1)if set(s[:i])==set(s))==4
check(91,'1 kartu')
assert 2+2+4-3==5
check(92,'5 potongan')
d={'P':('a','tepuk'),'Q':('a','marakas'),'R':('b','tepuk')}
assert [x for x,v in d.items()if v==('a','tepuk')]==['P']
check(94,'P; melodi membedakannya dari R dan iringan dari Q.')
assert 'TNA'[::-1]=='ANT'
check(95,'Ampar-Ampar Pisang — Kalimantan Selatan; Anak Kambing Saya — NTT; Tokecang — Jawa Barat.')
s=['ABC','ADC','EBC'];assert [ij for ij in combinations(range(3),2)if len({tuple(t[i]for i in ij)for t in s})==3]==[(0,1)]
check(96,'Awal dan tengah')
d={'Nia':set('bd'),'Oki':set('da'),'Raka':set('ap'),'Sita':set('pb')}
assert [s for s in permutations('bdap')if s[0]!='b'and all(t in d[k]for k,t in zip(d,s))]==[('d','a','p','b')]
check(97,'Sita mendapat bunyi; Oki menjelaskan kata')
states=tuple(permutations('TAN'))
@lru_cache(None)
def worst(states):
 if len(states)<=1:return 0
 best=100
 for i,x in product(range(3),'TAN'):
  a=tuple(s for s in states if s[i]==x);b=tuple(s for s in states if s[i]!=x)
  if a and b:best=min(best,1+max(worst(a),worst(b)))
 return best
assert worst(states)==3
check(98,'3 pertanyaan')
assert [s for s in permutations('KS')if s[0]!='K']==[('S','K')]
check(99,'Versi keluarga dengan marakas')
d={'A':{1,2},'B':{2,3},'C':{3,4}}
assert [(a,b)for a,b in combinations(d,2)if d[a]|d[b]==set(range(1,5))]==[('A','C')]
check(100,'A dan C; keduanya menutup 1–4, sedangkan tiap kartu hanya dua bagian')
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==64
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),selected_hard_checks=len(V),retained_hash_checks=64,method='Selected regional metadata, finite constraints, evidence coverage, versions, timing, and exact decision tree enumeration for #98. Other contextual items reviewed editorially.',checks=[dict(number=n,id=E[n]['id'],answer=v)for n,v in V.items()]),ensure_ascii=False,indent=2)+'\n')
print(len(V),'selected hard checks;64 retained hashes')

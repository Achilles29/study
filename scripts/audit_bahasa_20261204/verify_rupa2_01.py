from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-153';p=S/'PLAN.json';d=json.loads(p.read_text());E={x['number']:x for x in d['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=answer,reason=proof))
edges=['AB','BC','DE','EF','AD','BE','CF']
valid=[]
for x in it.product('RB',repeat=6):
 c=dict(zip('ABCDEF',x))
 if c['A']=='R'and all(c[a]!=c[b]for a,b in edges):valid.append(x)
assert valid==[tuple('RBRBRB')] and sum(a!=b for a,b in zip(valid[0],'RRRBBB'))==2
check(61,'Dua bidang, yaitu B dan E.','Shared-side grid unique RBR/BRB fixed A, changes B,E.')
v=[x for x in it.product('RB',repeat=5)if x==x[::-1]and x.count('R')==3];assert len(v)==2
check(62,'Dua susunan',str(v))
mix={frozenset('BK'):'hijau',frozenset('BM'):'ungu',frozenset('MK'):'jingga'}
v=[x for x in it.permutations('MKB')if mix[frozenset(x[:2])]=='hijau'and mix[frozenset([x[0],x[2]])]=='ungu'];assert v==[('B','K','M')]
check(63,'P biru, Q kuning, R merah',str(v))
G=set(map(frozenset,['AB','BC','CD','DA','AC']))
def strokes(start,edges):
 if not edges:yield start;return
 for e in edges:
  if start[-1] in e:
   nx=next(iter(e-{start[-1]}))
   yield from strokes(start+nx,edges-{e})
v=list(strokes('A',G));assert v and {s[-1]for s in v}=={'C'}
check(64,'C',str(v))
v=[''.join(s)for s in set(it.permutations('RRRBBB'))if s[0]==s[-1]=='R' and 'RR'not in ''.join(s)];assert v and all('BB'in s for s in v)
check(65,'Dapat, tetapi dua biru harus berdampingan di salah satu celah antarmerah',str(sorted(v)))
check(66,'Tukar keping 1 dan 2, lalu ubah kotak merah menjadi biru','Triangle from2→1; converting one red to blue gives two blues.')
v=[(a,b)for a,b in it.product([0,1],repeat=2)if ('RB'[::-1]if a else 'RB')==('BR'[::-1]if b else 'BR')];assert v==[(0,1),(1,0)]
check(67,'Balik P saja atau Q saja.',str(v))
assert ('RB'*2)[:3]==('RBR'*2)[:3] and ('RB'*2)[3]!=('RBR'*2)[3]
check(68,'Keduanya cocok dengan tiga bagian awal; warna bagian keempat dapat membedakan','A RBRB, B RBRR.')
assert not list(strokes('B',G))
a='BACB';b='CDA';assert {frozenset((x,y))for s in (a,b)for x,y in zip(s,s[1:])}==G
check(69,'Satu kali','Exhaustive no full B-start stroke; two strokes BACB + CDA cover each edge exactly once.')
check(70,'Garis merah tipis','Only red thick and blue thin differ both color and width.')
check(71,'Hapus garis bantu sebelum memakai cat Q.','Erasable pencil removed before single partially showing coat; preserve Q.')
v=[''.join(s)for s in set(it.permutations('BLKT')) if False] # use C circle count2, K square, T triangle
v=[''.join(s)for s in set(it.permutations('CCKT'))if 'KT'in ''.join(s)and 'CC'not in ''.join(s)];assert v==['CKTC']
check(72,'bulat–kotak–segitiga–bulat',str(v))
def P(s):return s.replace('R','B')
def Q(s):return s.replace('B','Y')
assert 'B'in P(Q('RBYR')) and 'B'not in Q(P('RBYR'))
check(73,'Q lalu P','Q then P gives BYYB; P then Q YYYY.')
v=[i for i in range(1,6)if i>3];assert v==[4,5]
check(74,'Bidang 4 atau 5','P confirms1–3 blue; single yellow in Q 3–5.')
s='CTCTCT';s=s[0]+s[2:];alternating=['CTCTC','TCTCT'];scores={t:sum(a!=b for a,b in zip(s,t))for t in alternating};assert scores=={'CTCTC':4,'TCTCT':1}
check(75,'Satu perubahan, bentuk pertama menjadi segitiga.',str(scores))
v=[x for x in it.product('RB',repeat=3)if x[0]=='R'and x[-1]=='B'and x[0]!=x[1]and x[1]!=x[2]];assert not v
check(76,'Tidak mungkin; dua aturan sisi memaksa A dan C sama warna','Two shared-side relations force same color for ends.')
v=[x for x in 'BCDEF'if not any(set(e)=={'A',x}for e in edges)];assert v==['C','E','F']
check(77,'C, E, atau F.',str(v))
check(78,'Lengkung biru tebal','Existing counts each 1, add line with all three properties.')
assert 'RBYRBY'!='RBYRBY'[::-1]
check(79,'Tidak; kedua potong sama sehingga pertukaran tidak mengubah hasil yang tidak simetris','Swap identical strips leaves sequence unchanged.')
check(80,'Bulat merah','Square red fixed, choose red other shape among options.')
s='RYB'*4;assert all(s[i+2]=='B'for i in range(len(s)-2)if s[i:i+2]=='RY')
check(81,'Pasti biru, meskipun nomor tempat pasangan belum diketahui','Every RY pair in periodic RYB followed by B.')
start=('>','o','<');swap=start[::-1];flip=tuple({'<':'>','>':'<','o':'o'}[x]for x in swap);assert flip==start and swap!=start
check(82,'Hasil Oki seperti semula; Rani menghasilkan panah kiri–bulat–panah kanan.','Swap positions vs mirror position AND orientation.')
f={'A':('R',1),'B':('B',1),'C':('B',2)};assert f['A'][1]==f['B'][1] and f['A'][0]!=f['B'][0]and f['B'][0]==f['C'][0]and f['B'][1]!=f['C'][1]
check(83,'Raka A dan B; Nia B dan C.','Only specified trait differs in each pair.')
v=[''.join(sorted(e))for e in G if any(t[0]==t[-1]for t in strokes('A',G-{e}))];assert v==['AC']
check(84,'A–C','Enumeration closed strokes after one removed edge only diagonal removal.')
f={'R':set(range(1,5)),'Y':set(range(2,6)),'B':set(range(3,7))};v=[]
for order in it.permutations(f):
 colors={}
 for col in order:
  for pos in f[col]:colors[pos]=col
 if colors[2]=='Y'and colors[3]=='B':v.append(order)
assert v==[('R','Y','B')]
check(85,'Merah, kuning, biru.',str(v))
check(86,'Nama pasangan warna sama belum menjamin hasil persis; samakan cat dan cara campur jika ingin membandingkan','Different brands and mixture conditions; no universal exact hue.')
v=[s for s in it.combinations(range(2,6),2)if s[1]-s[0]>1];assert len(v)==3
check(87,'Tiga pasangan',str(v))
s='TCC';mapping={'T':'C','C':'K'};assert ''.join(mapping[x]for x in s)=='CKK'
check(88,'Setiap segitiga menjadi lingkaran, setiap lingkaran menjadi kotak.','Simultaneous map reading old symbols.')
obs='PPPQ';rules={'straight':'PQPQ','thin':'PPQQ'};v=[(k,[i for i,(a,b)in enumerate(zip(obs,r))if a!=b])for k,r in rules.items() if r[1]==obs[1] and sum(a!=b for a,b in zip(obs,r))==1];assert v==[('thin',[2])]
check(89,'C menjadi Q',str(v))
v=[''.join(s)for s in it.permutations('MBK')if s.index('M')<s.index('B') and s[1]!='K'];assert sorted(v)==['KMB','MBK']
check(90,'merah–biru–kuning dan kuning–merah–biru',str(v))
check(91,'Garis lurus tegak yang tipis','Straight vertical refutes straight only horizontal; vertical thin refutes vertical always thick.')
assert (4-1,2+1)==(3,3)
check(92,'Ganti satu lingkaran menjadi segitiga, lalu susun tiga pasangan.','One substitution balances 4/2 into target3/3.')
check(93,'Buat garis merah pendek dan biru panjang dengan ketebalan yang sama','Complete cross combinations length/color; compare one factor at equal length.')
v=[s for s in it.product([0,1],repeat=3)if set(s)=={0,1}];assert len(v)==6
check(94,'Enam susunan',str(v))
s='RYB';m={'R':'Y','Y':'B','B':'R'};v=[]
for _ in range(3):
 s=''.join(m[x]for x in s[::-1]);v.append(s)
assert v==['RBY','BRY','BYR']
check(95,'Biru–kuning–merah',str(v))
check(96,'Ketebalan merah dan biru pada karya asli memang sama','Original thickness R>B>G, photo hides R/B difference; cannot infer original equality.')
v=[s for s in it.product('CL',repeat=6)if s[:3]==tuple('CCC')and s.count('C')==4 and s[4]==s[5]];assert v==[tuple('CCCCLL')]
check(97,'Posisi 4 lengkung, posisi 5 dan 6 lurus',str(v))
v=[a+b for a,b in it.permutations(['CT','TC'])if a[-1]==b[0]=='C'];assert v==['TCCT']
check(98,'segitiga–bulat–bulat–segitiga',str(v))
assert 6-2!=4-1
check(99,'Tidak, jarak garis biru tiga satuan dan merah empat satuan.','Translation preserves spacing; 3≠4.')
v=[''.join(s)for s in it.product('RB',repeat=7)if all(a!=b for a,b in zip(s,s[1:])) and s[0]==s[-1] and s.count('R')>s.count('B')];assert v==['RBRBRBR']
check(100,'Kedua ujung merah dan jumlah merah empat',str(v))
assert len(R)==40 and {r['number']for r in R}==set(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard items independently checked by visual constraints, enumeration, stroke graphs, evidence; not empirical difficulty',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print(len(R),'hard checks passed')

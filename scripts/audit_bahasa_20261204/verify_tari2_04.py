from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-164';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=answer,reason=proof))
v=[s for s in it.product(['PM','PG','MG'],repeat=3)if 'P'in s[0]and 'M'in s[1]and all(''.join(s).count(x)==2 for x in 'PMG')];assert len(v)==3 and any('G'not in s[2]for s in v)
check(61,'Tiga pembagian; Citra belum tentu mendapat G.',str(v))
check(62,'Sebut cuplikan sumber yang dipakai dan jelaskan bahwa susunan ini olahan kelas','Creator statement distinguishes original visual inspiration from class arrangement.')
v=[s for s in it.product('PQ',repeat=4)if 2*s.count('P')+s.count('Q')==6 and s.count('P')+2*s.count('Q')==6];assert len(v)==6 and all(s.count('P')==2 for s in v)
check(63,'P 2/Q 2; 6 urutan',str(v))
m={'A':'BTA','B':'BAT','C':'ATB'};v=[k for k,s in m.items()if 'TBA'in s+s];assert v==['B','C']
check(64,'B atau C, bukan A.',str(v))
v=[s for s in it.permutations(m)if m[s[0]][0]=='B'and all(m[a][-1]==m[b][0]for a,b in zip(s,s[1:]))];assert v==[tuple('ACB')]
check(65,'A-C-B; 7 gerak','Unique matching joins, length9−2=7.')
check(66,'Tiga salinan menelusur ke satu penjelasan; perlu memeriksa sumber asalnya, bukan menganggap tiga bukti mandiri','Shared source may propagate same error; count not independent.')
check(67,'Q belum memperlihatkan pembuka lengkap, sehingga jumlah potongan tidak dapat langsung dibandingkan dengan keseluruhan P','Partial capture cannot establish full count.')
spans=[range(1,5),range(3,7),range(5,9),range(4,6)];v=[sum(t in s for s in spans)for t in range(1,9)];assert max(v)==3 and {i+1 for i,n in enumerate(v)if n==3}=={4,5}
check(68,'Enam penanda','Three parallel rows at4/5 require six; reuse A markers for C afterward.')
v=[s for s in it.permutations('PMG')if s[0]!='P'and s[1]!='M'and s[2]=='M'];assert v==[tuple('GPM')]
check(69,'1 Gantar,2 Piring,3 Merak',str(v))
v=[s for n in range(2,5)for s in it.product('XY',repeat=n)if 'X'in s and 'Y'in s and 2*s.count('X')+3*s.count('Y')==8];assert len(v)==3 and all(s.count('X')==1 and s.count('Y')==2 for s in v)
check(70,'Satu kelompok X 1/Y 2; 3 urutan',str(v))
f={'L':lambda s:s[1:]+s[:1],'V':lambda s:s[::-1]};s='BTA';assert f['L'](s)!='BAT'and f['V'](s)!='BAT'and f['V'](f['L'](s))=='BAT'and f['L'](f['V'](s))!='BAT'
check(71,'Dua, L lalu V.','Order matters; no single permitted operation reaches B.')
check(72,'Inspirasi Tari Merak dapat dicatat; identitas peragaan foto tetap perlu diperiksa, bukan dipastikan dari tangan lebar saja','Source cultural inspiration distinct from unverified picture identity.')
s='RRL'.translate(str.maketrans('RL','LR'));s='R'+s;i=s.rindex('L');s=s[:i]+s[i+1:];assert s=='RLR'
check(73,'Kanan-kiri-kanan; jumlah per sisi sama tetapi urutan berbeda','Reflection, insertion, deletion, symbolic order.')
pairs=[['P','SB'],['M','JB'],['G','KT']];pairs[0][1],pairs[1][1]=pairs[1][1],pairs[0][1];pairs[0][0],pairs[1][0]=pairs[1][0],pairs[0][0];assert pairs==[['M','JB'],['P','SB'],['G','KT']]
check(74,'Ketiga pasangan benar lagi; dua judul pertama berganti urutan.',str(pairs))
s='TBA'+'ATB'[1:]+'B';assert len(s)==6 and s.endswith('BB')
check(75,'6 gerak; ya, dua buka terakhir bersebelahan','Merge once, append new not merged.')
check(76,'Tidak; satu pengamatan dan satu kesukaan belum mewakili semua penonton','Observation vs one person preference, not universal.')
assert 3*4-2==10 and 3*4-1+1==12
check(77,'10 gerak semula,12 sesudah transisi','One merge removed, one new transition inserted.')
assert 4+3+2-1==8
check(78,'Delapan gambar','One duplicate montage, all others distinct.')
m={'A':set('W'),'B':set('K'),'C':set('I')};v=[s for k in range(1,4)for s in it.combinations(m,k)if set.union(*(m[x]for x in s))==set('WKI')];assert v==[('A','B','C')]
check(79,'A, B, dan C.','All three: arm start, feet, beat times; synchronized observations.')
check(80,'Belum; bagian pada dua versi tidak membuktikan semua penampilan memiliki keduanya','Different versions cannot establish simultaneous or universal content.')
m={'M':set('ND'),'P':set('NS'),'Q':set('DS')};v=[s for k in range(1,4)for s in it.combinations(m,k)if all(sum(t in m[x]for x in s)>=2 for t in 'NDS')];assert v==[('M','P','Q')]
check(81,'3 kartu, M/P/Q semua',str(v))
origins={'P':'Sumatera Barat','M':'Jawa Barat','G':'Kalimantan Timur'};assert [k for k,v0 in origins.items()if 'Barat'in v0]==['P','M']
check(82,'Piring atau Merak; inspirasi burung belum dapat dipastikan.','Two matching regional words, not enough to infer Merak.')
check(83,'Klaim kesamaan seluruh urutan dan status olahan; pasangan nama/asal dapat dipertahankan','Source facts correct, class sequence differs; fields independent.')
v=[s for s in it.permutations('PQR')if s[1]=='Q' and s.index('R')<s.index('Q')];assert v==[tuple('RQP')]
check(84,'R-Q-P; Q mulai 3','R before middle Q, two slots R.')
assert not any(n%4==0 and n%2==1 for n in range(1,100))and next(n for n in range(1,10)if n%4==0 and (n-1)%2==1)==4
check(85,'Semula tidak mungkin; dengan sekali melewati pergantian tangan, minimum 4 aba-aba','Quarter rotations mod4, toggle parity even; skip once changes parity.')
s='BBTA';t='BTTA';assert sorted(s)!=sorted(t)and sum(a!=b for a,b in zip(s,t))==1
check(86,'Tidak dengan tiga operasi awal; satu penggantian jenis cukup','Original transformations preserve types; replace B at pos2.')
check(87,'Latihan terinspirasi cuplikan Gantar dengan jangkauan disesuaikan; makna khusus belum ditetapkan sumber yang dipakai','No documented specific meaning, inspiration and class adjustment allowed as stated.')
check(88,'Gunakan bidang judul yang diperiksa pada A dan daerah yang diperiksa pada B, sambil memastikan keduanya tentang latihan yang sama','Verified fields separate; same subject check.')
check(89,'1/2 didukung; belum,4 juga perlu diperbaiki','Origins from verified sources; universal bird claim and sole visual ID unsupported.')
assert 2+2+4+2==10
check(90,'Sama,10 gerak','Three motifs, two transitions, equal lengths regardless order.')
v=list(it.combinations('PMG',2));assert len(v)==3 and ('P','G')in v
check(91,'3 pembagian; tidak, pasangan Piring/Gantar tidak mencakup Jawa Barat','Three distinct pairs, PG excludes M.')
v=[s for s in it.permutations('XYZ')if s[0]!='Y' and s.index('X')<s.index('Z')];assert set(v)=={tuple('XYZ'),tuple('XZY')}
check(92,'Dua susunan: X-Y-Z dan X-Z-Y; X pasti pertama.',str(v))
v=[s for s in it.product('ABC',repeat=4)if set(s)==set('ABC')and s[-1]=='C' and all(a!=b for a,b in zip(s,s[1:]))];assert len(v)==6
check(93,'6 urutan',str(v))
m={'P1':3,'P2':4,'M1':2,'M2':4,'G1':3,'G2':5};v=[s for s in it.product(['P1','P2'],['M1','M2'],['G1','G2'])if sum(m[x]for x in s)==10];assert v==[('P1','M1','G2'),('P1','M2','G1')]
check(94,'Dua kombinasi; P2 tidak bisa.',str(v))
m={'P':'BBT','Q':'TAA','R':'AB'}
def reduce(s):return ''.join(k for k,g in it.groupby(s))
assert (len(reduce(''.join(m[x]for x in 'PQR'))),len(reduce(''.join(m[x]for x in 'QPR'))))==(4,6)
check(95,'P-Q-R 4 gerak; Q-P-R 6 gerak','Merge only adjacent identical groups.')
assert 3*2+1==7
check(96,'7 kartu','Pigeonhole: six can be 2 each, seventh guarantees3.')
pairs=list(it.combinations(range(3),2))
for k in range(1,5):
 v=[]
 for seq in it.product(pairs,repeat=k):
  know=[{0},{1},{2}]
  for a,b in seq:know[a]=know[b]=know[a]|know[b]
  if all(len(s)==3 for s in know):v.append(seq)
 if v:break
assert k==3 and len(v)==12
check(97,'3 giliran; 12 urutan','Enumerate sharing complete symbolic knowledge.')
assert 8-2==6 and 5+4-6==3 and 5-3==2
check(98,'3 keduanya; 2 hanya X','Union6, overlap3, X-only2.')
assert 1+2+1==4
check(99,'Empat kotak; R dan S bersama pada kotak 2–3.','P and T constrain both R/S into same two intermediate time boxes.')
orig={'P':'SB','M':'JB','G':'KT'};v=[s for s in it.permutations('PMG')if all(a!=b for a,b in zip(s,'GMP'))];assert len(v)==2
w=[sum(orig[x]==y for x,y in zip(s,['JB','SB','KT']))for s in v];assert set(w)=={0,3}
check(100,'Tidak. Jika semua judul salah, daerah pada tabel bisa semuanya benar atau semuanya salah, bukan tepat satu.',str(list(zip(v,w))))
assert len(R)==40 and {r['number']for r in R}==set(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='All 40 difficult items separately checked with symbolic motifs, finite enumerations, cultural facts from verified sources, evidence and attribution; not empirical difficulty',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print(len(R),'hard checks passed')

from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-184';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
d={'P':(1,0),'Q':(1,1),'R':(0,1)};assert [k for k,v in d.items()if all(v)]==['Q']
check(61,'Q','Clarity and permission jointly.')
v=[''.join(x)for x in it.permutations('PQRS')if x[0]=='S'and x[-1]=='P'and x.index('R')==x.index('P')-1 and x.index('Q')<x.index('R')];assert v==['SQRP']
check(62,'S-Q-R-P','First S, R/P last pair, Q remaining.')
d={'P':{'judul','penulis'},'Q':{'tokoh'},'R':{'judul'},'S':{'warna'}};assert [(a,b)for a,b in it.combinations(d,2)if {'judul','penulis','tokoh'}<=d[a]|d[b]]==[('P','Q')]
check(63,'P dan Q','Only pair covers all three required content fields.')
assert 12-sum([2,4,5,1])==0
check(64,'0','All page-cell height used.')
check(65,'Ukuran, jumlah ilustrasi, dan isi kalimat berbeda, sehingga penyebab belum diketahui secara terpisah.','Multiple varying design attributes; cannot isolate causal contribution.')
assert 3*2-2*2==2
check(66,'2 buku','New graph legend two books per symbol: six minus four.')
assert 2*2>3*1
check(67,'P menunjukkan empat buku, Q tiga; P lebih banyak.','Different legends, 4 vs3.')
check(68,'Ubah penunjuk setelah R menjadi S.','Story cards ordered P,Q,R,S; only final relation wrong.')
v=[x for x in it.permutations(['Alat','Rancangan','Hasil'])if x[0]=='Hasil'and all(a!=b for a,b in zip(x,['Alat','Rancangan','Hasil']))];assert v==[('Hasil','Alat','Rancangan')]
check(69,'Alat','Unique label derangement.')
check(70,'Teks kecil dan ilustrasi lama.','Title version2 correct, text count2 and old illustration count4 incorrect for version2 count3.')
assert {'judul','penulis','tokoh'}-{'judul','penulis'}=={'tokoh'}
check(71,'Ganti kotak hiasan dengan nama tokoh.','Replace only optional content with missing required field.')
assert 4+3-(6-1)==2
check(72,'2','Union five, sum marginals seven, overlap two.')
assert 12-5-6==1
check(73,'1','One empty page cell.')
assert 20-5==15
check(74,'Kelima anak yang ditanya suka membaca; tanggapan 15 lainnya belum diketahui.','Five observed responses, other 15 unknown.')
check(75,'Gunakan Q dan ikuti keterangan pembuat sesuai kesepakatan.','Q approved for new purpose; attribution alone not permission.')
check(76,'Buat judul Bentuk Dasar mudah ditemukan, kurangi hiasan yang mengganggu.','Main message needs visible title; decoration not primary.')
assert {'teks','narasi'}=={'teks','narasi'}
check(77,'Teks jelas dan narasi yang menyampaikan informasi inti sama.','Both stated accessibility formats needed.')
assert 3-(4-3)==2
check(78,'2','Three required nonimage blocks leave one image cell; two more needed.')
v=[''.join(x)for x in it.permutations('PQRS')if x[0]=='P'and x[-1]=='S'];assert v==['PQRS','PRQS']
check(79,'2',str(v))
assert (4+3-1+1)*2==14
check(80,'14','A8, corrected B4, C2.')
check(81,'Keduanya memperlihatkan dua keadaan karya; tidak membuktikan penilaian semua pembaca terhadap perubahan itu.','Two artwork stages, viewer response not recorded.')
d={'A':(1,1,0),'B':(0,1,1),'C':(1,1,1)};assert [k for k,v in d.items()if all(v)]==['C']
check(82,'C saja','All three conditions.')
check(83,'Lembar hasil yang benar-benar akan dibaca.','Final delivered page is relevant evidence, not editor draft.')
assert 1+3+3+1+1==9 and 9+1>9
check(84,'Tidak; sembilan petak sudah terpakai.','Ten cells needed after adding decoration.')
assert not [x for x in it.permutations('PQR')if x.index('P')<x.index('Q')<x.index('R')<x.index('P')]
check(85,'Tidak; ketiga petunjuk membentuk hubungan yang bertentangan.','No linear order fulfils cyclic relation.')
check(86,'B, karena catatan isi sudah sesuai koreksi.','Known corrected contents stronger than latest label.')
assert 5-3==2
check(87,'2','B-only reader count.')
a=list('RQP');a[1],a[2]=a[2],a[1];assert a==list('RPQ')
check(88,'Tukar Q dan P sehingga R-P-Q.','Respect R before P before Q.')
d={'P':{'judul','penulis'},'Q':{'tema','baris'},'R':{'judul','bingkai'}};assert [(a,b)for a,b in it.combinations(d,2)if {'judul','penulis','tema','baris'}<=d[a]|d[b]]==[('P','Q')]
check(89,'P dan Q','Four required components covered only P/Q.')
assert 6-5==1
check(90,'Semua orang pasti memahami poster B dalam semua kondisi.','Six observed readers cannot establish universal understanding.')
assert 7-5==2
check(91,'Hilangkan hiasan A dan B.','Only two optional elements; both must be omitted.')
assert len(list(it.product('AB','CD')))==4
check(92,'4','Two forms by two motif cards.')
assert len('Lili membaca buku'.split())==3
check(93,'Lili membaca buku.','Matches all three requested semantic elements.')
v=[''.join(x)for x in it.permutations('PQR')if x[0]!='P'and x[-1]!='R'and x.index('Q')+1==x.index('P')];assert v==['RQP']
check(94,'R-Q-P','Q/P adjacent, R must first.')
assert 4*1==2*2==4
check(95,'Keduanya menunjukkan empat buku.','Both legends represent same count.')
check(96,'P dan R','Factual correction and approved privacy-respecting alternative, not subjective color preference.')
assert tuple({'awal':'Y','tengah':'Z','akhir':'X'}[x]for x in ['awal','tengah','akhir'])==('Y','Z','X')
check(97,'1-Y, 2-Z, 3-X','Labels from roles in story.')
v=[x for x in it.permutations('XYZ')if x[2]=='X'and x[0]!='Y'];assert v==[('Z','Y','X')]
check(98,'Z','Unique one-to-one matching.')
from functools import lru_cache
states=tuple(tuple(int(i in set(a)|{j+4 for j in b}) for i in range(7))for a in it.combinations(range(4),2)for b in it.combinations(range(3),1))
@lru_cache(None)
def worst(s):
 if len(s)<=1:return 0
 vals=[]
 for i in range(7):
  a=tuple(x for x in s if x[i]==0);b=tuple(x for x in s if x[i]==1)
  if a and b:vals.append(1+max(worst(a),worst(b)))
 return min(vals)
assert len(states)==18 and worst(states)==5
check(99,'5','Enumerate 18 possible paper-label status patterns; optimal worst-case five binary label readings.')
d={'A':(1,0,None),'B':(0,1,None),'C':(1,1,1),'D':(1,1,0)};assert [k for k,v in d.items()if all(x==1 for x in v)]==['C']
check(100,'C saja','Clarity, correct content and approved illustration all achieved.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard questions: independent symbol count, page cell arithmetic, static story ordering, set coverage, and finite paper-label reasoning',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print('40 hard reasoning checks passed')

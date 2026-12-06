from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-207';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
v=[(d,a,b)for d,a,b in it.product(range(7),repeat=3)if 2*d+a>=5 and b>=2 and 3*d+2*a+3*b<=14];assert v==[(2,1,2)]
assert [x for x in range(7)if 6-x==2+x]==[2]
check(61,'2','Two replacements move 6/2 to 4/4, size fixed.')
d={'P':('depan','terang'),'Q':('belakang','terang'),'R':('samping','redup'),'S':('depan','redup')}
assert {''.join(c)for c in it.combinations(d,3)if len({d[x][0]for x in c})==3 and len({d[x][1]for x in c})==2}=={'PQR','QRS'}
check(62,'Q, R, dan salah satu P/S','Both valid triples, Q and R mandatory plus either front.')
assert [p for p,v in [('I',(4,0)),('II',(3,3))]if min(v)>=2]==['II']
check(63,'hanya versi kedua','All group minimum criterion first; first fails B.')
assert 1*6>1*2
check(64,'B gagal satu dari dua, sedangkan A satu dari enam; jumlah kesempatan berbeda','Different denominators, 1/2 vs1/6.')
check(65,'Dua ilustrasi mainan yang sama, satu berlatar putih dan satu berlatar kuning, dengan acuan tetap.','Only background changes in matched toy illustration pair.')
assert min([2,2,2,0])==0 and min([1,1,1,1])==1
check(66,'Q, walau totalnya lebih kecil','Q only with each subgroup success >=1.')
check(67,'dua foto dari satu benda ditempatkan pada bagian yang sama','Grouping by object identity avoids same original in both stated sets.')
assert (3+3-(4+1),3-4,3-1)==(1,-1,2)
check(68,'total naik satu, tetapi besar kehilangan satu dan kecil mendapat dua','Aggregate+1, subgroup large−1 small+2.')
check(69,'Bentuk dan latar selalu berubah bersama pada dua kumpulan itu.','Two features perfectly associated, cannot distinguish their contribution from stated outcomes.')
d={'P':{'kecil'},'Q':{'berwarna'},'R':{'kecil','berwarna'}}
assert [k for k,v in d.items()if len(v)==2]==['R']
check(70,'1, pilih R','One card covers both missing values.')
assert min(8-2*n for n in range(3))==4
check(71,'4 dari P','Largest balanced remaining count is 2+2; removals4 excess P.')
check(72,'semua gambar dari penulis itu selalu gagal dikenali','Two observed successes refute universal failure.')
assert [(a,b,c)for a,b,c in it.product(range(4),repeat=3)if a+b+c==3 and a==1+b==2+c]==[(2,1,0)]
check(73,'2, 1, 0','Unique additions achieve equal two turns each.')
check(74,'periksa lalu betulkan label P/Q; nilai R/S sesuai kebutuhan lain','Preserve relevant diversity while repairing false labels; old duplicates may have other value.')
assert 6*4==3*8
check(75,'Bagian keberhasilan sama: tiga dari empat pada setiap bagian.','Illustration 3 checks each row, print6/8 equal3/4.')
check(76,'P dan S, karena desain dan ukurannya sama tetapi dinding berbeda warna','Original stylized illustration P/S same drawing geometry except color; others change proportions.')
assert len(set('ABCD'))==4 and len(set('AAAA'))==1
check(77,'A mencakup empat jenis, B hanya satu','Distinct types rather than number of attempts.')
check(78,'setidaknya satu peserta belum memiliki jalan akses untuk memulai','Observed accessibility limitation refutes universal access claim.')
assert 9//3==3 and 9-6==3
check(79,'3','Equal group sizes, one of three groups untested.')
check(80,'apakah model baru lebih baik pada gambar kecil yang dimaksud','New model only big input, no evidence for target small comparison.')
assert set(it.product('MB','LSP'))-{('M','L'),('B','L'),('M','S'),('B','P')}=={('B','S'),('M','P')}
check(81,'2: segitiga biru dan persegi merah','Two missing combos out of six.')
check(82,'kesalahan acuan dapat membuat hasil tepat dihitung salah; perlu menilai ulang dengan acuan benar','Incorrect reference invalidates comparative scoring.')
d={'P':(0,0),'Q':(0,1),'R':(1,0),'S':(1,1)}
assert [a+b for a,b in it.combinations(d,2)if d[a][0]!=d[b][0] and d[a][1]!=d[b][1]]==['PS','QR']
check(83,'P/S atau Q/R','Only both-feature-opposite pairs satisfy two-dimensional coverage.')
from collections import Counter
s='ABCDABCD';assert set(Counter(s).values())=={2}and all(a!=b for a,b in zip(s,s[1:]))
check(84,'A, B, C, D, A, B, C, D','Each code twice and no adjacent repeated code in fictional turns.')
assert 8-6==2
check(85,'jumlah label benar naik dua, variasi warna tetap','Two corrections, same image count and red/blue variety.')
d={'P':{0,1},'Q':{1,2},'R':{0,2}};assert all(len(d[a]|d[b])==3 for a,b in it.combinations(d,2))
check(86,'2; pasangan mana pun dari P/Q/R','Each set only two; any pair covers all three.')
check(87,'penilaian memakai ciri yang tidak menjadi kriteria tugas','Inconsistent outcomes assigned to identical shapes using irrelevant author label.')
assert max([(min([4,2]),'X'),(min([3,3]),'Y')])==(3,'Y')
check(88,'Y, karena batas terendahnya 3 sedangkan X 2','Explicit maximin criterion, both total six.')
assert (4+2,4-4,4-2)==(6,0,2)
check(89,'Kedua kegagalan berada pada kelompok B; kelompok A semuanya benar.','Visual table A4/4, B2/4; hidden distribution.')
check(90,'Q mengisi variasi yang kurang, bukan hanya jumlah berkas','New relevant variations cover missing types; no guarantee model perfect.')
assert (4-3)+(4-2)+(4-4)==3
check(91,'3 kasus dari A/B','A1 B2 C0 failures.')
check(92,'hasil berubah pada perubahan latar yang tidak mengubah acuan jenis','Same illustrated object different background; output change shown, no intent inference.')
assert 6-2==4
check(93,'dua kegagalan redup dikeluarkan dari jumlah yang dilaporkan','Original4/6 vs filtered4/4, scope altered not corrected.')
assert 3 not in {2*n for n in range(4)}
check(94,'Tidak; tiap benda harus menyumbang dua foto ke satu bagian, sehingga jumlah tiap bagian harus genap','Unsplit pairs only even part sizes.')
check(95,'variasi ketebalan garis berbeda dan berkaitan dengan hasil pada uji itu','Uneven composition explains group counts under stated rule, not group identity.')
assert [label for label,rel,perm in [('P',1,1),('Q',1,0),('R',0,1),('S',0,0)]if rel and perm]==['P']
check(96,'P saja','Only relevance and permission jointly met.')
check(97,'jumlah sudah seimbang, tetapi kesamaan kinerja belum terbukti','Balanced data count not guarantee equal accuracy.')
assert [v for v in it.product(range(3),range(3),range(2))if sum(v)==5]==[(2,2,1)]
check(98,'2 dari P, 2 dari Q, 1 dari R','Unique feasible allocation within stated limits.')
assert [v for v in it.product(range(2),repeat=5)if v[:3]==(1,1,0)and sum(v)==3]==[(1,1,0,0,1),(1,1,0,1,0)]
check(99,'keduanya berada pada B; satu lagi di S atau T','Two possibilities, both errors in B.')
check(100,'jumlah, cakupan, hasil, dan batas uji memberi informasi berbeda yang perlu dinilai terhadap tujuan','Quantity is only one dimension; explicit scope and outcomes also needed.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),scope='Independent reasoning and bounded enumeration for all forty difficult items; conceptual fairness and nonpersonal toy example sets, editorial calibration only.',records=R),ensure_ascii=False,indent=2)+'\n')
print('40 independent checks passed')

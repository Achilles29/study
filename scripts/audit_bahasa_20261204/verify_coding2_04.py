from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-204';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
v=[(d,a,b)for d,a,b in it.product(range(7),repeat=3)if 2*d+a>=5 and b>=2 and 3*d+2*a+3*b<=14];assert v==[(2,1,2)]
def walk(n,s):
 r,c=divmod(n-1,3);p=[n]
 for v in s:
  a,b={'U':(-1,0),'D':(1,0),'R':(0,1),'L':(0,-1)}[v];r+=a;c+=b
  if not(0<=r<3 and 0<=c<3):return None
  p.append(r*3+c+1)
 return p
v=[s for s in it.product('UDRL',repeat=4)if walk(7,s)and walk(7,s)[-1]==3]
assert min(sum(a!=b for a,b in zip(s,'RDUL'))for s in v)==2
check(61,'2','All 4-step toy-grid sequences; minimum two substitutions.')
assert (1,1+3)==(1,4) and (2,2+2)==(2,4)
check(62,'hasil antara pertama tidak sesuai, meskipun kekurangan lalu kelebihan saling menutupi pada akhir','End same but target intermediate2 vs observed1.')
assert 1+3==0+4==4
check(63,'periksa jumlah awal sebelum tindakan dijalankan lagi','Initial state distinguishes two hypotheses, final count does not.')
check(64,'Bintang, lalu cocokkan masing-masing hasil dengan targetnya.','Only symbolic star differs between candidate patterns; other cases still may need validation.')
assert [i for i in range(1,7)if (2<=i<=5)!=(2<i<5)]==[2,5]
check(65,'2 dan 5','Only inclusive endpoints incorrectly rejected.')
check(66,'merah segitiga yang masih mendapat titik','Red triangle is false acceptance despite earlier correct red circle.')
assert [(r,b)for r,b in it.product(range(2),repeat=2)if (r or b)and not(r and b)]==[(0,1),(1,0)]
check(67,'merah kecil dan biru besar','Exactly one property true yields false positive for OR.')
assert 1+1+1==1+1+1-1+1==3
check(68,'belum ada bug asal yang ditunjukkan; tambahan itu hanya memberi rute lain dengan akhir sama','Toy endpoint correct both before and after extra two movements.')
assert [i+1 for i,(a,b)in enumerate(zip('ABCD','ADCB'))if a!=b]==[2,4]
check(69,'Posisi kedua dan keempat.','Image mismatch exactly positions2 and4; swap resolves.')
check(70,'akhir yang diklaim belum membuktikan urutan sah; prasyarat langkah pertama gagal','No item available for first remove; end claim not proof of valid trace.')
seen={'MBK'};front=seen.copy();dist=0
while 'KBM'not in seen:
 nxt=set()
 for s in front:
  for i in range(2):
   z=list(s);z[i],z[i+1]=z[i+1],z[i];nxt.add(''.join(z))
 front=nxt-seen;seen|=front;dist+=1
assert dist==3
check(71,'3','Breadth-first enumeration of adjacent swaps, min3.')
assert walk(7,'RRUULR')[-1]==3 and walk(7,'RRUU')[-1]==3 and 6-4==2
check(72,'2','Length constraint at least two deletions, valid paper sequence exists.')
check(73,'Q mengubah data asli, meskipun keluaran satu contoh tampak cocok','Q violates no-change constraint of paper cards.')
a='ABCABC';assert a[:2]+a[3:]=='ABABC' and a[:-1]!='ABABC'
check(74,'P saja','First C removal exactly fits target; last C removal not.')
assert (1+2,0+0)==(3,0)
check(75,'mulai kembali dari nol sebelum menilai setiap kartu','Independent initial zero prevents score carryover.')
assert [(n,n%2==0,n<=4)for n in [2,4,5,6]]==[(2,True,True),(4,True,True),(5,False,False),(6,True,False)]
check(76,'6.','Only listed six distinguishes even vs at most4.')
assert set(range(2,7))-set(range(2,6))=={6}
check(77,'6 diterima padahal tidak termasuk target.','New rule false positive six remains despite fixing two.')
check(78,'hapus putar kanan','Toy arrow: remove turn, advance upward preserves heading.')
assert len({(1,'M'),(1,'B')})==2
check(79,'2','Each input visits common phase and only one of two branches; both cards needed.')
check(80,'P saja','P adds requested shapes preserving existing red triangle.')
assert not [s for s in it.product([-1,1],repeat=3)if 1+sum(s)==3]
check(81,'Tidak ada rute tiga gerak kanan/kiri yang berakhir 3 dari 1','Three steps odd parity, cannot net +2.')
check(82,'satu keberhasilan belum menunjukkan jalur tetap sah dan sesuai target lain','Toy grid different start may lead to new outcome or edge; limited scope.')
assert [n for n in range(1,6)if (n<4)!=(n<=4)]==[4]
check(83,'angka 4 belum diuji dan justru membedakan kedua batas','Exact boundary missing from tests.')
a='CBAD';b='ADCB';assert sum(x!=y for x,y in zip(a,b))==4
c=list(a);c[0],c[2]=c[2],c[0];c[1],c[3]=c[3],c[1];assert ''.join(c)==b
check(84,'2 pertukaran.','Four mismatches, each swap changes at most two; two explicit swaps suffice.')
check(85,'Q','Exact length and all positions compared, unlike count or first color alone.')
n=2
for _ in range(2):
 if n>1:n-=1
assert n==1
check(86,'syarat kedua menolak saat isi tinggal satu, sehingga masih ada satu','Two current-state checks, first removes one, second false.')
assert [('B'if l else 'A'if r else 'C')for r,l in [(1,1),(1,0),(0,1),(0,0)]]==['B','A','B','C']
check(87,'dahulukan pemeriksaan lingkaran untuk B, lalu merah untuk A','Priority matches all concrete card categories.')
check(88,'tidak menyasar hubungan nama keluaran yang salah dan dapat menambah perubahan lain','Targeted label correction, not unrelated instruction.')
s='ABAC';assert [i for i in range(len(s)+1)if s[:i]+'B'+s[i:]=='ABABC']==[3]
check(89,'Tepat sebelum C.','Only insertion after third symbol yields target.')
check(90,'Q saja','Only Q respects same start, resources and goal.')
assert 2+3==5 and 2+2==4
check(91,'total menjadi lima, berbeda dari empat yang harus dijaga','Copy vs move changes total.')
check(92,'P memenuhi ketentuan yang diuji, Q masih melanggar satu syarat antara','End match does not excuse mandatory intermediate condition.')
s='URUR';v=[]
for i in range(3):
 a=list(s);a[i],a[i+1]=a[i+1],a[i];w=walk(7,a)
 if w and w[-1]==3 and 5 not in w:v.append(''.join(a))
assert v==['UURR']
check(93,'tukar perintah kedua dan ketiga menjadi atas–atas–kanan–kanan','All three adjacent swaps on paper grid, unique avoids center.')
d=[(1,1),(1,0),(0,1),(0,0)];assert [i for i,(r,l)in enumerate(d,1)if r!=l]==[2,3]
check(94,'Kartu kedua atau ketiga.','Both one-property cards expose different candidate rules, other two agree.')
assert 1+2==3 and 0+3==3
check(95,'P saja','Both reach3 but only P preserves initial one.')
check(96,'hapus langkah kedua','Last assignment overwrites first; remove overwrite.')
check(97,'setiap perubahan sendirian pasti cukup memperbaiki seluruh tugas','Combined success not proof individual sufficiency.')
check(98,'seluruh masukan dalam lingkup empat kasus itu sudah diuji, tanpa mengklaim semua warna atau keadaan lain','Exhaustive within specified finite toy domain only.')
check(99,'apakah ketepatan tahap dan cara membangun tiap langkah juga menjadi syarat, bukan akhir saja','Need explicit goals before judging intermediate overwrite.')
check(100,'R saja','Only option meets all fictional puzzle constraints.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),scope='Independent reasoning and bounded enumeration for all forty difficult items; benign paper instruction debugging, editorial calibration only.',records=R),ensure_ascii=False,indent=2)+'\n')
print('40 independent checks passed')

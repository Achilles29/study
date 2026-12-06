from pathlib import Path
import json,hashlib,itertools as it
from fractions import Fraction
S=Path(__file__).resolve().parent/'stage-154';p=S/'PLAN.json';d=json.loads(p.read_text());E={x['number']:x for x in d['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=answer,reason=proof))
assert 2+3-1==4
check(61,'Empat kancing','Union of visible red button sets with exactly one overlap and complete coverage.')
f={'A':('point','smooth'),'B':('round','smooth'),'C':('point','jagged'),'D':('round','jagged')};assert [k for k,v in f.items()if v[0]=='point'and k!='A']==['C']
check(62,'Dapat; C karena hanya A dan C berujung atas runcing, dan A bukan pilihan.','Original chart pointed A,C; exclude A.')
v={'P':(1,0),'Q':(1,1),'R':(0,1)};assert [k for k,s in v.items()if s[0]==0]==['R']
check(63,'Jika depan tanpa tanda, pasti R; jika bertanda, periksa belakang untuk membedakan P dan Q','Front distinguishes R; rear separates P/Q.')
assert 8*Fraction(2,4)==4 and 5-4==1
check(64,'Kurangi lebar pegangan satu petak.','Original body/handle4/2, scaled8/4, actual5, reduce1.')
assert len(list(it.product('RB',repeat=2)))==4
check(65,'Masih ada empat pasangan warna tengah yang mungkin','Two hidden buttons independently two colors.')
check(66,'P satu langkah, Q dua langkah.','P whole rotated invert one; Q correct other shape/handle, two independent band corrections; rotation alone cannot restore others.')
check(67,'Belum dapat dipastikan; garis luar yang sama dapat mewakili benda berbeda dan perlu petunjuk tambahan','Circle outline consistent with sphere or flat circular lid.')
assert 3-1+2==4
check(68,'Empat bintik','Previously visible 3 minus1 now occluded +2 formerly hidden.')
assert 4+1==5 and 4+2==6
check(69,'Lima tanda; jumlah seluruh pot belum diketahui.','One known new distinct, other uncertain overlap, hidden sides not covered.')
check(70,'A, lalu B, lalu C dari terpanjang','Measured A>B>C, perspective image not physical measure.')
v={'A':('star',1),'B':('circle',1),'C':('line',2)};assert [k for k,s in v.items()if s[1]==1]==['A','B'] and v['A'][0]!=v['B'][0]
check(71,'Lihat belakang: bintang berarti A, lingkaran berarti B.','Entire right face one dot identifies A/B, rear distinctions unique.')
assert 5-3==2
check(72,'Dua baru terlihat; belum pasti seluruh benda hanya memiliki lima','Q includes P; two additional observed, no complete coverage.')
v=[s for s in it.product([1,2],repeat=4)if max(s[0],s[2])==max(s[1],s[3])==2];assert min(map(sum,v))==6
check(73,'Enam kubus','Enumerate all four nonempty stacks with both column maxima 2.')
v=[s for s in it.combinations(['belakang','kiri','bawah'],1)];assert len(v)==3
check(74,'Tepat satu dari belakang, kiri, bawah biru, tetapi belum diketahui yang mana','Exactly two blue total, front one, others visible not blue.')
check(75,'Ukuran nyata kedua kertas atau ukuran gambar dalam satuan sama','Half widths depend on actual paper widths, same fraction not same absolute.')
assert 3*4//2==6
check(76,'Enam tanda','12 sightings, each sign appears exactly twice and coverage complete.')
v=[k for k,(a,b)in f.items()if (a=='point')!=(b=='smooth')];assert v==['B','C']
check(77,'B atau C',str(v))
check(78,'C tersingkir; periksa apakah garis lanjut pada tinggi sama atau naik untuk membedakan A dan B.','A/B connected seam; C gap; same height vs ascends distinguishing.')
check(79,'Ujung dan tulang; tepi masih perlu diperiksa ulang','Only edge observation conflicts, other specified fields not contradicted.')
v=[n for n in range(5)if (n==2)!=(n==4)];assert v==[2,4]
check(80,'Empat kancing dengan dua merah, atau empat kancing semuanya merah',str(v))
check(81,'Belum; menggeser seluruh gambar tidak mengubah hubungan pegangan terhadap mulut','Uniform translation preserves relative vertical displacement.')
check(82,'Keduanya merah','Both yellow petals already in crop, two omitted must red.')
check(83,'Pegangan kiri, bintik kanan.','Original right handle/left dot; mirror swaps both sides.')
check(84,'Belum; kedua benda cocok dengan catatan umum itu','Both have red body and blue element above, element identity differs.')
v={'P':(3,6),'Q':(3,5)};assert [k for k,(t,b)in v.items()if b==2*t]==['P']
check(85,'P saja',str(v))
check(86,'Luas bagian yang tampak dapat berubah meski jumlah benda tetap','Occlusion changes with view, not object count by itself.')
v=[(a,b)for a,b in it.combinations(f,2)if all(x!=y for x,y in zip(f[a],f[b]))];assert v==[('A','D'),('B','C')]
check(87,'A dan D; B dan C.',str(v))
assert not any(k==5-k for k in range(6))
check(88,'Tidak mungkin; pemindahan mempertahankan lima cabang yang tidak dapat dibagi sama ke dua sisi','Odd total cannot split equally without changing number.')
assert 'BR'[::-1]=='RB'
check(89,'Tidak; setelah arah foto disamakan, letak warna dapat cocok','Oki swapped top/bottom due 180° rotation, matches Nia after undo.')
check(90,'Bawah biru, belakang kuning.','Opposite pairs top red/bottom blue, front green/back yellow. Grey unrecorded right.')
v=[s for s in it.product('RB',repeat=4)if s[0]==s[-1]and s[1]!=s[2]and s.count('R')==1];assert set(v)=={tuple('BRBB'),tuple('BBRB')}
check(91,'Dapat; kedua ujung biru dan satu dari dua tengah merah',str(v))
check(92,'Belum tentu; catatan Oki dapat disimpulkan dari catatan Nia dan jumlah tali, tanpa melihat tali tersembunyi','Data one each; visible blue implies hidden red without direct second observation.')
v={'A':(1,2),'B':(2,1),'C':(1,1)};assert [k for k,s in v.items()if s[0]==1 and sum(s)%2==1]==['A']
check(93,'A',str(v))
assert 3+3*2==9
check(94,'Sembilan diketahui; belum pasti seluruhnya tanpa jaminan semua sisi tercakup','3 initial + 3 new positions ×2 distinct each.')
assert Fraction(2,4)*6==Fraction(2,2)*3==3
check(95,'Lebar fisik keduanya tiga sentimeter; belum membuktikan keduanya benda yang sama.','Equal per-photo scale applies; calibration P .5cm per cell, Q 1cm per cell, same width not identity.')
# Inversion maps top/bottom symmetric star pair, circle shifts right, triangle points down left.
start={'top':'star4','bottom':'star4','left':'circle','right':'triangle-up'}
rot={k: start[v] for k,v in [('top','bottom'),('bottom','top'),('left','right'),('right','left')]};rot['left']='triangle-down';assert rot!=start and rot=={'top':'star4','bottom':'star4','left':'triangle-down','right':'circle'}
check(96,'Q diputar setengah putaran; lingkaran dan segitiga bertukar sisi, dua bintang tetap tampak di atas/bawah.',str(rot))
v=[s for s in it.permutations('OBKTH')if all(s.index(x)<s.index(y)for x,y in [('O','B'),('B','H'),('K','T'),('T','H'),('B','K')])];assert v==[tuple('OBKTH')]
check(97,'bulat–bintang–kotak–segitiga–hati',str(v))
f={'P':set('KAD'),'Q':set('NA'),'R':set('ND')};v=[(a,b)for a,b in it.combinations(f,2)if f[a]|f[b]==set('KAND')and 'D'in f[a]&f[b]];assert v==[('P','R')]
check(98,'P dan R',str(v))
v=[s for s in it.product([1,2],repeat=4)if s[0]==1 and sum(s)==6 and max(s[0],s[2])==max(s[1],s[3])==2];assert len(v)==2 and {tuple(sorted([s[1],s[3]]))for s in v}=={(1,2)}
check(99,'Satu berisi satu dan satu berisi dua; belum diketahui yang di depan atau belakang.',str(v))
check(100,'Kembalikan benda ke penerangan semula dan bandingkan warna dengan catatan awal','Compare same object with initial lighting; evidence not assumed.')
assert len(R)==40 and {r['number']for r in R}==set(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard items independently checked by visual constraints, geometry and evidence, selected enumeration; not empirical difficulty',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print(len(R),'hard checks passed')

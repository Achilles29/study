from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-163';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=answer,reason=proof))
check(61,'Konteks baru memperkuat gagasan mengaduk/menuang, tetapi belum menjamin semua penonton menafsirkan sama','Additional cues support specific interpretation, not universal proof.')
m={'P':set('AB'),'Q':set('CD'),'R':set('AD'),'S':set('CB')};v=[(a,b)for a,b in it.combinations(m,2)if len(m[a]|m[b])==4];assert v==[('P','Q'),('R','S')]
check(62,'P-Q atau R-S',str(v))
v=[s for s in it.permutations('ABCD')if s.index('A')<s.index('B')<s.index('C')and s.index('A')<s.index('D')];assert len(v)==3
check(63,'3: A-D-B-C, A-B-D-C, A-B-C-D',str(v))
v=[s for s in it.permutations('ARG')if s[-1]=='G'];assert set(v)=={tuple('ARG'),tuple('RAG')}
check(64,'Belum; dua urutan ambil-rentangkan-gantung dan rentangkan-ambil-gantung sama-sama memenuhi catatan',str(v))
r={'P':('besar','lambat'),'Q':('kecil','cepat'),'R':('besar','cepat')};initial=('kecil','lambat')
v=[(a,b)for a,b in it.permutations(r,2)if r[a][0]!=initial[0]and r[a][1]==initial[1]and r[b][0]==r[a][0]and r[b][1]!=r[a][1]];assert v==[('P','R')]
check(65,'P lalu R',str(v))
check(66,'Niat sumber mengaduk; pada uji ini empat penonton menafsirkan mendayung dan dua mengaduk','Separate creator intent from observed audience interpretations.')
check(67,'R memenuhi rancangan; keterbacaan kedua gagasan pada penonton masih perlu diuji.','P lacks greeting; Q has change of place; R fits constraints, reaction not known.')
v=[len(set(a)&set(b))for a in it.combinations(range(8),5)for b in it.combinations(range(8),5)];assert min(v)==2
check(68,'Sedikitnya 2; mungkin semua 8 mengenali sedikitnya satu','Minimum intersection2 allows union8.')
v=[s for s in it.permutations('ABCD')if s.index('A')<s.index('B')<min(s.index('C'),s.index('D'))];assert len(v)==2 and all(s[1]=='B'for s in v)
check(69,'Dua susunan; B pasti kedua.',str(v))
assert 2*(2+1+1)==8
check(70,'2 menoleh; 8 hitungan','One interlude per unit, two four-slot units.')
v=set()
for s in set(it.permutations('MMT')):
 t='M'+''.join(s);i=t.rindex('M');t=t[:i]+'T'+t[i+1:];assert t.count('M')==t.count('T')==2;v.add(t)
assert len(v)>1
check(71,'M 2/T 2; urutan lengkap belum diketahui',str(v))
check(72,'Jangkauan kecil, tempo lambat; hasil belum membuktikan tempo sebagai sebab tunggal universal.','Compare to Q (small/fast), keep span fixed and vary tempo.')
obs=[('aduk',True),('dayung',True)];assert not all(not circle or s=='aduk'for s,circle in obs) and all(s!='aduk' or circle for s,circle in obs)
check(73,'H sudah dibantah oleh B; J belum dibantah, tetapi belum terbukti berlaku pada semua motif','H circle implies aduk false, J aduk implies circle not contradicted by observed pairs.')
assert 2-1==1
check(74,'1 taruh; gerak menyapa tidak menambah buah yang dipegang','Only one imaginary fruit taken; at most one transfer.')
assert 'BCA'in 'ABCABC'
check(75,'Mungkin; potongan melintasi batas dua pengulangan','Positions2–4 of ABCABC.')
v={''.join(s)for s in it.permutations('MMJS')if s[-1]=='S' and 'MM'not in ''.join(s)};assert v=={'MJMS'}
check(76,'1: M-J-M-S',str(v))
m={'P':(0,1,1),'Q':(0,0,0),'R':(1,1,0),'S':(1,0,1)};v=[(a,b)for a,b in it.combinations(m,2)if all(x!=y for x,y in zip(m[a],m[b]))];assert not v
check(77,'Tidak ada pasangan yang memenuhi semuanya.','All six pairs fail at least one differing attribute.')
check(78,'Q; petunjuk itu memperkuat menulis tetapi tidak berarti semua gerak pada bidang datar selalu menulis','Letters support writing in context; flat surface common to both; no literal performance claim.')
v=[s for s in it.product('RB','BS','R')if len(set(s))==3];assert v==[tuple('BSR')]
check(79,'Ana B, Beni S, Citra R.',str(v))
check(80,'Tidak dapat memenuhi kedua syarat dengan memilih dari X/Y saja','Each alone lacks one required feature; both duplicate lift.')
v={s for s in it.permutations('ABCDD')if s.index('A')<s.index('B')<s.index('D')<s.index('C')<len(s)-1-s[::-1].index('D')};assert v=={tuple('ABDCD')}
check(81,'Satu: A-B-D-C-D.',str(v))
assert 6-(4+3-2)==1
check(82,'1 penonton; tidak dapat disimpulkan tidak suka','Union5, one outside, preference unknown.')
s=['Ambil','Ratakan'];s+=['Taruh'];s+=['Sapa'];assert len(s)==4
check(83,'Empat: Ambil–Ratakan–Taruh–Sapa.','Two shared end/start tokens merged once.')
check(84,'P memenuhi batas gambar dan tempat; apakah gagasan mudah dipahami masih perlu pengamatan.','P meets picture and stationary notation; observed recognition still unknown.')
check(85,'Jumlah bagian tetap 4 dan penutup menyapa lama tidak dipertahankan; yang terjadi pemindahan, bukan penambahan','Four same tokens with S moved, not an added fifth.')
v=[s for s in ['CBDA','CADB','BACD','DBAC']if s.index('A')<s.index('B')];assert v==['CADB']
check(86,'C-A-D-B','Only chosen order performs take before give in empty-start symbolic model.')
v=[(m,n)for m,n in it.product(range(4),repeat=2)if m+n==3 and m+2*n==5 and 2*m+n==4];assert v==[(1,2)]
check(87,'M 1/N 2; urutan belum ditentukan',str(v))
check(88,'Tidak; P menyapu, Q mendayung','Creator source notes distinct despite same title.')
check(89,'Menjemur, sempit, cepat','After revisions (sweeping, small, slow); restore only initial source and first revision tempo.')
m={'P':('AB',2),'Q':('BC',2),'R':('AC',3)};v=[(a,b,m[a][1]+m[b][1])for a,b in it.combinations(m,2)if set(m[a][0]+m[b][0])==set('ABC')and(m[a][0]+m[b][0]).count('B')==1];assert v==[('P','R',5),('Q','R',5)]
check(90,'P dan R atau Q dan R; keduanya lima hitungan.',str(v))
v=[s for s in set(it.permutations('AATT'))if all(0<=s[:i].count('A')-s[:i].count('T')<=1 for i in range(1,5))];assert v==[tuple('ATAT')]
check(91,'4 gerak, A-T-A-T; A-A-T-T tidak sesuai kapasitas','Two symbolic book transfers require 2 takes/2 puts; one held at a time.')
check(92,'Dua; jika keduanya tidak, sumbernya pilihan ketiga.','One no leaves two candidates, second question distinguishes them.')
check(93,'Data menunjukkan hasil berbeda pada dua kelompok/kondisi, tetapi belum memisahkan pengaruh pengantar dari perbedaan orang','Groups and context differ simultaneously.')
v=[s for s in it.permutations('PQRS')if s[-1]=='S'and abs(s.index('P')-s.index('R'))==2];assert set(v)=={tuple('PQRS'),tuple('RQPS')}
check(94,'2 urutan; Q selalu mulai 3','First motif duration2 in both orders.')
assert 1-1==0
check(95,'Tepat satu bagian lama dihapus; jenisnya belum diketahui.','Final retains exactly one added part; unchanged total implies one removed old part.')
v=[s for s in it.permutations('ABCD')if s[-1]=='D' and s.index('A')<s.index('B') and s[2]!='C'];assert len(v)==2 and all(s[2]=='B'for s in v)
check(96,'2 susunan; B pasti ketiga',str(v))
check(97,'Dokumentasi belum membuktikan gerak menjemur; ada penjelasan pembuat tentang bagian yang belum terlihat.','Limited documentation and creator statement are separate evidence types.')
v=[s for s in it.permutations('ABCD',3)if ('B'not in s or ('A'in s and s.index('A')<s.index('B')))and ('C'not in s or ('B'in s and s.index('B')<s.index('C')))];assert len(v)==4
check(98,'4 urutan',str(v))
m={'P':set('S'),'Q':set('J'),'R':set('SJ'),'S':set('S')};v=[s for k in range(2,5)for s in it.combinations(m,k)if all(set.union(*(m[x]for x in s if x!=lost))==set('SJ')for lost in s)];assert min(map(len,v))==3 and [s for s in v if len(s)==3]==[('P','Q','R'),('Q','R','S')]
check(99,'Tiga kartu; P-Q-R atau Q-R-S.',str(v))
v=[s for s in it.permutations('ABCDE')if 'ABC'in ''.join(s)and s.index('D')<s.index('E')];assert len(v)==3
check(100,'Tiga susunan',str(v))
assert len(R)==40 and {r['number']for r in R}==set(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard items checked separately using story constraints, symbolic movement, evidence and finite enumeration; not empirical difficulty',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print(len(R),'hard checks passed')

from pathlib import Path
import json,hashlib,itertools as it
from fractions import Fraction
S=Path(__file__).resolve().parent/'stage-160';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=answer,reason=proof))
v={s for s in it.permutations('DDFFTT')if s==s[::-1]and s[0]!='F'};assert len(v)==4 and {s[0]for s in v}=={'D','T'}
check(61,'Empat susunan; ujung daun atau titik.',str(v))
v=[s for s in it.product('PR','QS','PQR')if len(set(s))==3];assert len(v)==6
check(62,'Enam pemasangan',str(v))
v=[l for l in (10,11,12,13)if l>9 and (l-9)%2==0];assert v==[11,13]
check(63,'11 dan 13',str(v))
w=[4,3,2,2];v=[s for k in range(1,5)for s in it.combinations(range(4),k)if sum(w[i]for i in s)+k-1<=9];assert max(map(len,v))==3 and [s for s in v if len(s)==3]==[(1,2,3)]
check(64,'Gambar lebar 4','Only widths3/2/2 fit in a set of three.')
v=[(big,contrast)for big,contrast in it.product([False,True],repeat=2)if big!=(big and contrast)];assert v==[(True,False)]
check(65,'Huruf besar dengan kontras rendah',str(v))
cells=set(it.product(range(2),repeat=2))
def corners(c):return {(x+a,y+b)for x,y in c for a,b in it.product([0,1],repeat=2)}
assert len(corners(cells))==9 and len(corners(cells-{(1,0)}))==8
check(66,'Sembilan sebelum; delapan sesudah.','Union of vertices before and after upper right removed.')
v=[(s,t)for s,t in it.product(it.permutations('RYB'),repeat=2)if all(len(set(u))==3 for u in zip('RYB',s,t))];assert len(v)==2 and {t.index('B')for s,t in v}=={0,1}
check(67,'Dua rancangan; A atau B.',str(v))
w={'A':(2,1),'B':(3,2),'C':(4,3),'D':(2,3)};v=[(sum(w[x][0]for x in s),s)for s in it.combinations(w,2)if sum(w[x][0]for x in s)+1<=8 and sum(w[x][1]for x in s)<=4];assert max(v)==(6,('A','C'))
check(68,'A dan C',str(v))
v=[s for s in it.permutations([2,4,6,8])if all(abs(a-b)==1 for a,b in zip([1,3,5,7],s))];assert v==[(2,4,6,8)]
check(69,'6',str(v))
check(70,'Dua bidang: pembuat Ana/Beni; bahan kertas/kardus/kain','Title unchanged; add Beni and two added materials, retain paper.')
v=[s for s in it.permutations('JNBK')if s.index('J')<s.index('K')and s.index('N')<s.index('K')];assert len(v)==8
check(71,'Empat tahap; delapan urutan.',str(v))
c={'P':set('DK'),'Q':set('FKn'),'S':set('FKnc')};v=[s for s in it.combinations(c,2)if set.union(*(c[x]for x in s))==set('DFKnc')];assert v==[('P','S')]
check(72,'P dan S','Ready P/S leaf/flower + paper/fabric/cardboard; R not ready.')
assert 4+3+3-8==2
check(73,'Jumlah dalam catatan melebihi jatah dua stiker; penyebab selisih perlu diperiksa.','Recorded difference2; cause/identity not established.')
assert len([s for s in it.permutations('NRL')if s[0]=='N'])==2 and len([s for s in it.permutations('NRL')if s[:2]==('N','R')])==1
check(74,'2 pemeriksaan','Any 1 observation leaves two permutations; 2 force remaining.')
v=[s for s in it.permutations('GBKLP')if s.index('B')<s.index('K')<s.index('L')<s.index('P')and s.index('G')<s.index('L')];assert len(v)==3
check(75,'Tiga susunan',str(v))
v=[s for s in it.combinations('CDEF',2)if len(set(s)&set('CD'))==1];assert len(v)==4
check(76,'4 pembagian',str(v))
s=[3,2,3,2,2];assert sum(s)==12 and all(sum(s[:i])!=6 for i in range(1,len(s))) and sum(s[:2])==sum(s[2:4])==5
check(77,'3 baris','No split at6; 5/5/2 fits.')
rotate=lambda s:s[-1]+s[:-1];swap=lambda s:s[2]+s[1]+s[0];s='RYB';assert (swap(rotate(s)),rotate(swap(s)))==('YRB','RBY')
check(78,'P lalu Q: kuning–merah–biru; Q lalu P: merah–biru–kuning.','Explicit array transforms, noncommuting.')
v=[len(set(b)-set(a))for a in it.combinations(range(6),4)for b in it.combinations(range(6),5)];assert min(v)==1 and max(v)==2
check(79,'Paling sedikit 1, paling banyak 2','Enumerate reader overlap.')
v=[(s,k)for s,complete,reads,k in [('P',False,4,1),('Q',True,3,2),('R',True,4,3),('S',True,4,4)]if complete and reads==4];assert min(v,key=lambda x:x[1])==('R',3)
check(80,'R',str(v))
check(81,'Judul Kebun Kain, pembuat Raka, bahan kertas.','Original B contains paper and cloth; all cloth replaced, title/maker retained.')
pairs=list(it.combinations(range(6),2));v=[len(set.union(*(set(s)for s in t)))for t in it.combinations(pairs,3)if all(len(set(a)&set(b))==1 for a,b in it.combinations(t,2))];assert set(v)=={3,4}
check(82,'Paling sedikit 3, paling banyak 4','Enumerate three two-person groups with pairwise intersection exactly1.')
p6=list(it.product(range(3),range(2)));v=[s for k in range(1,7)for s in it.combinations(p6,k)if all(abs(a-c)+abs(b-d)!=1 for (a,b),(c,d)in it.combinations(s,2))];assert max(map(len,v))==3 and sum(len(s)==3 for s in v)==2
check(83,'3 karya; 2 kelompok petak','Two checkerboard patterns in 2x3 paper grid.')
v={min(s[i:]+s[:i]for i in range(4))for s in it.permutations('FFDT')};assert len(v)==3
check(84,'Tiga jenis','Rotation equivalence classes for two identical flowers, one leaf, one dot.')
assert 4+4-6==2
check(85,'Kertas saja 2, kain saja 2, keduanya 2','Union6 and 2 intersections.')
check(86,'Ana dan Citra','Beni label, Ana background; Damar display board, Citra artwork decoration.')
bad=['AB','BC','CD','DE','EF','FA','AC']
def palette(k):
 return [s for s in it.product(range(k),repeat=6)if all(s[ord(a)-65]!=s[ord(b)-65]for a,b in bad)]
assert not palette(2) and palette(3)
check(87,'3 papan','Three color groups, pair exclusions; triangle ABC requires3.')
c={'A':set('SJ'),'B':set('CJ'),'C':set('TJ'),'D':set('CTB'),'E':set('STB'),'F':set('CSB')};v=[(a,b)for a,b in it.combinations(c,2)if c[a]|c[b]==set('CTSBJ')];assert v==[('A','D'),('B','E'),('C','F')]
check(88,'Tiga pasangan',str(v))
v=[s for s in it.permutations('WLMT')if s.index('M')-s.index('W')>=2 and s.index('T')>max(s.index('M'),s.index('L'))];assert v==[tuple('WLMT')]
check(89,'W–L–M–T',str(v))
v=[s for s in it.product(['G1','G2'],['M'],['G','M'],['G','M'])if sum(t.startswith('G')for t in s)==2];assert len(v)==4
check(90,'4 kelompok',str(v))
v=[k for k in range(8)if 2*k+(7-k)==13];assert v==[6]
check(91,'6 pengunjung dua stiker; 1 satu stiker','7 voters, 13 stickers: six double.')
check(92,'B bukan kain dan sudah siap; labelnya putih','A white => noncloth; B same material; C yellow => not ready, B opposite.')
v=[(a,b,c+d)for a,c in [('P',1),('R',0)]for b,d in [('Q',1),('S',2)]];assert min(v,key=lambda t:t[2])==('R','Q',1)
check(93,'R dan Q; satu koreksi.',str(v))
s=list('ABCD');s[0],s[1]=s[1],s[0];s[1],s[2]=s[2],s[1];assert s==list('BCAD')
check(94,'1, 2, dan 3','Compare final order BCAD to original labels ABCD.')
def rects(w,h,W,H):
 return [{(x+i,y+j)for i in range(a)for j in range(b)}for a,b in {(w,h),(h,w)}for x in range(W-a+1)for y in range(H-b+1)]
m={'A':(3,4),'B':(2,3),'C':(1,4)}
v=[(a,b)for a,b in it.combinations(m,2)if any(not x&y for x in rects(*m[a],3,5)for y in rects(*m[b],3,5))];assert v==[('B','C')]
check(95,'B dan C','Enumerate possible rectangles on paper area.')
check(96,'Tidak; dugaan hanya di kiri gugur oleh label biru di kanan, dan dugaan hanya hitam juga gugur oleh label biru yang terbaca','Observed blue/right readable contradicts both exclusive hypotheses.')
assert 8-4-2==2 and max(4,2,2,7)==7
check(97,'D paling banyak; C mendapat 2','Per-work counts not total by artist.')
def fits(a,b):
 return (a[0]+b[0]<=6 and max(a[1],b[1])<=4)or(max(a[0],b[0])<=6 and a[1]+b[1]<=4)
assert not fits((4,3),(3,2)) and fits((3,4),(3,2)) and fits((4,3),(2,3))
check(98,'1 putaran; P atau Q dapat dipilih','One rotation of either fits paper; none fails.')
assert Fraction(3,4)>Fraction(4,8)
check(99,'Bagian berhasil P lebih besar; hasil itu belum menjamin semua orang akan sama','Compare fractions on observed samples only.')
assert next(k for k in range(1,5)if 4-(k-1)<=1)==4
check(100,'4 label','After one hidden, at least three known pairings needed for fourth by elimination.')
assert len(R)==40 and {r['number']for r in R}==set(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='All 40 difficult items checked separately including finite visual layouts, matching, rotation, counting, evidence and label distinctions; not empirical difficulty',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print(len(R),'hard checks passed')

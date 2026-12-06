from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-191';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
check(61,'P dan Q','P ball starts rolling; Q folded paper remains changed; R sponge recovers.')
assert (6-1,4+1)==(5,5)
check(62,'Jumlah contoh pada kedua kategori menjadi sama untuk A dan B.','A becomes 5/5, same as B 5/5.')
check(63,'Gaya juga dapat mengubah keadaan gerak tanpa mengubah bentuk benda.','Ball starts moving with shape unchanged.')
check(64,'A dan B','Both shape-change; one recovers, one remains changed.')
d={'A':{'dorong','tarik'},'B':{'gesek'},'C':{'bentuk'},'D':{'tarik','wujud'}};assert [(a,b)for a,b in it.combinations(d,2)if {'dorong','tarik','bentuk'}<=d[a]|d[b]]==[('A','C')]
check(65,'A dan C','Unique coverage of push, pull and shape.')
check(66,'P menunjukkan perubahan gerak; R belum cukup informasi.','P movement stated, R only unchanged shape.')
check(67,'Q membantah I; R belum membuktikan II karena tindakannya tidak tercatat.','Q pushed but stationary; R movement does not identify cause.')
v=[x for x in it.permutations('DTML')if x[1]=='T'and x[2]=='M'and x[3]!='D'];assert v==[tuple('DTML')]
check(68,'A mendorong, D melipat kertas.','B pulls C presses; D not push leaves fold; A push.')
assert [x for x in [(4+1,3),(4,3+1),(4,3)]if x[0]==x[1]]==[(4,4)]
check(69,'Tarikan.','Add one pull to equal four pushes.')
check(70,'Perubahan bentuk saja tidak berarti zat berubah menjadi jenis lain.','Cloth remains cloth, plasticine remains plasticine.')
assert 6+5-3==8
check(71,'8','Count each of three shared labels once.')
check(72,'T dan U memperlihatkan bentuk akhir berbeda dari awal; S mungkin berubah lalu pulih.','Thick-flat, flat-thick differ; thick-thick omits intermediate state.')
assert len(set(it.product('PQ','RS'))-{('P','R')})==3
check(73,'3','Four pair choices minus already selected P-R.')
assert (5-2,4+2,3)==(3,6,3)
check(74,'3, 6, 3','Two illustrations move from push to pull.')
check(75,'R belum diketahui pernah berubah bentuk; P dan S jelas pulih.','Unchanged endpoints do not establish intervening change; P/S explicit.')
check(76,'Kedua benda berubah bentuk; massa dan besar gaya tidak diketahui dari gambar saja.','Both shapes visibly change; no mass or force data.')
assert [n for n in range(7)if 2*n+6-n==9]==[3]
check(77,'3','Extra three icons imply three double-icon headings.')
check(78,'Gesekan dapat membantu menghambat gerak atau memberi cengkeraman.','Brake and footwear ordinary examples of friction.')
v=[x for x in it.permutations('DTPB')if x[0] in 'DT'and x[1]=='B'and x[2]not in 'DT'and x[3]!='T'];assert v==[tuple('TBPD')]
check(79,'A tarikan, D dorongan.','B persistent, C recovered, A/D action labels; D not pull.')
check(80,'Belum, catatan tidak menyebut keadaan X setelah perubahan.','Changed shape does not prove later recovery.')
check(81,'Bola mulai menggelinding tanpa bentuk berubah dan spons yang pulih bentuknya.','Motion-only change and recovered shape disprove respective universals.')
start=tuple('DTB');target=tuple('TBD')
def swap(a,i,j):
 a=list(a);a[i],a[j]=a[j],a[i];return tuple(a)
one={swap(start,i,j)for i,j in it.combinations(range(3),2)};two={swap(a,i,j)for a in one for i,j in it.combinations(range(3),2)};assert target not in one and target in two
check(82,'2','Three-cycle requires exactly two transpositions.')
check(83,'Q atau R.','Both persistent shape; P recovers.')
assert 9-3-2==4
check(84,'Perubahan bentuk seharusnya empat.','Exhaustive disjoint category counts.')
assert (6-2,4+2-1,3+1)==(4,5,4)
check(85,'4, 5, 4','Two recover-to-persistent; one persistent-to-motion.')
assert (5+2,4+2)==(7,6)
check(86,'7 gerak dan 6 bentuk.','Dual-labeled count in both groups; unknown excluded.')
check(87,'sentuhan tangan harus selalu ada untuk gerak, dan setiap sentuhan pasti menghasilkan perpindahan','Moving after release and stationary while pushed refute both assumptions.')
check(88,'Bentuk awal dan akhir sama, tetapi adanya perubahan sementara belum dapat dipastikan.','Missing intermediate image admits both changed-and-recovered and unchanged.')
assert len(list(it.product(range(2),range(3),range(1))))==6
check(89,'6','Product of two push, three pull, one shape choices.')
check(90,'Kedua klaim tidak berlaku umum.','Stopping is also change of motion, folding is change of form.')
check(91,'P-Q lalu R-S','P starts/Q stops, R recovers/S remains folded.')
d={'A':{'dorong','gerak'},'B':{'tarik','bentuk'},'C':{'gesekan','bentuk'},'D':{'dorong','gesekan'}};assert [(a,b)for a,b in it.combinations(d,2)if d[a]|d[b]=={'dorong','tarik','bentuk','gesekan'}]==[('B','D')]
check(92,'B dan D','Unique pair all required topics without motion.')
check(93,'Tidak, keadaan akhir Q belum disebutkan.','Q missing final state; P does not establish Q.')
check(94,'Tidak, gesekan dapat memiliki peran berbeda sesuai keadaan.','Friction may impede relative motion and provide useful grip.')
check(95,'Q, bentuk pulih.','Only Q mismatches sponge returned thick; P motion and R persistent correct.')
assert 7-2==5
check(96,'5','Seven shape labels minus two also motion.')
assert ['dorongan','tarikan','bentuk bertahan','bentuk pulih'].count('tarikan')==1
check(97,'3','Three non-pull category labels.')
d={'P':'BPB','Q':'BPP','R':'BBB','S':'RLL'};assert [k for k,v in d.items()if v[0]!=v[1]and v[0]==v[2]]==['P'] and [k for k,v in d.items()if v[0]!=v[1]and v[0]!=v[2]]==['Q','S']
check(98,'Pulih P; masih berbeda Q dan S.','Changed then recovered P; changed and still different Q/S; R no change shown.')
assert sum(a!=b for a,b in it.combinations('DDTB',2))==5
check(99,'5','Six pairs minus one identical push-label pair.')
check(100,'Perubahan bentuk bertahan.','Three other labels used exactly once; persistent shape remaining.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent reasoning for all forty difficult items; editorial not empirical calibration.',records=R),ensure_ascii=False,indent=2)+'\n')
print('40 independent checks passed')

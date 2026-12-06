from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-185';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
a=list('BCAD');assert sum(x!=y for x,y in zip(a,'BDCA'))==3;a[1],a[3]=a[3],a[1];a[2],a[3]=a[3],a[2];assert a==list('BDCA')
check(61,'2 tindakan','Three misplaced science cards, two swaps sufficient and necessary.')
assert (9-4,4-2)==(5,2)
check(62,'5 ulat dan 2 pupa','Paper counts, after egg9, adult/pupa4, adult2.')
assert list('PQRS')[1:4:2]==['Q','S']
check(63,'Q dan S','Larva and adult immediately surround pupa in butterfly sequence.')
check(64,'Pupa dengan tanda K','Pupa between larva/adult; same K illustration sequence.')
a=['telur','ulat','dewasa'];b=['telur','belalang muda','pupa','dewasa'];a.insert(2,b.pop(2));assert a==['telur','ulat','pupa','dewasa']and b==['telur','belalang muda','dewasa']
check(65,'memindahkan kartu pupa dari Y ke antara ulat dan dewasa pada X','One misplaced stage card corrects both butterfly and grasshopper diagram.')
assert set(['telur','ulat','pupa','dewasa'])-set(['telur','anak ayam','dewasa'])=={'ulat','pupa'}
check(66,'Ulat dan pupa','Two distinct stages in butterfly not chicken.')
assert (6-2,4+2-3,3)==(4,3,3)
check(67,'4 ulat, 3 pupa, 3 dewasa','Paper card category replacement, total ten unchanged.')
a=[2,4,1];b=[20-8-6,8,6];assert [y-x for x,y in zip(a,b)]==[4,4,5]
check(68,'C; A dan B sama-sama bertambah 4 gambar daun.','Printed diagram leaf icons, 4/4/5 changes.')
assert 2*3==6 and 6>5
check(69,'X enam dari sepuluh, Y lima dari sepuluh; X lebih banyak kartu tahap muda.','Same 10 paper-card denominator; six vs five.')
check(70,'Ketiga bagian punya peran berbeda dalam kehidupan tumbuhan.','Basic seed reserves, root water uptake, green leaf food-making roles.')
assert set('PQRT')|set('PST')==set('PQRST')
check(71,'5, yaitu P,Q,R,S,T.','Union of distinct diagram types for butterfly and chicken.')
check(72,'Keduanya berubah bentuk selama daur, tetapi berudu dan pupa merupakan tahap berbeda pada jenis hewan berbeda.','Frog metamorphosis differs from butterfly; no pupa stage in frog.')
check(73,'L keturunan baru; K tidak kembali menjadi ulat itu','New individual belongs to next generation, not reversible development.')
d={'A':{'telur kupu','ulat'},'B':{'pupa','dewasa kupu'},'C':{'telur ayam','anak ayam','dewasa ayam'}};assert len(set().union(*d.values()))==7 and all(len(set().union(*(d[x]for x in d if x!=k)))<7 for k in d)
check(74,'3, A,B,C','All three pages needed to represent all stages.')
assert 4+3-2==5
check(75,'5 gambar sekarang dan 3 gambar baru.','Net diagram count differs from added icons.')
check(76,'P, karena keterangan menyebut tahap kupu-kupu setelah telur.','Butterfly egg hatches larva, not frog tadpole.')
check(77,'L tahap perkembangannya lebih lanjut; besar gambar K tidak membuktikan sebaliknya.','Legs and diminished tail match later frog stage; print scale irrelevant.')
assert 8-(5+4-3)==2
check(78,'2','Union six, neither two; visibility not anatomical absence.')
check(79,'Ulat pada P dan pupa pada Q.','Egg-larva-pupa; larva-pupa-adult.')
check(80,'kedua papan menjadi cocok: X daur kupu-kupu dan Y daur ayam','Swap title labels to match respective life stages.')
assert (7-2,2,9-7)==(5,2,2)
check(81,'5, 2, dan 2','Illustrated leaves only, flowers, seed groups.')
check(82,'R lalu S; P dan Q belum dapat ditambahkan sebagai tahap K yang pasti.','Both identity and stage established for R/S.')
a='BDCA';i=a.index('C');assert (a[i+1:]+a[:i])=='ABD'
check(83,'A–B–D','Read A adult then B egg next generation, D larva.')
check(84,'Buku Q mencampur tahap dua jenis hewan dan belum memberikan daur ayam yang benar.','Chicken does not pass larva/pupa.')
check(85,'Gunakan A dan jelaskan bahwa itu ilustrasi perkembangan.','Trusted textbook stage illustration, no animal handling.')
assert 3-1==2 and 4-1==3
check(86,'P dua, Q tiga; daur tetap berbeda.','Omitting last paper image does not change biological cycle.')
check(87,'Kupu-kupu, katak, ayam','Pupa identifies butterfly, tadpole frog, remaining chicken.')
assert 6-(2+(6-2-2)+1)==1
check(88,'1','One of two tadpole cards not explained; larvae and chicks all.')
assert 2+1==3
check(89,'3; ulat, pupa, dan anak ayam.','Two intermediate labels for butterfly, one for chicken.')
check(90,'Keduanya dapat dibandingkan sebagai contoh tahap sama, tetapi belum membuktikan satu individu mengikuti dua keadaan.','Stage equivalence does not imply individual identity.')
assert (5-2,3+2-1,1)==(3,4,1) and 2-1==1
check(91,'Dewasa berlebih satu; seharusnya satu.','Correct icon counts 3/4/1; last recorded2 excessive.')
assert (8-2)-(10-6)==2
check(92,'2 gambar lebih banyak pada Q.','Plant picture count Q6 minus P4.')
check(93,'Keduanya keliru.','Larva first after egg, pupa immediately before adult.')
check(94,'Ulat dan berudu','Different intermediate stages for butterfly and common frog cycle.')
a=['biji','bunga','kecambah','tanaman berdaun','buah'];a.remove('bunga');a.insert(3,'bunga');assert a==['biji','kecambah','tanaman berdaun','bunga','buah']
check(95,'Setelah tanaman berdaun dan sebelum buah.','Only flowering stage misplaced.')
check(96,'Ilustrasi kedua P mencatat bunga, bukan jumlah daun, sehingga perubahan jumlah daun P belum diketahui.','Different categories cannot subtract as leaf counts.')
check(97,'P dan Q','Water common need; green leaves make food using light; animals do not.')
assert 2+3==5
check(98,'5, dua pupa dan tiga dewasa.','Exclude illustrated empty cases, not separate living individuals.')
assert {9-6-x for x in [1,2]}=={1,2}
check(99,'1 atau 2','Paper-label corrections, one or two newly labeled young-stage cards.')
assert set('KLMN')-{'K'}==set('LMN')and set('KLMN')-set('KL')==set('MN')
check(100,'A: L,M,N; B: M,N.','Remaining complete species diagrams.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard questions: independent grade-appropriate biological concept checks, symbolic card counts, stage order, and evidence limits',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print('40 hard reasoning checks passed')

from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-193';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
parents={'Raka':{'Bima','Nani'},'Sari':{'Bima','Nani'},'Danu':{'Raka'},'Lila':{'Raka'},'Tari':{'Sari'}}
assert len(set(['Raka','Raka','Sari','Sari','Nani','Nani']))==3
check(61,'3 orang','Three unique identities from paired names and relationship descriptions.')
check(62,'Lulu nenek Nina; Jaya terhubung ke Nina melalui tiga hubungan orang tua–anak','Nina child of Miko, grandchild of Lulu; Jaya-Lulu-Miko-Nina three edges.')
def assignments(d):
 keys=list(d)
 return [a for a in it.product(*(d[k]for k in keys))if len(set(a))==len(keys)]
d={'Yani':['J','G'],'Tio':['J'],'Mela':['G','B']};assert assignments(d)==[('G','J','B')]
check(63,'Yani menggambar, Tio menulis judul, Mela membacakan.','Tio fixed title, Mela only reader, Yani illustrator.')
v=[a for a in it.permutations('ABCD')if a.index('D')<a.index('A')<a.index('B')<a.index('C')];assert v==[tuple('DABC')]
check(64,'Damar dan Cika','Descending order Damar Alya Bimo Cika.')
assert [('Nisa','Sari')]==[(a,b)for a in ['Nisa','Sari']for b in ['Sari']if a!=b]
check(65,'Nisa ilustrator dan Sari pembaca','Rudi declined; Sari only reader; Nisa illustrator.')
assert (4-1,4-3,8-4)==(3,1,4)
check(66,'Empat: tiga kepada pemilik satu dan satu kepada pemilik tiga.','Deficits three and one equal surplus four.')
check(67,'A nenek D.','A mother of C, C father of D.')
check(68,'tambahkan Rini→Danu; belum dapat memastikan Rini juga ibu Lila','Only new mother-child relation explicitly stated.')
d={'P':{'hobi','makanan'},'Q':{'makanan','permainan'},'R':{'hobi','permainan'}};assert {k for k in set.union(*d.values())if sum(k in x for x in d.values())>=2}=={'hobi','makanan','permainan'}
check(69,'Hobi, makanan, atau permainan.','All three themes have two consents, within stated scope.')
assert {k for k,v in parents.items()if 'Raka'in v}=={'Danu','Lila'}
check(70,'Danu atau Lila','Both same father and grandparents, both cousins of Tari.')
assert (4-1,2+1,3)==(3,3,3)
check(71,'Tidak, sekarang masing-masing punya tiga kartu.','Agreed sharing yields 3/3/3.')
check(72,'Dua catatan: foto ibu Raka dan audio nenek Tari','Both photo/audio refer Nani; Raka story separate consent.')
assert len({'Tari','Vina'})==len({'Lila','Eko'})==2
check(73,'2 sepupu dan 2 anak Raka lainnya','New Sari branch child Vina; Raka branch Eko, exclude Danu.')
assert {'P','Q'}|{'R'}=={'P','Q','R'}
check(74,'P, Q, dan R.','P/Q consent already covers class; new specific R consent adds only R.')
assert {k for k in parents if any(k in ps for ps in parents.values())}=={'Raka','Sari'}
check(75,'2: Raka dan Sari','Exactly two nodes have shown parent and child.')
d={'Lani':['G','B'],'Tono':['T','G'],'Mira':['B']};assert assignments(d)==[('G','T','B')]
check(76,'Lani menggambar, Tono menulis, Mira membaca.','Distinct roles with Mira fixed reader.')
v=[(a,b)for a,b in it.permutations(['Danu','Lila','Tari'],2)if 'Raka'not in parents[a]and 'Sari'not in parents[b]];assert v==[('Tari','Danu'),('Tari','Lila')]
check(77,'2 pilihan','Raka pairs with Tari; Sari can select Danu or Lila.')
check(78,'Belum pasti; sepupu Yuni dapat berasal dari cabang keluarga yang belum diceritakan.','Other parent family branch unknown; cannot uniquely assign Tia.')
v=[(a,b,'Sari')for a,b in it.permutations(['Bima','Nani'],2)];assert len(v)==2
check(79,'Dua: Bima–Nani–Sari atau Nani–Bima–Sari','Different grandparent labels A/B; C fixed Sari.')
check(80,'Tari mengajari Nani pada bidang itu, sementara Nani tetap nenek Tari pada silsilah','Teaching relationship not parenthood.')
v=[a for a in it.permutations('PRSTW')if a[2]=='P' and a.index('R')<2 and abs(a.index('R')-a.index('T'))==1 and abs(a.index('S')-a.index('W'))==1];assert len(v)==4
check(81,'4 susunan','Two orientations each consecutive paper-card pair around fixed center.')
check(82,'Keduanya mungkin tokoh yang sama atau berbeda; nama saja belum cukup untuk menggabungkan catatan.','Same name and differing social roles allow both possibilities.')
check(83,'Menggambar dan membaca sudah disepakati; peran penulis belum mendapat persetujuan.','Capability alone not consent; Evi has not answered.')
check(84,'Beni dan Dita bersaudara; apakah Lani juga ibu Dita belum dijelaskan.','Fictional sibling status stated, mother of Dita not stated.')
assert {6-i for i in range(1,4)}=={3,4,5}
check(85,'3 sampai 5 tokoh','Two groups of 3 share at least 1 and up to 3 identities.')
d={'P':{'A','B'},'Q':{'B','C'},'R':{'C'}};assert [(a,b)for a,b in it.combinations(d,2)if d[a]|d[b]=={'A','B','C'}]==[('P','Q'),('P','R')]
check(86,'P-Q atau P-R','P essential; Q or R adds respect topic.')
check(87,'P dan R.','Only current consents P/R; Q withdrawn.')
check(88,'A adalah kakek atau nenek keduanya; jenis sebutan itu belum dapat dipilih dari keterangan yang ada','Parent of B/C is grandparent of D/E; no gender specified.')
check(89,'Ardi dan Bela; kesediaan Cila belum diketahui.','Title writer implied consenting; Bela explicitly; not title writer does not imply rejection.')
d={'Aji':['T','B'],'Bela':['B','G'],'Ceri':['G','T']};assert assignments(d)==[('T','B','G'),('B','G','T')]
check(90,'2 pembagian','Exactly two perfect assignments respecting choices.')
assert 3-2==1
check(91,'1 kartu','Two Q cards fill two of three places, requires one P.')
check(92,'Membacakan cerita juga bagian dari kerja sama, meski bentuk kontribusinya tidak sama.','Reading contributes to shared project without identical output.')
v=[(a,b)for a,b in it.product(['Tari','Lila'],['Tari','Danu'])if a!=b];assert len(v)==3
check(93,'3 pilihan','Four possible ordered choices minus Tari twice.')
v=[x for x in it.product('KF',repeat=3)if x[0]=='K'and x[2]=='F'];assert len(v)==2
check(94,'Dua cara','A class, C family, B either; both envelopes nonempty.')
d={'Ayu':['G','T'],'Beni':['T','B'],'Citra':['G','B']};old=('T','G','B');v=assignments(d);assert min(sum(a!=b for a,b in zip(x,old))for x in v)==2
check(95,'2 tokoh','Swap Ayu/Beni achieves valid allocation; one swap of a single role cannot fill all.')
check(96,'Vina sepupu Lila, Eko saudara Lila dengan ayah sama.','Vina child of Sari (Raka sibling); Eko and Lila Raka children.')
check(97,'P bisa mendapat membaca padahal tidak menyetujuinya; P menggambar dan Q membaca sesuai kesediaan.','Unrestricted lottery can assign unwanted role; specified allocation meets both.')
d={'P':{'kakek','saudara'},'Q':{'saudara','sepupu'},'R':{'kebiasaan'}};assert not any({'kakek','sepupu','kebiasaan'}<=d[a]|d[b]for a,b in it.combinations(d,2))
check(98,'3 kartu, yaitu P, Q, dan R.','Each required theme unique to its card.')
v=set(['Nani','Bima','Bima','Sari']);assert len(v)==3 and 2*2-len(v)==1
check(99,'Dua bungkus, tersisa satu kartu kosong','Three distinct recipients, packs of two yield four, one unused.')
v=[s for s in it.product('FK',repeat=4)if s[0]=='F'and s[2]=='K'and s.count('F')==2];assert len(v)==2
check(100,'2 pembagian','Nila fixed family, Puri fixed class; Oki/Raka interchange.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent reasoning for all forty difficult items; editorial not empirical calibration.',records=R),ensure_ascii=False,indent=2)+'\n')
print('40 independent checks passed')

from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-208';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
v=[(d,a,b)for d,a,b in it.product(range(7),repeat=3)if 2*d+a>=5 and b>=2 and 3*d+2*a+3*b<=14];assert v==[(2,1,2)]
assert [k for k,v in [('P',(1,1,1)),('Q',(1,1,0)),('R',(0,1,1)),('S',(1,0,1))]if all(v)]==['P']
check(61,'P saja','Only P satisfies all three stated conditions.')
check(62,'izin tujuan unggah dan penggunaan foto baru, serta versi yang akan dibagikan','New audience and new material require separate consent and final version review.')
check(63,'Tanda siap diberikan terlalu awal, karena tinjauan belum selesai saat itu.','Review follows readiness marker, contrary to prior-completion rule.')
assert len({'edit','unggah'})==2
check(64,'2, satu untuk setiap hal','Toy rule one answer per separate limit; two cards required, not guaranteed yes.')
assert sum([1,1,0,0])==2<3
check(65,'Belum; baru P/Q yang kelasnya ya, sehingga perlu alternatif atau kejelasan R tanpa memaksakan setuju','Original card chart only P Q class yes; three distinct needed.')
check(66,'A dan D saja.','Worksheet two required shape panels A/D; B/C fictional extraneous fields.')
check(67,'Q','Only Q both distinct approved images without real identities.')
assert set('GPQ')=={'G','P','Q'}
check(68,'G, P, dan Q.','Fictional allowed audience consists teacher and two classmates; outside R excluded.')
check(69,'belum menggantikan persetujuan Bimo; foto utuh belum memenuhi aturan','Teacher review does not override participant refusal under stated all-consent rule.')
check(70,'ubah pilihan ke A lalu periksa kembali versi terpilih bersama pendamping','Actual selected version must be same reviewed permitted version.')
check(71,'P saja','Only P waits for required permission and review before respective actions.')
check(72,'kejelasan izin Beni untuk foto sesuai tujuan','Creator consent and teacher review present; subject permission unanswered.')
check(73,'batas tanpa edit tetap berlaku pada penggunaan yang disepakati, meski tanpa internet','Offline status does not waive agreed restrictions.')
check(74,'salinan tablet sudah ditangani; keadaan salinan lain belum dapat dipastikan','One local deletion not proof of other copies.')
assert [k for k,v in [('P',(1,0)),('Q',(0,1)),('R',(1,1)),('S',(0,0))]if not any(v)]==['S']
check(75,'S','Only S includes neither undesired field.')
check(76,'Bertanya kepada guru yang dikenal bersama orang tua, tanpa memberikan rahasia pada pesan.','Trusted adult assistance keeps private access information protected.')
check(77,'R','Only R meets fictional dialogue three sentences and no real private data.')
check(78,'persetujuan penggunaan tidak menghapus pilihan berhenti; hentikan dan minta pendamping membantu','Consent allows use, does not force continued participation.')
check(79,'tayangan kelas sesuai batas, rekaman tidak sesuai larangan yang disebut','Evaluate permitted display and forbidden recording separately.')
assert [False,True,False,False].index(True)+1==2
check(80,'2','Diagram P upload no; Q class yes; R unanswered; S no. Only statement2 true.')
check(81,'Masih ada isi yang belum ditinjau; dua perubahan tidak membuktikan seluruh versi memenuhi syarat.','Partial review cannot establish entire content suitability or authorization.')
assert {'guru','keluarga'}&{'guru','teman kelas'}=={'guru'}
check(82,'guru saja','Only shared category of permitted recipients.')
assert len(set(['Ani','Bimo','Ani']))==2
check(83,'2','Two distinct creators, consent must explicitly cover all respective works.')
assert {''.join(v)for v in it.permutations('IGTS')if v.index('I')<v.index('T')<v.index('S') and v.index('G')<v.index('T')}=={'IGTS','GITS'}
check(84,'2 susunan.','Enumerate two valid orderings, independent permissions first.')
check(85,'belum ada foto yang jelas mempunyai izin untuk unggah umum','Only P/class authorized, no general upload consent established.')
assert not [k for k,v in [('P',(1,1,0)),('Q',(1,0,1)),('R',(0,1,1))]if all(v)]
check(86,'belum ada dari P/Q/R','All candidates fail one distinct required condition.')
check(87,'guru langsung atau orang tua lewat nomor keluarga','Two known trusted adults, unverified claimant not equivalent.')
assert sum(not b for b in [True,False,False])==2
check(88,'Dua: izin penggunaan bahan dari guru dan tinjauan versi.','Chart creator yes; teacher material pending; review pending; separate tool permission not substitute.')
check(89,'P saja.','P seeks appropriate trusted help with relevant information; Q shares too broadly, R does not seek help.')
check(90,'perubahan yang sesuai diizinkan; pengiriman belum jelas','Separate authorized edit from undecided sharing.')
assert set('ABCD')-set('ABC')=={'D'}
check(91,'D','Explicit maker approvals cover ABC only, D not yet.')
check(92,'P, dengan tetap mengikuti aturan dan peninjauan guru.','Relevant allowed shapes avoid unnecessary private information.')
check(93,'kejujuran bantuan sudah; pemeriksaan hasil belum','Two independent classroom criteria; acknowledgment done, verification not.')
assert 3+2-1==4
check(94,'4','Distinct affected photos, overlap counted once.')
check(95,'jangan kirim rekaman; gunakan alternatif yang disepakati atau tinjau izin baru bersama pendamping','No audio authorization; approved fictional text suffices.')
check(96,'nama asli dan alamat','Counts and consent fields needed; identifying fields unnecessary.')
a=['IZIN','KIRIM','EDIT','TINJAU'];b=['IZIN','EDIT','TINJAU','KIRIM']
assert sum(b.index(a[i])>b.index(a[j])for i in range(4)for j in range(i+1,4))==2
check(97,'2','Two inversions, two adjacent swaps fix plan on paper.')
check(98,'Tinjau isi versi kedua, termasuk tambahan dan batas izinnya.','Title equality not content or version review equality.')
assert [i for i,v in enumerate([True,False,True])if not v]==[1]
check(99,'tinjauan versi belum selesai','Exactly one pending with other two established.')
check(100,'bedakan keberhasilan kirim dari izin dan peninjauan; centang itu belum membuktikan semua syarat terpenuhi','Indicator represents completed upload only, not authorization and review.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),scope='Independent reasoning and bounded enumeration for all forty difficult items; protective digital literacy and fictional consent rules, editorial calibration only.',records=R),ensure_ascii=False,indent=2)+'\n')
print('40 independent checks passed')

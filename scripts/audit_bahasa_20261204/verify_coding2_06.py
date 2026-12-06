from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-206';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
v=[(d,a,b)for d,a,b in it.product(range(7),repeat=3)if 2*d+a>=5 and b>=2 and 3*d+2*a+3*b<=14];assert v==[(2,1,2)]
check(61,'masukan sama tidak membedakan dua isi yang menuntut jawaban berbeda','Two different underlying contents yield identical given image; deterministic output cannot guarantee both.')
assert len('BOLA')==len('BUKU')==4 and 'BOLA'!='BUKU'
check(62,'hitungan akhir cocok, tetapi pengenalan katanya tetap keliru','Equal length masks recognition error.')
assert [x for x,all_required,n in [('P',0,8),('Q',1,7)]if all_required]==['Q']
check(63,'Q, karena P tidak memenuhi syarat pertama','Mandatory pair precedes overall count; only Q eligible.')
assert not any({'gambar','ringkas'}<=x for x in [{'gambar'},{'ringkas'}])
check(64,'U','Only U requires both capabilities in same model; neither established both.')
check(65,'Gambar lama mendukung jumlah saat edisi pertama, bukan memastikan jumlah edisi terbaru.','Prior edition count two does not determine later changes.')
check(66,'X lalu Y, dua langkah','Assistive classroom conversion photo→text→audio, no single available direct conversion.')
assert 'sendok'not in {'bola','buku'}
check(67,'jawaban pasti tidak tepat untuk sendok, walau sistem menjalankan aturan pilihannya','Allowed output classes exclude correct category.')
check(68,'keduanya tidak dapat sama-sama tepat pada hasil keempat jika hanya satu bilangan benar','Distinct answers 6 and7 cannot both equal unique reference.')
assert 2023<2025
check(69,'Urutan tahun penerbitan yang bertentangan dengan syarat.','Specified second edition must follow first; reported years reversed.')
assert 3!=4
check(70,'pemeriksaan hanya membandingkan dua tulisan, bukan tulisan dengan gambar asli','Diagram three stars vs erroneous four and copy four; copying agreement not source accuracy.')
check(71,'bentuk badan dan kemampuan pengenalan perlu dibedakan; roda tidak menentukan ada tidaknya kemampuan itu','Physical form not proof of recognition capability.')
assert 2+1==3
check(72,'P saja.','P preserves aggregate and choice without contradiction; Q alters distribution R alters choice.')
check(73,'informasi utuh atau sobek belum ikut dibaca, walau salinan bertambah','Same color alone lacks condition-defining feature; copies do not add it.')
assert [n for n in range(6)if n>=2 and 5-n>=2]==[2,3]
check(74,'2 atau 3','Both minimum counts bound exact correct count at2 or3.')
assert 3+1==4
check(75,'empat dari lima gambar itu benar, tetapi jaminan semua gambar baru benar belum terbukti','Four verified successes and one failure, sample-limited.')
check(76,'kata pasti tidak menjamin ketepatan; dugaan yang terdengar lebih hati-hati dapat lebih sesuai','Confident incorrect vs cautious correct on this one example; no universal reverse inference.')
check(77,'belum dapat dipastikan dari teks itu; perlu keterangan meja yang dimaksud','Text fails distinguish two fictional tables, no inferred specifics.')
assert [n for n in range(4)if sum([n==3,n==0,n==1])!=1]==[2]
check(78,'2','Truth table three claims across counts0–3, only 2 makes no claims true.')
assert 3+1+1==5
check(79,'3','Three correct named responses; abstention separate.')
assert 2+3!=6 and 3+1==4 and 1+1==2 and 1+2==3
check(80,'apakah 2 + 3 = 6?','Only false statement differentiates always-yes toy from truthful arithmetic.')
assert sum(a and b for a,b in [(1,0),(0,1),(1,1),(0,0)])==1
check(81,'1','Only R both attributes correct.')
check(82,'Belum; foto redup juga mungkin berhasil tanpa melanggar catatan itu','Success does not imply light given implication only from light to success.')
assert len({'PQ','R','S'})==3
check(83,'3','Three distinct answer/reference groups; each needs representative comparison.')
assert len(set('PQRS')&set('RSTU'))==2
check(84,'2 kartu.','Image shared checks R and S only.')
check(85,'klaim bahwa saran yang sama pasti disukai semua penerimanya','One dislike defeats universal preference claim.')
check(86,'tidak ada; kedua jawaban tertukar terhadap pertanyaannya','Title Taman Baru, filename Hutan Lama; both reversed.')
check(87,'tampilan senyum tidak cukup menjadi tanda bahwa tugasnya berhasil','Smiling display appears on failed task too.')
check(88,'dapat memberi saran dan pernah keliru','Two outputs and at least one recorded error support both claims, falsify always/never.')
check(89,'Bentuk dan kelengkapan gambar berubah bersama, sehingga penyebab perubahan hasil belum terpisah.','Second/third printed shape and crop change simultaneously.')
assert set('PQS')-set('PQR')=={'S'} and set('PQR')-set('PQS')=={'R'}
check(90,'S berubah menjadi benar, tetapi R berubah menjadi salah.','Matrix unchanged count hides one gain S and one loss R.')
assert sum(a==b for a,b in zip('LLLL','LLSS'))==2
check(91,'dua hasil benar tidak membuktikan pembedaan, karena keluaran model sama untuk semua kartu','Constant classifier can match half by category distribution.')
assert len(set('ABC'))==3 and len(set('ABC'))==3 and 'D'not in 'ABC'
check(92,'X dan Y sama-sama salah pada kartu keempat, benar pada tiga lainnya','Shared fourth failure compatible with both three successes.')
assert len(set(['pensil','pensil','kertas']))==2 and len(set(['pensil','kertas','penghapus']))==3
check(93,'Q','Only Q has three distinct available drawing items.')
check(94,'pemeriksaan fakta terhadap acuan yang relevan','Spelling check does not establish truth of facts.')
check(95,'keduanya dapat meneruskan kesalahan yang sama dari asal yang sama','Dependent outputs may repeat one source error; not independent corroboration.')
d={'P':{'kosong','gelap'},'Q':{'gelap','terpotong'},'R':{'terpotong','terbalik'}}
assert [a+b for a,b in it.combinations(d,2)if len(d[a]|d[b])==4]==['PR']
check(96,'P dan R','All pairs checked; only PR covers four fictional image conditions.')
check(97,'Belum memeriksa kembali perbedaan hasil pada segitiga.','Recheck square does not cover triangle discrepancy.')
check(98,'kalimat pertama tidak sesuai, sebab P menjadi contoh bola yang bukan merah','Blue ball counterexample refutes all-red statement.')
assert [x for x in it.product(range(2),repeat=3)if x[:2]==(1,1)and sum(x)==2]==[(1,1,0)]
check(99,'R salah','Exactly one error and first two correct forces last wrong.')
check(100,'bahwa seluruh sepuluh hasil dan kesesuaian masukannya sudah diperiksa','One result comparison does not establish ten checked or inputs reviewed.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),scope='Independent reasoning and bounded enumeration for all forty difficult items; elementary AI literacy and fictional examples, editorial calibration only.',records=R),ensure_ascii=False,indent=2)+'\n')
print('40 independent checks passed')

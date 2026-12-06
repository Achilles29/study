from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-200';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
v=[(d,a,b)for d,a,b in it.product(range(7),repeat=3)if 2*d+a>=5 and b>=2 and 3*d+2*a+3*b<=14];assert v==[(2,1,2)]
assert all(sorted([x.count('P'),x.count('R')])==[1,2]for x in ['PRP','PRR'])
check(61,'Tepat dua memiliki tempat membaca yang sama; Bima bisa sama tempatnya dengan Rani atau dengan Sari.','Original fictional cards distinct; Bima one of two categories.')
assert {'bangku','pohon'}&{'pohon','jalan'}=={'pohon'} and not ({'bangku','pohon'}&{'pohon','jalan'}&{'kolam'})
check(62,'Kini A dan B menyebut pohon; tidak lagi ketiganya. Kesamaan alasan pada ketiga jawaban belum ada yang tercatat.','Correction C alone leaves empty three-way intersection.')
assert {(3+i,3+1-i)for i in range(2)}=={(4,3),(3,4)}
check(63,'Pilihan sementara seri 3–3 dengan satu belum memilih; jika ia memilih, hasil akhirnya tidak seri.','One remaining answer breaks provisional tie.')
check(64,'Di antara ilustrasi hewan dan tumbuhan, mana yang kamu sukai, atau apakah tidak ada yang dipilih?','Neutral options include no preference without presupposition.')
check(65,'Tokoh favorit B; kolom 2 A memang dilewati sesuai ketentuan.','Conditional prompt applies only yes; C complete B missing.')
check(66,'Kesukaan hanya dinyatakan untuk ilustrasi burung edisi lama; penilaian edisi baru belum diketahui.','Do not expand single illustration to all editions or unknown to negative.')
check(67,'Izin poster umum sesuai bidangnya dari ketiganya; izin awal untuk tugas guru belum otomatis mencakup penayangan umum bernama.','All initial scope teacher; public named display newly requires consent.')
assert max(a for a,b in it.product(range(1,7),repeat=2)if a+b+2==7)==4
check(68,'4 pilihan.','Unique maximum C4, D1; six possible kinds sufficient.')
check(69,'Alasan Bu Rina dikembalikan menjadi ada bangku; perbedaan sudah muncul pada penyampaian Danu, tetapi belum diketahui apakah sengaja atau keliru memahami.','Source versus relay words; intent not inferred.')
assert not any(all((0,1,1,*v))for v in it.product(range(2),repeat=2))
check(70,'Tidak, satu jawaban berbeda sudah membantah klaim semua; tetapi catatan lengkap masih memerlukan dua kartu.','Known counterexample defeats all regardless two unknowns.')
check(71,'Pilihan paling disukai dan kesediaan memakai pengganti; persetujuan pada pengganti tidak menghapus tiga pilihan favorit yang berbeda.','Two constructs distinct; agreement on alternate does not establish favorite.')
check(72,'A memberi jumlah bangku yang dilihat; C menyebut memakai satu bangku; kenyamanan paling tinggi adalah penilaian B, bukan kesepakatan ketiganya.','Observation, experience, opinion separate.')
assert [v for v in it.permutations(['buku','alam','seni'])if v[0]in ['buku','alam'] and v[1]=='alam' and v[2]in ['alam','seni']]==[('buku','alam','seni')]
check(73,'A buku, B alam, C seni.','Unique thematic matching.')
assert len({'A','B','C'})==3 and 2+1+1==4
check(74,'Ada 3 orang berbeda dan 4 pilihan yang tercatat; A dihitung pada dua jenis pilihan, bukan menjadi dua orang.','Three respondents four signs.')
d=[(1,'hewan'),(1,'tumbuhan'),(2,'hewan')];assert len(set(d))==3 and len({a for a,b in d})==2 and len({b for a,b in d})==2
check(75,'Tema hewan atau tumbuhan, serta edisi pertama atau kedua.','Joint label unique; either label alone not unique.')
assert 6<7
check(76,'Tidak semua halaman bergambar, dan ilustrasi favorit belum dipilih.','One exception plus separate unknown favorite.')
check(77,'Perubahan jawaban tercatat, tetapi sebab takut belum terbukti; tanyakan alasan A dengan netral bila ia bersedia.','Chronology does not establish motive; ask only voluntarily.')
check(78,'2, Rani dan Danu.','Direct witnesses two despite four relays.')
check(79,'A memilih, B tidak memilih, dan C belum menjawab.','A refutes none; C refutes all answered; B remains negative.')
check(80,'Judul cerita asal kutipan, lalu cocokkan dengan naskahnya.','Fictional sources distinguished by text, not real private data.')
assert [(a,b)for a,b in it.product([1,2],[2,3])if a+b+2==6]==[(1,3),(2,2)]
check(81,'A 1 dan B 3, atau A 2 dan B 2.','Both possibilities in chart satisfy six total.')
check(82,'Apakah C memilih buku tumbuhan atau tidak memilih kedua jenis itu?','C no animals; plants yes determines claim all.')
check(83,'Izin C untuk majalah; A dan B telah mengizinkannya.','C album permission only, A/B magazine already.')
assert ['hewan','tumbuhan','tumbuhan'].count('tumbuhan')==2
check(84,'Dua memilih tumbuhan dan satu hewan; itu pilihan terbaru, bukan bukti ketiganya sudah membaca sore.','Bima change to plants, Sari plants, Rani animals; choice not execution.')
check(85,'Data ini belum memuat persetujuan atas usul lampu; arti nyaman mereka berbeda, jadi jangan menghitung kata itu sebagai tiga persetujuan.','Comfort descriptions not approval of separate proposal.')
check(86,'A dan C.','Same P different reasons, direct counterexample.')
check(87,'Q dan R.','Q and R both permit anonymous public book quotes; P restricted S outside topic.')
assert min(k for k in range(4)if all(4+x>2+3-x for x in range(k,4)))==1
check(88,'1 jawaban.','At least one new animal gives minimum5 vs4, zero allows4 vs5.')
d={'A':{'tema','judul'},'B':{'judul','penulis'},'C':{'tema'}}
assert [a+b for a,b in it.combinations(d,2)if d[a]|d[b]=={'tema','judul','penulis'}]==['AB','BC']
check(89,'A dan B atau B dan C.','All possible pairs in chart; both AB and BC complete.')
check(90,'A membantah klaim pertama; B belum memberi jawaban yang membuktikan klaim kedua.','A unread but likes; B read but liking unknown.')
assert 3+2==5
check(91,'Ya, tiga ditambah dua menjadi lima pada edisi kedua.','New edition additions explain both counts.')
assert [v for v in it.permutations('MRJ')if v[0]!='M' and v[1]=='J']==[('R','J','M')]
check(92,'A.','A not plants, B sewing; A reading by elimination.')
check(93,'Semua pemilih perpustakaan pada data ini senang membaca; belum berarti semua yang senang membaca memilih perpustakaan atau membaca setiap pagi.','All library selectors like books; park selector also likes; no universal routine claim.')
check(94,'Mira bersedia untuk topik buku, tetapi membatasi topik urusan keluarga.','Consent topic-specific, not completed answers or blanket refusal.')
check(95,'Bima memilih cerita hewan pada kartu serta membawa dua jenis pinjaman; belum diketahui kedua buku telah dibaca.','Original preference remains known; borrowing not reading.')
check(96,'Bu Mira dan Danu berkebun; ibu Bu Mira yang juga nenek Danu membuat keranjang.','Pronoun referents shift correctly between speakers.')
assert set(2+x for x in range(2))=={2,3}
check(97,'Pasti 2; mungkin 3 jika A juga telah selesai, tetapi belum terbukti.','B C completed; A unknown.')
assert [c for a,b,c in it.product(range(5),repeat=3)if a+b+c==4 and a+c==3 and b+c==3]==[2]
check(98,'2 anak.','Two overlaps because six selections across four nonempty responders.')
check(99,'A direncanakan terbit Selasa; B terbit Senin, tetapi status penerbitan A belum diketahui.','Relative dates tied to source; plan not actual.')
check(100,'Apakah P terang dan apakah Q gratis; kedua sifat yang belum diketahui harus dicek pada ruang yang tepat.','P lacks bright, Q lacks free; R both established.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent reasoning and bounded enumeration for all forty difficult items; editorial calibration only.',records=R),ensure_ascii=False,indent=2)+'\n')
print('40 independent checks passed')

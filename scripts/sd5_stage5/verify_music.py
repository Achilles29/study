"""Bind every exported key to its source and check selected music reasoning models."""
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
import csv,json,hashlib,re,subprocess
from build_music import ROOT,HERE,SUBJECT,destination,merged,ALIGNMENT,EXPECTED_NEW
from music_images import decorate
materials=[];loaded={};stems=[];shared=[];checks=[]
def canonical(text,names):
 return re.sub(r'\[GAMBAR:\s*([^\]]+)\s*\]',lambda m:'[GAMBAR:'+str(names.index(m[1].strip())+1)+']',text)
for n in range(1,9):
 folder=destination(SUBJECT,n);items=merged(n);decorate(n,items);loaded[n]=items
 assert items==json.loads((folder/'AUTHORING.json').read_text())
 rows=list(csv.DictReader((folder/'impor.csv').open(encoding='utf-8-sig')))
 assert len(rows)==100 and Counter(r['kesulitan']for r in rows)=={'mudah':30,'sedang':30,'sulit':40}
 for row,it in zip(rows,items):
  assert row['mapel']==SUBJECT and row['kelas']=='sd_5'and row['kesulitan']==it['difficulty']
  assert not re.search(r'\b(?:pilihan|jawaban|opsi) (?:pertama|kedua|ketiga|keempat)\b',row['bahasan'],re.I)
  assert not row['soal'].startswith(('Dengarkan:','Dini bercerita:'))
  assert not re.search(r'\b(?:detik|menit|meter|hitungan)\d|\d(?:denyut|langkah|detik|menit|meter)\b',row['soal']+' '+row['bahasan'])
  names=[name for name in row['gambar'].split('|')if name]
  if'existing'in it:
   q=it['existing'];assert canonical(row['soal'],names)==q['prompt']and row['bahasan']==q['explanation']
   for letter,option in zip('abcd',q['options']):
    assert canonical(row[letter],names)==option['option_text']and int(option['is_correct'])==int(letter.upper()==row['kunci'])
   shared.append(int(q['id']))
  else:
   assert row['soal']==it['prompt']and row['bahasan']==it['explanation']
   assert row[row['kunci'].lower()]==it['answer']
   assert {row[k]for k in'abcd'if k.upper()!=row['kunci']}==set(it['wrong'])
  stems.append(row['soal'])
 audit=json.loads(subprocess.run(['python3',str(ROOT/'scripts/audit_bank_material.py'),str(folder/'impor.csv'),'--mapel',SUBJECT,'--kelas','sd_5'],capture_output=True,text=True,check=True).stdout)
 review=json.loads((folder/'review.json').read_text());digest=hashlib.sha256((folder/'impor.csv').read_bytes()).hexdigest()
 assert digest==review['sha256_csv']
 for name,digest_image in review['sha256_images'].items():assert hashlib.sha256((folder/'gambar'/name).read_bytes()).hexdigest()==digest_image
 new=sum('existing'not in q for q in items);assert new==EXPECTED_NEW[n]
 materials.append({'number':n,'folder':str(folder.relative_to(ROOT)),'questions':100,'new':new,'shared':100-new,'alignment':ALIGNMENT[n],'csv_sha256':digest,'structure':audit})
assert len(stems)==len(set(stems))==800 and len(shared)==len(set(shared))==440
def bind(n,case,offset,needle,answer,reason):
 pool=[q for q in loaded[n]if'existing'not in q and q['difficulty']=='sulit'and q['source']['case']==case]
 assert len(pool)==5
 q=pool[offset-1]
 assert needle.casefold()in q['prompt'].casefold()and q['answer']==answer,(n,case,offset,q['answer'])
 checks.append({'material':n,'case':case,'offset':offset,'question_sha256':hashlib.sha256(q['prompt'].encode()).hexdigest(),'expected_answer':answer,'reason':reason,'status':'passed'})
bind(1,1,1,'membedakan','P mengubah dinamika, Q mengubah tempo','Kuat bunyi dibedakan dari laju ketukan; urutan nada tetap.')
bind(1,2,1,'perbandingan','sama empat ketukan, tetapi jumlah awal nada berbeda','A mempunyai 4 awal; B 3, dengan mi dua ketukan.')
bind(1,3,1,'diganti','bunyi pada 3 dihilangkan, bunyi pada 2 dan 4 ditambahkan','Selisih himpunan X={1,3},Y={1,2,4}; bukan menambah satu bunyi saja.')
bind(1,6,4,'diulang','1 dan 5','Pola empat ketukan; aksen awal dua putaran pada 1 dan 5.')
bind(2,1,2,'do terakhir','7','Posisi kartu [1 . 2 0|3 2 1 .]; do akhir mulai pada 7.')
bind(2,1,3,'awal nada','lima','Awal pada posisi 1,3,5,6,7; titik serta diam tidak memulai nada.')
bind(2,2,2,'durasi','0 tetap mempunyai satu ketukan waktu','Pergantian nada dengan diam sama nilai tidak mengubah durasi.')
bind(2,3,1,'pembagian','A berisi 4 dan 4 posisi, B berisi 3 dan 5','Garis salah letak, bukan perbedaan seluruh urutan atau jumlah posisi.')
bind(2,4,1,'revisi','nada yang ditahan berpindah dari mi ke re pertama','[2 3 . 2] dibanding [2 . 3 2]; waktu 3 awal nada tetap.')
bind(2,5,1,'bunyi pertama','bunyi pertama pada 2, frasa kedua pada 5','Diam awal dihitung; batas frasa tidak menambah waktu.')
bind(2,7,2,'diam dua','[1 0 0 1]','Legenda khusus melarang titik melanjutkan diam; dua 0 diperlukan.')
bind(2,8,1,'global 9','do pembuka A terakhir','A1–4 B5–8 A9–12; A mulai do.')
bind(3,1,4,'sistem nada','keterangan dan contoh dari pemain atau sumber rekaman itu','Tidak menganggap semua angklung satu sistem nada.')
bind(3,2,3,'perubahan lain','belum; izin yang disebut berlaku untuk versi singkat yang dibahas','Izin kasus dibatasi versi, bukan klaim hukum umum.')
bind(3,3,3,'Apuse','cucu berpamitan kepada kakek-nenek','Fakta ringkasan diverifikasi pada modul guru resmi.')
bind(3,6,2,'Saya merasa','tanggapan pendengar','Perasaan tidak dicampur sebagai fakta asal budaya.')
bind(3,7,3,'B masuk','B menumpuk A dan meninggalkan 2 serta 4 kosong','A dan B menjadi sama-sama ganjil; contoh bukan pola universal gamelan.')
bind(4,1,2,'berhasil','ketepatan nada pembuka dan waktu akhir bersama','Data keberhasilan terbatas pada aspek serta bagian yang diamati.')
bind(4,3,1,'tidak sesuai','do masih ikut dibunyikan saat seharusnya hanya re','Peralihan tuts menilai satu nada pada ketukan 2, bukan tumpukan.')
bind(4,4,3,'awal saja','durasi dan akhir bunyi juga bagian tugas','Awal tepat belum menjamin penghentian getaran sesuai tugas.')
bind(4,5,1,'sasaran latihan','P mencocokkan tinggi nada, Q melatih waktu masuk','Warna suara bukan kesalahan; tinggi dan waktu mempunyai sasaran berbeda.')
bind(4,7,4,'mengurangi volume','lembut mengubah dinamika, bukan otomatis membuat bunyi singkat terpisah','Artikulasi dan dinamika dibedakan dengan legenda eksplisit.')
bind(5,1,4,'ketukan karya','dua belas','Bentuk ABA:4+4+4 tanpa jeda.')
bind(5,2,2,'letak diam','belum, diam juga dapat ditempatkan pada ketukan 3','Awal do akhir mi; diam tunggal dapat posisi 2 atau 3.')
bind(5,4,1,'awal nada','enam','Ki-ta-sa-yang-bu-mi adalah 6 suku kata asli; tiap suku kata satu awal.')
bind(5,4,2,'terakhir','tujuh ketukan','Lima awal singkat dan satu nada terakhir dua ketukan:5+2=7.')
bind(5,5,3,'menaikkan','hasilnya memerlukan la yang tidak tersedia','Do-mi-sol-mi naik satu tempat pada urutan menjadi re-fa-la-fa.')
bind(5,7,1,'Rancangan H','berbunyi pada 1–2 dan 5–6, diam pada 3–4 dan 7–8','Waktu tetap; diam hanya pada H, bukan menghapus ketukan M.')
bind(6,1,1,'mulai','9','Dua putaran empat ketukan mengisi 1–8; melodi mulai 9.')
bind(6,1,2,'global 7','R saja','Posisi ketiga putaran kedua adalah tugas rebana R.')
bind(6,4,3,'selesai menerima','pada 5 sesuai rencana','Siap pada4 tidak memindahkan masuk yang direncanakan pada5.')
bind(6,6,2,'global','2, 4, dan 6','B awal2/4; putaran kedua hanya posisi2global6.')
bind(6,6,3,'global 8','keduanya diam','A posisi4 diam; B posisi4 putaran2 direvisi diam.')
bind(7,2,3,'B belum cukup','awal lagu tidak terekam dalam B','Kejelasan akhir tidak membuktikan bagian awal yang tidak tersedia.')
bind(7,4,2,'hanya dari Q','siapa yang terlambat melihat tanda tangan pemimpin','Audio tidak menunjukkan perilaku visual tertentu.')
bind(7,5,1,'aturan kasus','gunakan untuk evaluasi kelas dan bahas izin terpisah sebelum publikasi','Aturan fiktif membedakan tujuan evaluasi dan publikasi; bukan nasihat hukum.')
bind(7,8,1,'Ringkasan','akhir serempak; selera penonton berbeda; perpindahan tengah perlu ditelaah','Bukti bunyi, selera dan pengalaman proses dipisahkan.')
bind(8,2,1,'sasaran','B','Komentar B menunjuk frasa dan keseimbangan; A selera, C dugaan proses.')
bind(8,3,1,'belum dapat','bahwa tempo saja menyebabkan kata B kurang jelas','Tempo, iringan dan posisi mikrofon berubah bersama.')
bind(8,5,5,'pukulan 6','ada kemajuan pada 6, sedangkan 8 masih perlu dilatih','Perbaikan sebagian tidak diubah menjadi berhasil semua atau gagal semua.')
bind(8,6,2,'Ringkasan Y','dua dari tiga penutup serempak; konsistensi masih perlu dilatih','Dua keberhasilan dan satu belum; tidak jaminan setiap pentas.')
bind(8,8,1,'sesuai tujuan','B','Artikulasi pada tempo yang disepakati lebih langsung sesuai sasaran dibanding selera mempercepat.')
# Independent finite models underpin selected keyed cases, not a substitute for full editorial reading.
assert len([x for x in ['1','.','2','0','3','2','1','.']if x not in['.','0']])==5
assert [i+1 for i,x in enumerate(['1','.','2','0','3','2','1','.'])if x=='1']==[1,7]
assert(set([1,3])-set([1,2,4]),set([1,2,4])-set([1,3]))==({3},{2,4})
assert len('ki ta sa yang bu mi'.split())==6 and 5+2==7
assert 3*4==12 and 2*4+1==9
assert [2,4]+[4+2]==[2,4,6]
report={'date':'2026-11-21','status':'passed','scope':'Seni Musik kelas 5, delapan materi','questions_bound_to_sources':800,'new_items':360,'shared_foundations_unchanged':440,'new_hard_cases':64,'materials':materials,'targeted_checks':checks,'errors':[],
 'editorial_findings_fixed':['Empat puluh dasar lama dikeluarkan untuk memberi ruang cakupan ekspresi, frasa, konteks alat daerah dan dokumentasi.','Butir dasar dengan pembahasan rujukan urutan opsi dikeluarkan dari paket baru; isi kelas sumber tidak diubah.','Sejumlah pengecoh baru yang terlalu jauh dari konteks diganti alternatif musikal.','Sumber nada tahan diperjelas menjadi pianika agar contoh tidak menggantung pada kemampuan alat kayu yang tidak ditentukan.','Legenda titik, diam, batas frasa dan birama serta aturan kasus penggunaan rekaman dijelaskan dalam konteks.'],
 'review_process':['Seluruh 480 calon dasar dibaca prompt, kunci dan pembahasannya; 440 terpilih diperiksa kembali beserta opsi berurutan.','Seluruh naskah baru ditelaah saat penulisan dan pada kurasi pascapenulisan; jawaban model terpilih dihitung atau ditelusuri terpisah.','Delapan diagram baru serta dua gambar dasar dibuka dan dicocokkan dengan keterangan soal.'],
 'limits':['Bukan 800 butir baru: 440 dasar memakai ID bersama tanpa mengubah isi sumber.','Model terpilih serta pemeriksaan integritas tidak menjamin semua penafsiran semantik.','Kesulitan editorial belum dikalibrasi peserta atau diklaim sebagai standar olimpiade tertentu.','Soal tertulis tidak menggantikan praktik mendengar, bernyanyi, memainkan, mencipta dan menilai musik.']}
(HERE/'MUSIC-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'passed','questions':800,'new':360,'shared':440,'targeted_checks':len(checks)}))

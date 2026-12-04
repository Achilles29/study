"""Bind every exported key to its source and check selected dance reasoning models."""
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
import csv,json,hashlib,re,subprocess
from build_dance import ROOT,HERE,SUBJECT,destination,merged,ALIGNMENT,EXPECTED_NEW
from dance_images import decorate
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
assert len(stems)==len(set(stems))==800 and len(shared)==len(set(shared))==360
assert not any('existing'in q for q in loaded[3]+loaded[6])
for n in range(1,9):
 for q in loaded[n]:
  if'existing'not in q:
   assert q['source']['subject']=='seni-tari'and q['source']['grade']=='sd_5'
   assert not re.search(r'\b(?:soal sebelumnya|model tadi|pigmen|pianika|KPK|FPB)\b',q['prompt']+' '+q['explanation'],re.I),(n,q['prompt'])
def bind(n,case,offset,needle,answer,reason):
 pool=[q for q in loaded[n]if'existing'not in q and q['difficulty']=='sulit'and q['source']['case']==case]
 assert len(pool)==5
 q=pool[offset-1];assert needle.casefold()in q['prompt'].casefold()and q['answer']==answer,(n,case,offset,q['answer'])
 checks.append({'material':n,'case':case,'offset':offset,'question_sha256':hashlib.sha256(q['prompt'].encode()).hexdigest(),'expected_answer':answer,'reason':reason,'status':'passed'})
bind(1,1,1,'memenuhi revisi','rentangan lebih lebar, tetap ringan dan mengalir dalam empat hitungan sama','Hanya ruang berubah; kualitas serta waktu tetap.')
bind(1,2,3,'Foto hanya','foto membuktikan seluruh alur pencarian dan pertemuan','Satu pose tidak mencakup urutan cerita.')
bind(1,3,2,'ruang saja','tenaga juga berbeda','Dua unsur berubah bersama; sebab ruang saja belum terpisah.')
bind(1,5,1,'catatan','level tubuh naik, tetapi jangkauan tangan justru mengecil','Arah perubahan dua aspek ruang tidak disamakan.')
bind(1,6,2,'gerak terakhir','bagian berbagi menjadi menyimpan menurut kode karya','Makna rekaan dibatasi karya, bukan semua tradisi.')
bind(2,1,2,'durasi','bagian yang dipilih memang lebih sedikit','Pemilihan1,2,5 dibanding5bagian tidak membuktikan kemampuan.')
bind(2,2,4,'semua tari Aceh','keterangan satu tari diperluas ke semua tari wilayah itu','SamanGayoAceh bukan semua tari wilayah.')
bind(2,3,1,'ketiga informasi','sumber budaya Minangkabau; lokasi foto Bandung; properti kelas disesuaikan','Asal, lokasi foto dan penyesuaian dibedakan.')
bind(2,6,2,'appalak','telapak menghadap atas','Dikonfirmasi pada buku dokumentasi Pakarena Salonreng, konteks halaman25.')
bind(2,7,1,'Kesimpulan','kemiripan bentuk belum memastikan makna B sama dengan A','Makna memerlukan konteks sumberB.')
bind(3,1,1,'Pilihan','Q dengan versi gerak kecil yang disetujui','Qkering sesuai versi kecil, Pluas tetapi basah.')
bind(3,2,1,'Revisi','B melintas pada 5, A tetap pada 3','Waktu penggunaanT terpisah menurutmodel, bukan jaminanseluruhruang.')
bind(3,2,3,'menunggu','T tetap ditempati B ketika A melintas pada 3','Rentang tunggu2–5 mencakup3.')
bind(3,3,1,'Sela','satu petak','3−(1+1)=1; model rekaan bukan norma jarakaman.')
bind(3,3,2,'diperpanjang','tepat pada batas','Jangkauan1+2=3 sama jarakpusat3.')
bind(3,3,3,'maju dua','ujung melewati batas satu petak','Jarakpusatbaru1, jangkauan2, lewat1.')
bind(3,4,1,'Pembagian','A memakai P, B memakai Q, lalu uji hubungan levelnya','Penyesuaian individual tidak menghapus peran.')
bind(4,1,1,'sama-sama bergerak','3–5','A1–5∩B3–7=3–5; baru, berbeda dari dasar1–4∩3–6.')
bind(4,1,2,'menahan pose','8–10','PoseA6–10∩B{1,2,8,9,10}=8–10.')
bind(4,2,1,'Penekanan','1, 5, 9','Awal tiga kelompok4hitungan, bukan akhir4,8,12.')
bind(4,5,1,'Masalah','kesamaan waktu dua isyarat','Makna sama belum cukup bila visualterlambat.')
bind(4,6,1,'mulai','7','A1–4 pose5–6 Bmulai7.')
bind(4,6,2,'sampai akhir','7–10','Empathitunganmulai7 mengisi7,8,9,10.')
bind(4,6,5,'satu hitungan','6','A1–4 pose5 laluB6.')
bind(5,1,1,'Denah akhir','dua tanda depan dan empat tanda pendukung','Enamanggota dibagi2+4, tiaporangsatu tempat.')
bind(5,2,3,'kiri tubuh','kanan pengamat','Berhadapan tanpa cermin, acuankiritubuh berlawanan.')
bind(5,4,1,'rentang','4–9','Motif6hitungan; Qmulai3 sesudahP1 yaitu4, berakhir9.')
bind(5,4,2,'sama-sama','4–6','P1–6∩Q4–9=4–6.')
bind(5,5,1,'durasi','A–B–A, empat belas hitungan','4+6+4=14.')
bind(5,5,2,'global 11','A terakhir','Aawal1–4 B5–10 Akembali11.')
bind(5,6,1,'Posisi akhir','A4','C2→A2→A4, belakang2baris kanan2kolom menurutpenonton.')
bind(6,1,4,'versi akhir','ketiga kebutuhan tercapai pada kostum yang sama saat diuji','CapaianterpisahP/Q bukan bukti gabunganakhir.')
bind(6,2,2,'siap menerima','5','Siappada4 tidakmemindahkan awalB5.')
bind(6,3,1,'Sela','satu petak','5−(1+1)−(1+1)=1.')
bind(6,3,2,'diperpanjang','kedua ujung tepat bertemu pada model','JangkauanA3+B2=5, bukan deklarasiaman.')
bind(6,3,4,'menjauh','tiga petak','Jarakpusat7−2−2=3.')
bind(6,7,1,'batas simpulan','pengaruh bahan dan potongan belum dipisahkan','Dua unsur revisi bersama, bukan sebab tunggal.')
bind(7,2,2,'awal masuk','5','Persiapan1–4 awalbagian5.')
bind(7,3,1,'muat','tidak, kebutuhan menjadi tujuh menit','Awal1+4+1=6, tambahpengantar1 menjaditotal7.')
bind(7,3,4,'09.10','09.15','Tari4+keluar1=5menit.')
bind(7,5,2,'berhenti','ikuti prosedur berhenti dan tunggu arahan','Tanda keselamatan berbeda dari pemulihanlupagerak.')
bind(7,8,2,'satu hitungan','dua hitungan pose','Pose3 sudah1, sisa2.')
bind(8,1,1,'Perbandingan','jumlah keberhasilan sama, tetapi aspek yang berubah berbeda','P4+2=6,Q3+3=6; hadapturun1,perpindahannaik1.')
bind(8,1,2,'untuk Q','arah hadap yang belum sesuai sambil menjaga kendali perpindahan','Qhad3/4 transisi3/3 sasaranlangsunghadap.')
bind(8,2,1,'Penilaian','pose itu sesuai rancangan yang diperiksa','Pose5–6 dan masuk7 sesuai bukti, bukan lupagerak.')
bind(8,6,1,'Langkah pertama','cocokkan saran dengan versi dan lihat pelaksanaan versi 2','Saranversi1 tidakotomatis untukversi2.')
bind(8,8,3,'respons saja','jangkauan tetap, bandingkan dua waktu respons pada bagian sama','Jagaunsurlain untukmengujiwaktu secara terarah.')
# Independent finite models of key movement/time cases.
assert set(range(1,6))&set(range(3,8))=={3,4,5}
assert set(range(6,11))&({1,2}|set(range(8,11)))=={8,9,10}
assert set(range(1,7))&set(range(4,10))=={4,5,6}
assert 3-1-1==1 and 3-(1+2)==0 and 1-(1+1)==-1
assert 5-(1+1)-(1+1)==1 and 7-2-2==3
assert 4+2==3+3==6 and 1+4+1+1==7 and 4+6+4==14
report={'date':'2026-11-22','status':'passed','scope':'Seni Tari kelas 5, delapan materi','questions_bound_to_sources':800,'new_items':440,'shared_foundations_unchanged':360,'new_hard_cases':64,'materials':materials,'targeted_checks':checks,'errors':[],
 'editorial_findings_fixed':['Teknik gerak aman dan properti/kostum ditulis baru seluruhnya agar cakupan sesuai.','Satu soal dasar properti yang semula menyebut model tadi dilengkapi seluruh datanya agar mandiri.','Rentang waktu, motif bergiliran, dan rute baru dibedakan dari model dasar sumber untuk menghindari pengulangan butir.','Acuan penonton, arah tubuh versus perjalanan, serta ruang pusat versus sapuan dijelaskan.','Model titik dan petak dibatasi sebagai skema penalaran, bukan jaminan keselamatan atau ukuran universal.'],
 'review_process':['Seluruh 360 dasar terpilih dibaca prompt dan kuncinya; isi, pembahasan, opsi berurutan, versi serta media dibandingkan dengan bank awal.','Naskah 440 baru diperiksa saat penulisan dan kurasi pascapenulisan; rentang, arah, jangkauan, jumlah serta batas simpulan terpilih dihitung atau ditelusuri terpisah.','Delapan gambar baru dan empat gambar dasar berbeda dibuka; total 18 referensi gambar dicocokkan dengan konteks.'],
 'limits':['Paket bukan 800 butir baru: 360 dasar memakai ID bersama dengan isi tetap.','Model terpilih dan integritas tidak menjamin semua penafsiran semantik atau pengujian seluruh antarmuka.','Kesulitan editorial belum dikalibrasi peserta atau disamakan dengan standar lomba tertentu.','Soal tertulis tidak menggantikan praktik menari, pendampingan, refleksi dan penilaian proses.']}
(HERE/'DANCE-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'passed','questions':800,'new':440,'shared':360,'targeted_checks':len(checks)}))

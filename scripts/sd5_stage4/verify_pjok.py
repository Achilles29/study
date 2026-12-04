"""Bind every exported key to its source and check selected PJOK reasoning models."""
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
import csv,json,hashlib,re,subprocess
from build_pjok import ROOT,HERE,SUBJECT,destination,merged,ALIGNMENT,EXPECTED_NEW
from pjok_images import decorate
materials=[];loaded={};stems=[];shared=[];checks=[]
def canonical(text,names):
 return re.sub(r'\[GAMBAR:\s*([^\]]+)\s*\]',lambda m:'[GAMBAR:'+str(names.index(m[1].strip())+1)+']',text)
for n in range(1,9):
 folder=destination(SUBJECT,n);items=merged(n);decorate(n,items);loaded[n]=items
 assert items==json.loads((folder/'AUTHORING.json').read_text())
 rows=list(csv.DictReader((folder/'impor.csv').open(encoding='utf-8-sig')))
 assert len(rows)==100 and Counter(r['kesulitan']for r in rows)=={'mudah':30,'sedang':30,'sulit':40}
 for row,it in zip(rows,items):
  assert row['mapel']=='penjaskes'and row['kelas']=='sd_5'and row['kesulitan']==it['difficulty']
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
 audit=json.loads(subprocess.run(['python3',str(ROOT/'scripts/audit_bank_material.py'),str(folder/'impor.csv'),'--mapel','penjaskes','--kelas','sd_5'],capture_output=True,text=True,check=True).stdout)
 review=json.loads((folder/'review.json').read_text());digest=hashlib.sha256((folder/'impor.csv').read_bytes()).hexdigest()
 assert digest==review['sha256_csv']
 for name,digest_image in review['sha256_images'].items():assert hashlib.sha256((folder/'gambar'/name).read_bytes()).hexdigest()==digest_image
 new=sum('existing'not in q for q in items);assert new==EXPECTED_NEW[n]
 materials.append({'number':n,'folder':str(folder.relative_to(ROOT)),'questions':100,'new':new,'shared':100-new,'alignment':ALIGNMENT[n],'csv_sha256':digest,'structure':audit})
assert len(stems)==len(set(stems))==800 and len(shared)==len(set(shared))==339
assert not any('existing'in q for q in loaded[1]+loaded[4])
assert not any(q['source'].get('number')==8 for q in loaded[2]if'existing'in q)
def bind(n,case,offset,needle,prefix,reason):
 pool=[q for q in loaded[n]if'existing'not in q and q['difficulty']=='sulit'and q['source']['case']==case]
 assert len(pool)==5
 q=pool[offset-1]
 assert needle.casefold()in q['prompt'].casefold()and q['answer'].startswith(prefix),(n,case,offset,q['answer'])
 checks.append({'material':n,'case':case,'offset':offset,'question_sha256':hashlib.sha256(q['prompt'].encode()).hexdigest(),'expected_answer':q['answer'],'reason':reason,'status':'passed'})
bind(1,1,1,'Pilihan pertama','mengumpan ke B','B memenuhi kesiapan, jangkauan dan jalur; konteks melarang lari membawa bola.')
bind(1,4,1,'Langkah','mencari umpan','A–B–A baru dua penerima berbeda.')
bind(1,4,3,'Sesudah C','menguasai bola di zona akhir','C dinyatakan masih di luar zona akhir; penerima berbeda bukan satu-satunya syarat.')
bind(1,5,1,'Masalah utama','tugas penjagaan ruang','Kasus menetapkan penjagaan ruang; pengamatan mengikuti tugas tersebut.')
bind(2,1,1,'Fokus koreksi','menyelaraskan arah','Temuan terkait arah kaki tumpu/bidang sentuh, bukan kekurangan jangkauan.')
bind(2,2,5,'menyentuh','bola masih dapat lepas','Kontak sesaat tidak sama dengan bola dikuasai.')
bind(2,6,4,'Keberhasilan','bola mengikuti lintasan','Tugas mencakup pantulan yang diminta dan penguasaan penerima.')
bind(3,3,4,'teman masuk','menahan ayunan','Area aman dan aba-aba merupakan syarat sebelum mengayun.')
bind(3,5,1,'Keputusan','menguasai bola','Aturan kasti modifikasi dalam kasus melarang sasaran tubuh pelari.')
bind(3,6,1,'Koreksi utama','menyelaraskan arah','Jarak sudah cukup; arah merupakan komponen yang belum sesuai.')
bind(4,2,2,'waktu cepat','pelaksanaan tidak mengikuti','Mendahului aba-aba tidak sepadan dengan syarat mulai yang benar.')
bind(4,3,3,'di luar area','penguasaan berhasil','Penguasaan penanda dan syarat lokasi penyerahan dibedakan.')
bind(4,5,2,'semua jenis lompat','teknik yang sesuai','Tugas dua kaki tidak dijadikan aturan universal semua jenis lompat.')
bind(4,7,1,'Hasil terbaik','3,0 m','Maksimum dari percobaan sah 2,8 dan 3,0 adalah 3,0; 3,1 tidak memenuhi syarat.')
assert max(F(28,10),F(30,10))==3
bind(5,1,3,'belum dapat disimpulkan','semua rangkaian','Hasil satu tugas statis tidak menentukan bentuk tumpuan seluruh rangkaian.')
bind(5,6,1,'sesuai kriteria','Q,','Kriteria kendali dan ketepatan, bukan kecepatan tertinggi.')
bind(5,8,1,'Masalah utama','dua peserta','Area belum kosong saat peserta berikut masuk.')
bind(6,1,1,'kelima','langkah kanan','Pola empat hitungan diulang; hitungan 5 sama dengan langkah 1.')
bind(6,1,2,'kedelapan','kanan','Hitungan 8 sama dengan rapatkan kaki kanan pada tahap 4.')
bind(6,2,1,'koordinasi','waktu tepukan','Tepukan 2/4/6/8 bergeser menjadi 3/5/7/1 berikutnya; kaki sudah sesuai.')
bind(6,3,3,'Durasi','lebih singkat','Jumlah ketukan tetap; tempo lebih cepat memperpendek waktu pola.')
bind(6,4,4,'seluruh kelompok','belum, serempak','Keserempakan belum membuktikan kesesuaian batas pola.')
bind(6,5,1,'berlawanan','kanan tubuh','Kanan tubuh orang yang berhadapan dapat berlawanan arah ruang.')
bind(7,1,1,'per menit','P 72 dan Q 48','24×60/20=72; 24×60/30=48, tanpa diagnosis.')
assert(24*60//20,24*60//30)==(72,48)
bind(7,2,1,'sama pada kedua','total durasi','3×15=45; frekuensi berbeda dan hasil kesehatan tidak dinyatakan sama.')
assert 3*15==45
bind(7,4,1,'anak yang pusing','menghentikan aktivitas','Keluhan pusing memerlukan penghentian serta bantuan pendamping.')
bind(7,6,5,'paling akurat','waktu uji kedua','Fakta waktu dibedakan dari dugaan sebab pada kondisi yang berubah.')
bind(8,2,1,'Perbandingan','A dan B sama-sama 12','6×300/150=12; 4×300/100=12, bukan rekomendasi porsi.')
assert(6*F(300,150),4*F(300,100))==(12,12)
bind(8,2,4,'gula tambahan','tidak,','Gula total dapat mencakup gula alami dan tambahan; istilah tidak disamakan.')
bind(8,4,5,'Laporan','ada kemungkinan','Peluang kontaminasi tidak disajikan sebagai diagnosis penyakit.')
bind(8,5,1,'Keputusan Wawan','berhenti','Keluhan tetap perlu dilaporkan meski ingin menyamai hasil teman.')
bind(8,7,5,'penampilan membaik','dukungan membantu','Perbaikan satu penampilan tidak menjamin seluruh penampilan berikutnya.')
source_models=[(6,'ketukan tepat','3×8−1−0−2',24-1-0-2,21),(7,'nadi satu menit','43+41',43+41,84),(7,'waktu tumpang tindih','10 menit, enam menit bagian dari sepuluh',10,10)]
for n,label,expression,value,expected in source_models:
 assert value==expected;checks.append({'material':n,'model':label,'calculation':expression,'result':value,'status':'passed'})
report={'date':'2026-11-21','status':'passed','scope':'PJOK kelas 5, delapan materi','questions_bound_to_sources':800,'new_items':461,'shared_foundations_unchanged':339,'new_hard_cases':64,'materials':materials,'targeted_checks':checks,'errors':[],
 'editorial_findings_fixed':['Dasar atletik ditulis baru untuk menghindari naskah satuan menempel serta dominasi hitungan pada sumber lama.','Satu dasar bola besar diganti agar bahasa pilihan jawaban natural.','Kalimat tentang laju bola kecil diperjelas.','Larangan lari membawa bola dan posisi C di luar zona akhir ditegaskan agar kunci strategi tidak menambahkan asumsi.','Penjelasan waktu peralihan ritmik diperjelas.','Kepala panah diagram dukungan ditempatkan di luar lingkaran pemain agar terlihat.'],
 'limits':['Dasar bersama mempertahankan ID dan isi, bukan salinan; paket bukan 800 butir baru.','Pemeriksaan otomatis dan model terpilih tidak menjamin semua penafsiran semantik.','Kesulitan editorial belum dikalibrasi peserta atau dijamin sebagai kisi-kisi lomba tertentu.','Soal pengetahuan tidak menggantikan praktik gerak dengan guru; data latihan bukan diagnosis atau resep latihan universal.']}
(HERE/'PJOK-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'passed','questions':800,'new':461,'shared':339,'targeted_checks':len(checks)}))

"""Bind every exported key to its source and check selected visual-art reasoning models."""
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
import csv,json,hashlib,re,subprocess
from build_art import ROOT,HERE,SUBJECT,destination,merged,ALIGNMENT,EXPECTED_NEW
from art_images import decorate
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
assert not any('existing'in q for q in loaded[2]+loaded[3])
for n in range(1,9):
 for q in loaded[n]:
  if'existing'not in q:
   assert q['source']['subject']=='seni-rupa'and q['source']['grade']=='sd_5'
   assert not re.search(r'\b(?:pendengar|pemain|ketukan|pianika|vokal)\b',q['prompt']+' '+q['explanation'],re.I),(n,q['prompt'])
def bind(n,case,offset,needle,answer,reason):
 pool=[q for q in loaded[n]if'existing'not in q and q['difficulty']=='sulit'and q['source']['case']==case]
 assert len(pool)==5
 q=pool[offset-1];assert needle.casefold()in q['prompt'].casefold()and q['answer']==answer,(n,case,offset,q['answer'])
 checks.append({'material':n,'case':case,'offset':offset,'question_sha256':hashlib.sha256(q['prompt'].encode()).hexdigest(),'expected_answer':answer,'reason':reason,'status':'passed'})
bind(1,1,1,'Dua revisi','pindahkan gagang ke kanan dan hapus garis kotak yang terhalang','Gagang dan batas penutupan sama-sama perlu dikoreksi.')
bind(1,2,1,'perbandingan','P','12:8=6:4; Q6:6 tidak sebanding.')
bind(1,2,2,'tinggi Q','menjadi 4','Tinggi6 adalah setengah12 sehingga lebar8 menjadi4.')
bind(1,3,1,'Revisi','catat sobekan dan bedakan tiga tulang terlihat dari tambahan ingatan','Benda khusus diamati, bukan diganti ingatan daun lain.')
bind(1,4,1,'Pasangan','terang di kiri, bayangan di kanan','Dua arah harus sesuai kondisi cahaya kasus.')
bind(1,6,1,'sketsa','catat garis buku yang terlihat dan bedakan bagian yang tidak jelas','Gelas bening tidak disamakan dengan buram; bagian samar tetap terbatas.')
bind(2,1,2,'tidak tepat','tiang asli R pasti paling tinggi','Ketiga tinggi asli dinyatakan sama; ukuran gambar bukan fakta fisik.')
bind(2,2,1,'Perbaikan','arahkan kembali sisi kanan menuju T','Model satu titik: garis searah menjauh memakai acuan yang sama.')
bind(2,3,1,'Urutan','A–B–C dari depan','Hubungan penutupan A menutup B dan B menutup C, semua buram.')
bind(2,4,1,'penolakan','ukuran asli kedua objek juga berbeda','Miniatur dekat dan pohon besar jauh tidak memenuhi syarat benda sebanding.')
bind(2,5,1,'perubahan pintu','garis tegak bidang depan tidak sama arah ruang dengan garis lantai yang menjauh','Tidak semua garis dipaksa menuju satu titik hilang.')
bind(2,7,2,'gabungan','mengolah dua pandangan cangkir menjadi satu karya','Penggabungan boleh sebagai pilihan, dibedakan dari salinan satu pandangan.')
bind(3,1,2,'belum dibuktikan','Q paling disukai semua pembaca','Keterbacaan pada uji terbatas berbeda dari selera universal.')
bind(3,2,1,'Revisi','tambahkan simbol serta nama kategori yang berbeda','Informasi tidak bergantung hue saja, tetap terbaca pada abu-abu.')
bind(3,3,1,'campuran merah','biru–jingga','Model cat RYB eksplisit: merah+kuning jingga; biru-jingga berhadapan.')
bind(3,5,1,'Perubahan','buat latar lebih terang','Objek gelap harus tetap; penyesuaian nilai latar langsung menguji pemisahan.')
bind(3,6,1,'dicatat','palet serta variasi nilai dipilih; tanggapan pengamat dapat berbeda','Nama warna dan tujuan tidak menjamin emosi semua pengamat.')
bind(4,1,1,'Label','rancangan kertas terinspirasi kawung, dibuat dengan pensil warna','Motif tidak disamakan dengan teknik batik pada kain.')
bind(4,4,1,'Letak akhir','daun di kiri, titik di bawah','CerminLR:(-1,0)->(1,0); putar180->(-1,0); titikatas->bawah.')
bind(4,4,2,'dilewati','daun di kanan, titik di bawah','Putar180 tanpa cermin membawa kiri ke kanan dan atas ke bawah.')
bind(4,5,1,'Unit pertama','A','Deret ABAB dilanjutkan A, bukan B yang mengulang batas.')
bind(4,6,2,'belum dapat','X dan Y selalu berarti sama di semua tempat','Dua sumber tidak membuktikan kesetaraan universal semua komunitas.')
bind(5,1,1,'Revisi','buka judul dan kurangi penonjolan catatan kecil','Hierarki dan penutupan perlu ditangani, isi yang benar dipertahankan.')
bind(5,2,1,'Perbaikan','arahkan panah ke kanan dan jaga teks terbaca','Ruang nyata kanan; panah kiri bertentangan dengan teks.')
bind(5,3,2,'dua tindakan','“Kembalikan ke rak; laporkan halaman rusak.”','Ringkasan mempertahankan pengembalian dan pelaporan kondisi rusak.')
bind(5,5,1,'muat','tepat muat','3+5+2+1+1=12; tanpa tepi wajib tambahan.')
bind(5,5,3,'paling tinggi','3 petak','12-2tepi-3judul-2informasi-2sela=3gambar.')
bind(5,8,1,'Laporan','Q ditemukan satu teman lebih banyak pada uji ini','Lima dibanding empat pada enam teman sama; bukan semua pembaca atau sebab tunggal.')
bind(6,1,1,'Uji tambahan','bandingkan dua lebar alas dengan kepala dan leher sama','Kondisi lain tetap agar pengaruh alas lebih terarah.')
bind(6,2,1,'Jumlah','6','Kolom1+2+3, satu kubus ke belakang, penuh dari alas.')
bind(6,2,3,'tinggi baru','2, 2, 2','Memindahkan satu kubus dari kanan3 ke kiri1 mempertahankan jumlah6.')
bind(6,3,2,'ketujuh','fungsinya tempat sambungan pada rancangan','Lidah penting untuk sambung, bukan bidang utama kotak ketujuh.')
bind(6,4,2,'tanpa penopang','keadaan dukungannya berbeda','Uji ditopang bukan bukti siap pada kondisi tanpa penopang.')
bind(6,6,3,'beban lebih kecil','klaim bahwa bahan saja menjelaskan perbedaan','Beban dan bahan berubah bersama sehingga sebab khusus belum terpisah.')
bind(7,2,1,'Perbaikan','pasangkan kembali label dengan nomor serta pembuat yang sesuai','Daftar dan posisi benar; yang salah label, bukan karya.')
bind(7,2,3,'Lani—arang','bahan karya Lani','Lani kolasekertas; judul dan nama sudah sesuai.')
bind(7,3,2,'batas bukti','perubahan tepi yang terpotong belum dapat diperiksa','Foto terpotong tidak membuktikan tepi tidak ada.')
bind(7,5,1,'muat','tepat muat','4+2+4+1+1=12; label di bawah tidak menambah lebar.')
bind(7,5,2,'sela menjadi 3','kebutuhan menjadi 13 petak','Sela bertambah1 sehingga total12 menjadi13.')
bind(8,1,4,'kedua tujuan','perbandingan sesuai dan batas jelas pada versi yang sama','Dua capaian terpisah belum membuktikan kombinasi revisi.')
bind(8,2,1,'pengamatan langsung','lima bentuk merah di kiri','Jumlahwarna letak teramati; buah dan ramai merupakan tafsir/kesan.')
bind(8,4,3,'dua masih','ada perbaikan sebagian, dua garis masih perlu ditinjau','Satu garis diperbaiki dari tiga tidak sama dengan selesai semua atau tak berubah.')
bind(8,6,1,'belum dapat','pengaruh latar saja sebagai penyebab','Huruf dan kondisi foto juga berbeda.')
bind(8,7,1,'berdiskusi','bandingkan kebutuhan ruang kosong dengan keterlihatan pada jarak pakai','Kritik mengikuti gagasan serta penggunaan, bukan memaksa selera.')
# Independent finite checks of model-based cases.
assert F(12,8)==F(6,4)and F(6,6)!=F(12,8)
point=(-1,0);dot=(0,1)
mirror=lambda p:(-p[0],p[1]);rotate=lambda p:(-p[0],-p[1])
assert rotate(mirror(point))==(-1,0)and rotate(mirror(dot))==(0,-1)and rotate(point)==(1,0)
assert 3+5+2+1+1==12 and 12-2-3-2-2==3
assert sum([1,2,3])==sum([2,2,2])==6
assert 4+2+4+1+1==12 and 4+3+4+1+1==13
report={'date':'2026-11-21','status':'passed','scope':'Seni Rupa kelas 5, delapan materi','questions_bound_to_sources':800,'new_items':440,'shared_foundations_unchanged':360,'new_hard_cases':64,'materials':materials,'targeted_checks':checks,'errors':[],
 'editorial_findings_fixed':['Perspektif serta warna/kontras ditulis baru seluruhnya agar tidak dipenuhi materi lain.','Syarat benda sebanding dan objek buram/bening ditegaskan; aturan dekat besar tidak digeneralisasi ke semua ukuran asli.','Satu kalimat titik hilang pada horizon diperjelas dan istilah yang tidak sesuai kegiatan rupa disesuaikan.','Butir bayangan dasar diperjelas untuk menghindari pertanyaan negatif dengan cakupan terlalu luas.','Diagram tiga tiang dipisah menjadi panel pembanding agar tidak disalahbaca sebagai satu konstruksi lanskap.','Panah pada ilustrasi draf dibuat tunggal dan jelas bertentangan dengan teks sesuai kasus kesalahan yang diminta.'],
 'review_process':['Seluruh 360 dasar terpilih dibaca kembali pada prompt dan kunci; pembahasan serta opsi dijaga persis sumber bank dan diaudit strukturnya.','Naskah baru diperiksa saat penulisan dan pascapenulisan; model perbandingan, ruang, susunan dan transformasi terpilih diperiksa terpisah.','Delapan gambar baru serta dua gambar dasar dibuka; acuan, draf bermasalah dan sumber identitas diberi label yang jelas.'],
 'limits':['Paket bukan 800 soal baru: 360 dasar memakai ID bersama tanpa perubahan isi.','Pilihan ganda adalah latihan pemahaman pendamping; panduan resmi mengutamakan unjuk kerja dan portofolio untuk asesmen keterampilan seni rupa.','Kesulitan editorial belum dikalibrasi peserta atau disamakan dengan standar olimpiade tertentu.','Integritas dan model terpilih tidak menjamin semua penafsiran semantik atau pengujian seluruh antarmuka aplikasi.']}
(HERE/'ART-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'passed','questions':800,'new':440,'shared':360,'targeted_checks':len(checks)}))

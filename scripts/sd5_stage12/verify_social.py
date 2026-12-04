"""Bind every exported key to its source and check selected coding and data reasoning models."""
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
import csv,json,hashlib,re,subprocess
from build_social import ROOT,HERE,SUBJECT,destination,merged,ALIGNMENT,EXPECTED_NEW,MASTER
from social_images import decorate
(HERE/'SOCIAL-REVIEW.json').unlink(missing_ok=True)
materials=[];loaded={};stems=[];shared=[];checks=[]
def canonical(text,names):
 return re.sub(r'\[GAMBAR:\s*([^\]]+)\s*\]',lambda m:'[GAMBAR:'+str(names.index(m[1].strip())+1)+']',text)
for n in range(1,9):
 folder=destination(SUBJECT,n);items=merged(n);decorate(n,items);loaded[n]=items
 assert items==json.loads((folder/'AUTHORING.json').read_text())
 rows=list(csv.DictReader((folder/'impor.csv').open(encoding='utf-8-sig')))
 assert len(rows)==100 and Counter(r['kesulitan']for r in rows)=={'mudah':30,'sedang':30,'sulit':40}
 for row,it in zip(rows,items):
  assert row['mapel']==MASTER and row['kelas']=='sd_5'and row['kesulitan']==it['difficulty']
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
 audit=json.loads(subprocess.run(['python3',str(ROOT/'scripts/audit_bank_material.py'),str(folder/'impor.csv'),'--mapel',MASTER,'--kelas','sd_5'],capture_output=True,text=True,check=True).stdout)
 review=json.loads((folder/'review.json').read_text());digest=hashlib.sha256((folder/'impor.csv').read_bytes()).hexdigest()
 assert digest==review['sha256_csv']
 for name,digest_image in review['sha256_images'].items():assert hashlib.sha256((folder/'gambar'/name).read_bytes()).hexdigest()==digest_image
 new=sum('existing'not in q for q in items);assert new==EXPECTED_NEW[n]
 materials.append({'number':n,'folder':str(folder.relative_to(ROOT)),'questions':100,'new':new,'shared':100-new,'alignment':ALIGNMENT[n],'csv_sha256':digest,'structure':audit})
assert len(stems)==len(set(stems))==800 and len(shared)==len(set(shared))==417
assert sum(EXPECTED_NEW.values())==383
from itertools import product
models=[]
def model(name,actual,expected):
 assert actual==expected,(name,actual,expected)
 models.append({'name':name,'result':json.loads(json.dumps(actual,default=str)),'status':'passed'})
def neat(s):return re.sub(r'(?<=[A-Za-z])(?=\d)|(?<=\d)(?=[A-Za-z])',' ',s)
def bind(n,case,offset,answer,reason):
 pool=[q for q in loaded[n]if'existing'not in q and q['difficulty']=='sulit'and q['source']['case']==case]
 q=pool[offset-1];answer=neat(answer);assert q['answer']==answer,(n,case,offset,q['answer'],answer)
 checks.append({'material':n,'case':case,'offset':offset,'question_sha256':hashlib.sha256(q['prompt'].encode()).hexdigest(),'expected_answer':answer,'reason':reason,'status':'passed'})
A={
1:[('utara melintasi Laut Jawa','Kalimantan di utara Jawa; laut di antaranya dinyatakan.'),('pesawat saja','Waktu kapal8>5, pesawat4<=5dan biaya300<=320.'),('P80 km, Q60 km','Skala2juta cm setara20kmpercm.'),('langsung A–C,7 jam','LewatB3+2+3=8; langsung7.'),('sambungan darat B–gudang Q belum diketahui kelayakannya','Kapal hanya menghubungkan satu tahap rantai mobilitas.'),('P dan Q termasuk kategori layanan reguler pada peta itu','Warna mengikuti legenda layanan, bukan kedalaman atau kapasitas.'),('50 km','Tiga selang mendatar dan dua tegak, tiap10km.'),('Q saja','Biaya dan kapasitas wajib diperiksa bersama.')],
2:[('letak pesisir sendirian selalu menentukan pekerjaan warga secara seragam','Dua tempat sama-sama pesisir punya sarana dan kegiatan berbeda.'),('syarat air cukup belum dipenuhi atau direncanakan','Sejuk saja tidak memenuhi semua kebutuhan tanamanA.'),('waktu4 jam melewati batas simpan3 jam','Aman jalan dan mutu barang merupakan syarat berbeda.'),('P12, Q6 keranjang per petak','120/10dan120/20.'),('aliran menghubungkan ketersediaan bagi beberapa pengguna','Sumber bersama menimbulkan hubungan kebutuhan hulu dan hilir.'),('satu hari belum mewakili pola jangka panjang','Cuaca harian tidak sama dengan iklim.'),('dampak akses siswa dan keselamatan juga perlu diperiksa','Kriteria lokasi bukan kedekatan gudang saja.'),('P','P80<=100dan3<=4;Q120melampaui dana.')],
3:[('C','Lapisan bawah dibentuk lebih dahulu sesuai syarat tidak terganggu.'),('alat mungkin dipakai memotong bahan berserat, dengan bukti pembanding yang perlu ditelaah','Bekas dan eksperimen mendukung fungsi mungkin, bukan seluruh riwayat.'),('pelestarian bahan dan cakupan pencarian dapat memengaruhi temuan','Bahan tidak ditemukan belum berarti tidak pernah dipakai.'),('umur contoh arang yang diperiksa','Sampel yang ditanggali tidak otomatis semua benda dekatnya.'),('ada petunjuk pemanfaatan hewan serta bahan tumbuhan pada kegiatan yang meninggalkan jejak','Biji dan bekas potong belum menetapkan budidaya atau seluruh diet.'),('bahan dari kawasan Q telah sampai ke P melalui suatu proses perpindahan','Asal bahan tidak menentukan migrasi seluruh orang atau jalur langsung.'),('B, alat batu','Artefak, fosil dan replika dibedakan menurut riwayatnya.'),('lama penggunaan tidak langsung diberikan oleh keberadaan tiang','Struktur saja tidak memberi durasi tahun.')],
4:[('Budi Utomo–Sumpah Pemuda–Proklamasi','Urutan1908,1928,1945; diperiksa pada sumber resmi.'),('keputusan kongres didahului proses pengorganisasian','PertemuanMeidanAgustus mendahului kongresOktober.'),('pembacaan Proklamasi','ANRI menempatkan pembacaan setelah penyusunan teks.'),('B adalah salinan digital dari A, bukan dokumen peristiwa baru pada2025','Tanggal pemindaian dibedakan dari dokumen asal dan peristiwa.'),('akses, sarana dan produksi dapat bersama-sama terkait perkembangan P','Ilustrasi tidak memberi satu faktor sebagai sebab tunggal.'),('jalan baru mendahului perluasan pasar dan catatan kenaikan kiriman','1915<1918<1920, tetapi urutan belum seluruh sebab.'),('akses media dan jaringan komunikasi dapat berbeda','Tanggal peristiwa berbeda dari tanggal kabar sampai.'),('jumlah naik, tetapi bagian terhadap seluruh rumah tangga turun','10→14naik,10/20>14/40.')],
5:[('Rina','Hanya Rina mengubah tempat tinggal untuk menetap menurut definisi model.'),('108','100+12−7+4−1.'),('perjumpaan dapat menghasilkan penyesuaian dari beberapa sumber','UnsurikatanAdanpeganganB digabung, bukan seluruhbudaya disamakan.'),('seseorang dapat memakai beberapa bahasa sesuai konteks','Rumah danperjumpaan punya kebutuhanbahasa berbeda.'),('manfaat dan beban dapat berbeda menurut peran serta lokasi','Penjualan naik tidak menghapus biaya dan gangguan akses pihaklain.'),('akses terhadap informasi yang dapat dipahami','Masalahbentukpenyampaian, bukan cap kemampuan seluruhkeluarga.'),('terdapat variasi aturan dari sumber belajar yang berbeda','Nama sama tidak menetapkan aturan atau asal paling awal.'),('3 peristiwa,2 orang','Adua kali, Bsatu kali; identitas tetap.')],
6:[('60 ribu','Selisihjual120danbahan60 sebelumbiayalain.'),('8','Minimum kemampuanbahan14,tenaga10,kemasan8.'),('B,55 ribu','TotalA60,QB55setelahongkos.'),('12 unit','Stok4+kirimanQ8;Pbelumtiba.'),('A18 ribu, B20 ribu','72/4dan100/5.'),('2','Kebutuhan10dikurang8yangkembalilayak.'),('satu orang dapat terlibat produksi dan distribusi, serta menjadi bagian rumah tangga konsumen','Peran mengikuti kegiatan, bukan identitas tunggal.'),('9','Pesananbaru mengganti12menjadi9,bukanmenambah.')],
7:[('kesempatan bersepeda','Alternatiftersediaterbaiksetelahmemilihmembacasesuairankingyangdiberikan.'),('10 ribu','50−18−12−10.'),('B','Untuk6label,Bbiaya10lebih kecilA12walauAlebih murahperlabel.'),('Q,38 ribu','P30+12=42lebihbesarQ38.'),('13 ribu','6+4+3;janji5belumditerima.'),('09.00–10.00','Irisan[08,10)dan[09,11).'),('14 ribu dan16 ribu','2×5+4dan2×6+4.'),('P','Syaratakseswajibdipenuhi,P8layak,Q6belummemenuhi.')],
8:[('total turun, rata-rata per rumah tangga naik','40→30turun;2→3perrumahnaik.'),('4 unit','16−4−6−2.'),('belum ada','Pmelebihibiaya,Qkurangtenaga.'),('300 g','10kantong×30gram.'),('sebagian warga belum mempunyai kesempatan menjawab yang setara','Surveidaringtidakmeliputiorangtanpaakses.'),('belum, waktu dan beberapa kemungkinan sumber berbeda','Observasilokasiberbedahari tidakmengisolasisebab.'),('100 ditanam dan70 hidup pada pemeriksaan tersebut','Kegiatantanambedadaritingkatbertahan.'),('50 unit uang','200−150,denganaturanpembagianbelumditetapkan.')]
}
for n,cases in A.items():
 for case,(answer,reason)in enumerate(cases,1):bind(n,case,1,answer,reason)
# Numeric recomputation and finite search are independent of the exporter and answer shuffler.
model('inter-island-full-times',[6+2,1+3],[8,4]);model('mode-time-cost-feasible',[k for k,t,c in[('kapal',8,120),('pesawat',4,300)]if t<=5 and c<=320],['pesawat']);bind(1,2,3,'kapal','Waktu8kini<=9danbiaya120terendah.')
model('map-scale-km-per-cm',F(2000000,100000),20);model('two-route-distances',[4*20,3*20],[80,60]);model('transit-versus-direct',[3+2+3,7,3+0+3],[8,7,6]);bind(1,4,4,'melalui B,6 jam','Tunggubaru0memberi3+0+3.')
model('grid-position-and-route',[(4-1)*10,(3-1)*10,((4-1)+(3-1))*10],[30,20,50]);bind(1,7,2,'30 km lebih timur dan20 km lebih utara pada acuan grid','Selisihkoordinat(3,2), bukanjarakjalansebagaiarah tunggal.')
services={'P':(200,4),'Q':(230,6),'R':(270,8)}
model('one-shipment-six-boxes',[k for k,(cost,cap)in services.items()if cost<=250 and cap>=6],['Q']);model('one-shipment-four-min-cost',min((k for k,(cost,cap)in services.items()if cost<=250 and cap>=4),key=lambda k:services[k][0]),'P');bind(1,8,3,'P','Muatan4membuatPtermurahyangcukup.')
model('crop-per-area',[F(120,10),F(120,20)],[12,6]);model('environment-route-feasibility',[k for k,t,c in[('P',3,80),('Q',2,120)]if t<=4 and c<=100],['P']);bind(2,8,2,'Q','Danabaru130membuatQlayakdanwaktu2tercepat.')
model('history-year-order',[year for year in sorted([1945,1908,1928])],[1908,1928,1945]);bind(4,1,3,'20 tahun','Selisihbilangantahun1928−1908.');model('history-farming-count-and-share',[14>10,F(14,40)<F(10,20)],[True,True])
model('prehistory-relative-layers',list(reversed(['A','B','C'])),['C','B','A']);model('charcoal-model-age-order',3000>1000,True);bind(3,4,4,'contoh3.000 tahun','Acuanumursama;3000lebihlamadaripada1000.')
model('population-flow-components',[100+12-7+4-1,12-7,4-1],[108,5,3]);bind(5,2,2,'5 orang','Migrasi12−7terpisahdarinaturalkelahiran4−kematian1.')
events=[('A','P','Q'),('A','Q','P'),('B','P','Q')];residence={'A':'P','B':'P'}
for person,origin,target in events:assert residence[person]==origin;residence[person]=target
model('migration-events-versus-persons',[len(events),len({who for who, _, _ in events})],[3,2]);model('migration-final-residence',residence,{'A':'P','B':'Q'});bind(5,8,2,'1 orang','HanyaBtinggaldiQpadaakhir.');bind(5,8,5,'A yang sama dapat tercatat pada beberapa jenis atau tahap peristiwa','TigaarusmemuatAduakalibukanorangketiga.')
model('chain-gross-versus-net',[120-60,120-60-40,180-120-50],[60,20,10]);bind(6,1,2,'20 ribu','Sisa120−60−40.');bind(6,1,3,'pengolah20 ribu, pedagang10 ribu','Penjualantertinggi180belumhasilbersihtertinggi.')
model('production-bottleneck',[min(14,10,8),min(14,10,8+4)],[8,10]);bind(6,2,2,'10','Kapasitastenaga10menjadipembatassetelahkemasanbertambah.')
model('direct-versus-shop-total',[50+10,55],[60,55]);model('supplier-delay',[4+8,20-(4+8)],[12,8]);bind(6,4,2,'8 unit','Kekurangan20−12bukanjumlahtertunda10.')
model('worker-payment-rates',[F(72,4),F(100,5)],[18,20]);model('box-reuse-shortage',[10-8,10-(8+1)],[2,1]);bind(6,6,5,'1 kotak lagi','Setelahsatuperbaikantersedia9,diperlukan10.')
model('bread-flow-balance',10-6-2,2);bind(6,7,2,'2','10dibuat,6dikirim,2dimakanmenyisakan2.');model('revised-order-remainder',10-9,1);bind(6,8,2,'1','Sepuluhjadi−sembilandikirim.')
model('mandatory-budget-and-book-left',[50-18-12-10,50-18-12-10-8],[10,2]);bind(7,2,3,'2 ribu','Danabebas10−buku8.');model('extras-over-budget',8+6>10,True)
def packages(need):
 choices=[(12*a+10*b,a,b,8*a+6*b)for a,b in product(range(5),repeat=2)if 8*a+6*b>=need]
 return min(choices)
model('package-search-six',packages(6),(10,0,1,6));model('package-search-twelve',packages(12),(20,0,2,12));model('package-search-fourteen',packages(14),(22,1,1,14));bind(7,3,3,'dua paket B,20 ribu','Enumerasisemua kombinasi layak untuk12.');bind(7,3,4,'satu A dan satu B,22 ribu','Enumerasikebutuhan14menolak2Bkarena12.')
model('price-and-shipping',[30+12,38,(30+12)-38],[42,38,4]);bind(7,4,2,'4 ribu','Selisih42−38.');bind(7,4,4,'P,30 ribu','OngkosditanggungpihaklainmenjadikanP30.')
model('savings-not-promises',[6+4+3,20-(6+4+3),20-(6+4+3+5)],[13,7,2]);bind(7,5,2,'7 ribu','Target20−tersimpan13.');bind(7,5,3,'2 ribu','Bantuan5sudahditerimabarumembuat18.')
model('schedule-overlap',[max(8,9),min(10,11)],[9,10]);model('schedule-adjusted-feasible',max(8,10)>=min(10,12),True);bind(7,6,2,'A08.00–10.00, B10.00–12.00','Durasi2jammasing-masing,Bdalamrentangdan tidakbertabrakan.')
model('same-basket-new-prices',[2*5+4,2*6+4],[14,16]);model('access-adjustment-cost',[6+1,8],[7,8]);bind(7,8,3,'Q dengan total7','Qsetelahpenyesuaian6+1=7layakdanlebihmurah8.')
model('waste-total-versus-per-household',[30<40,F(30,10)>F(40,20)],[True,True]);model('water-basic-extra-bounds',[16-(4+6+2),3+2+1,10<(4+6+2)],[4,6,True])
model('community-program-feasibility',[cost<=6 and workers>=4 for cost,workers in[(8,5),(6,3),(6,4)]],[False,False,True]);bind(8,3,2,'Q memenuhi syarat biaya dan tenaga','Tenaga3+1=4biaya6cukup;hasilmasihperkiraan.')
model('reuse-bag-material-per-use',[10*30,10*50,F(10*30,10*50)],[300,500,F('0.6')]);bind(8,4,2,'500 pemakaian','10×50.');bind(8,4,3,'0,6 g','300/500=0,6,bukansemuadampakdaurhidup.')
model('planting-versus-survival',[100,70,100-70],[100,70,30]);model('community-cash-surplus',200-150,50)
# New foundation quantitative keys, independent of source/export identity checks above.
def basic(n,index,answer,reason):
 q=[q for q in loaded[n]if'existing'not in q and q['difficulty']!='sulit'][index-1];answer=neat(answer)
 assert q['answer']==answer,(n,index,q['answer'],answer)
 checks.append({'material':n,'case':0,'basic_index':index,'question_sha256':hashlib.sha256(q['prompt'].encode()).hexdigest(),'expected_answer':answer,'reason':reason,'status':'passed'})
basic(1,2,'6 jam','Duajam+satumenunggu+tigajam.');basic(3,32,'L–M–N','UrutanbawahL,M,Nmenurutsyaratlapisanutuh.');basic(3,38,'1','TigafotosatuspesimenberkodeX.')
keys=Counter();media=[];refs=0
for n in range(1,9):
 folder=destination(SUBJECT,n);review=json.loads((folder/'review.json').read_text());media.extend(review['sha256_images'].values());refs+=len(review['sha256_images'])
 keys.update(r['kunci']for r in csv.DictReader((folder/'impor.csv').open(encoding='utf-8-sig')))
 for q in loaded[n]:
  t=q['existing']['prompt']+' '+q['existing']['explanation']if'existing'in q else q['prompt']+' '+q['explanation']
  assert not re.search(r'P ada|\u200b|Dengarkan:|Dini bercerita:',t)
assert len(set(media))==11 and refs==18
old=json.loads((__import__('build_social').BACKUP/'before-grade5.json').read_text())['questions']
assert not set(shared)&{int(q['id'])for q in old}
assert not {re.sub(r'\s+',' ',x).strip()for x in stems}&{re.sub(r'\s+',' ',q['prompt']).strip()for q in old}
assert {(c['material'],c['case'])for c in checks if c['case']>0}==set(product(range(1,9),repeat=2))
report={'date':'2026-11-22','status':'passed','scope':'Pengayaan Sosial Olimpiade IPS kelas5, delapan materi','questions_bound_to_sources':800,'new_items':383,'shared_foundations_unchanged':417,'new_hard_cases':64,'materials':materials,'targeted_checks':checks,'independent_models':models,'key_distribution':dict(keys),'media':{'distinct_images':11,'new_images':8,'question_references':18},'errors':[],
 'editorial_findings_fixed':['Tiga kandidat lama dengan P ada dikeluarkan dan diganti baru, tanpa mengubah sumber bersama.','Masyarakat praaksara seluruhnya baru; fakta sejarah Indonesia dibedakan dari kartu atau kasus rekaan.','Kasus migrasi diperbaiki: tiga perpindahan dari dua orang tidak disamakan dengan dua kedatangan yang memang dapat berasal dari dua orang berbeda.','Pertanyaan kotak sesudah perbaikan diperjelas agar menanyakan kekurangan kini, bukan seluruh tambahan dari keadaan awal.','Pengertian praaksara diperjelas menjadi sebelum penggunaan tulisan, bukan meninggalkan penggunaan tulisan.','Pengecoh tak relevan, spasi angka serta rujukan urutan kesukaan diperbaiki; rujukan itu tidak diarahkan ke posisi opsi.','Kotak peristiwa1945 yang mendekati tepi gambar digeser agar seluruh bingkai dan label terlihat.'],
 'review_process':['Prompt dan kunci kandidat dasar dibaca; integritas semua bidang diperiksa dan tiga kandidat bermasalah dikeluarkan.','Naskah baru ditelaah saat penulisan dan kurasi; angka dan penelusuran terpilih dihitung terpisah.','Seluruh800 butir ekspor dibandingkan sumber sesudah pengacakan; sebelas gambar dibuka bersama teks dan satu diperbaiki tampilannya.'],
 'limits':['417 dasar dipakai bersama tanpa perubahan, bukan800 butir baru.','Pengayaan melengkapi dimensi sosial IPAS, bukan penetapan mata pelajaran wajib baru.','Label sulit editorial belum dikalibrasi pada peserta atau kisi-kisi seleksi olimpiade tertentu.','Kasus rekaan, skema letak serta urutan sumber tidak menjadi arsip sejarah nyata atau peta navigasi.','Kegiatan investigasi, wawancara dengan persetujuan, penalaran terbuka dan penilaian proses tetap diperlukan.','Integritas data dan model terpilih tidak menjamin ketiadaan mutlak kekeliruan semantik atau bahwa semua antarmuka sudah diuji.']}
(HERE/'SOCIAL-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'passed','questions':800,'new':383,'shared':417,'targeted_checks':len(checks),'independent_models':len(models)}))

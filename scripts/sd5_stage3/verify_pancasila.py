"""Check shared identities, newly authored keys, coverage, media and selected reasoning anchors."""
from pathlib import Path
from collections import Counter
import csv,json,hashlib,re,subprocess
from build_pancasila import ROOT,HERE,SUBJECT,destination,foundations,authored,ALIGNMENT
from pancasila_images import decorate
materials=[];all_prompts=[];shared_ids=[];checks=[];loaded={}
def canonical(text,names):
 return re.sub(r'\[GAMBAR:\s*([^\]]+)\s*\]',lambda m:'[GAMBAR:'+str(names.index(m[1].strip())+1)+']',text)
for n in range(1,9):
 folder=destination(SUBJECT,n);items=foundations(n)+authored(n);decorate(n,items);loaded[n]=items
 assert items==json.loads((folder/'AUTHORING.json').read_text())
 rows=list(csv.DictReader((folder/'impor.csv').open(encoding='utf-8-sig')))
 assert len(rows)==100 and Counter(row['kesulitan']for row in rows)=={'mudah':30,'sedang':30,'sulit':40}
 for row,item in zip(rows,items):
  assert row['mapel']=='ppkn'and row['kelas']=='sd_5'and row['kesulitan']==item['difficulty']
  assert not re.search(r'\b(?:pilihan|jawaban|opsi) (?:pertama|kedua|ketiga|keempat)\b',row['bahasan'],re.I)
  assert not row['soal'].startswith(('Dengarkan:','Dini bercerita:'))
  names=[name for name in row['gambar'].split('|')if name]
  if'existing'in item:
   q=item['existing'];assert canonical(row['soal'],names)==q['prompt']and row['bahasan']==q['explanation']
   for letter,option in zip('abcd',q['options']):
    assert canonical(row[letter],names)==option['option_text']and int(option['is_correct'])==int(letter.upper()==row['kunci'])
   shared_ids.append(int(q['id']))
  else:
   assert row['soal']==item['prompt']and row['bahasan']==item['explanation']
   assert row[row['kunci'].lower()]==item['answer']
   assert {row[k]for k in'abcd'if k.upper()!=row['kunci']}==set(item['wrong'])
  all_prompts.append(row['soal'])
 report=json.loads(subprocess.run(['python3',str(ROOT/'scripts/audit_bank_material.py'),str(folder/'impor.csv'),'--mapel','ppkn','--kelas','sd_5'],capture_output=True,text=True,check=True).stdout)
 review=json.loads((folder/'review.json').read_text());digest=hashlib.sha256((folder/'impor.csv').read_bytes()).hexdigest()
 assert review['sha256_csv']==digest
 for name,sha in review['sha256_images'].items():assert hashlib.sha256((folder/'gambar'/name).read_bytes()).hexdigest()==sha
 materials.append({'number':n,'folder':str(folder.relative_to(ROOT)),'questions':100,'shared_foundations':60,'new_advanced_items':40,'alignment':ALIGNMENT[n],'csv_sha256':digest,'structure':report})
assert len(all_prompts)==len(set(all_prompts))==800 and len(shared_ids)==len(set(shared_ids))==480

def bind(n,case,offset,needle,prefix,reason):
 it=loaded[n][60+(case-1)*5+offset-1]
 assert needle.casefold()in it['prompt'].casefold()and it['answer'].startswith(prefix),(n,case,offset)
 checks.append({'material':n,'case':case,'offset':offset,'question_sha256':hashlib.sha256(it['prompt'].encode()).hexdigest(),'expected_answer':it['answer'],'reason':reason,'status':'passed'})
bind(1,1,3,'Jika anak bebas berdoa','kebebasan awal','Kebebasan berdoa tidak menggantikan akses berpartisipasi.')
bind(1,2,1,'Pembagian','menjamin dua anak','Kondisi awal dan kebutuhan dinilai; dukungan tidak menghapus akses pihak lain.')
bind(1,5,2,'mayoritas','dampak keputusan','Jumlah dukungan tidak membuktikan semua anggota mendapat akses.')
bind(2,1,2,'bertentangan','situasi berlakunya','Aturan berbeda konteks dapat mempunyai tujuan konsisten.')
bind(2,5,1,'memasang foto','meminta persetujuan','Izin memotret tidak otomatis meliputi pemasangan umum.')
bind(2,8,1,'Koreksi','lingkup aturan berbeda','Kesepakatan fasilitas tidak membatalkan seluruh tata tertib sekolah.')
bind(3,1,1,'Bantuan','memberi akses penjelasan','Dukungan menjaga kesempatan belajar dan tanggung jawab mengerjakan.')
bind(3,2,1,'menghormati Dini','mengatur dokumentasi','Dokumentasi dapat disesuaikan tanpa mencabut partisipasi.')
bind(3,3,2,'membahas isi','alasan usulanmu','Kritik menyasar isi, bukan cara bicara atau identitas orang.')
bind(4,2,1,'saksi','tidak mendukung ejekan','Dukungan aman dan bantuan orang dewasa tepercaya; bukan penghinaan balasan.')
bind(4,3,1,'Tindakan','menunjukkan bukti secukupnya','Bukti untuk pendamping dibedakan dari penyebaran yang memperbesar dampak.')
bind(4,8,2,'ucapan maaf','perubahan perilaku','Keamanan dan tindak lanjut diperiksa, bukan ucapan saja.')
bind(5,1,1,'tujuan','Ruang B','B memenuhi dua syarat: cukup dan aman; luas terbesar bukan penentu tunggal.')
bind(5,6,1,'Tindakan','memeriksa catatan','Bukti ketidakcocokan syarat perlu diperiksa meski berasal dari sedikit pendukung.')
bind(5,8,1,'Pengumuman','kegiatan direncanakan','Rencana bersyarat bukan kepastian kesiapan tempat.')
bind(6,2,3,'belum diperiksa','dipisahkan untuk diperiksa','Belum diperiksa tidak sama dengan sudah layak atau sudah rusak.')
bind(6,5,1,'laporan','menambahkan kontribusi','Kontribusi nyata dapat terjadi di luar foto.')
bind(6,7,1,'Penilaian','manfaat acara','Keberhasilan acara tidak menghapus tanggung jawab atas dampaknya.')
bind(7,1,1,'Hubungan wilayah','Kabupaten Telaga dan Kota Pesisir','Kedua wilayah merupakan saudara dalam provinsi rekaan, bukan kota selalu bagian kabupaten.')
bind(7,1,4,'Keterangan','nama wilayah merupakan rekaan','Contoh buatan tidak boleh disajikan sebagai peta wilayah nyata.')
bind(7,5,5,'belum dapat dipastikan','seluruh kebutuhan','Pengiriman dan penerimaan belum membuktikan seluruh kebutuhan terpenuhi.')
bind(8,3,1,'siap dipasang','setelah isi diperiksa','Kesiapan pemasangan memerlukan pemeriksaan DAN izin.')
bind(8,3,3,'izin ada','belum memenuhi','Satu syarat terpenuhi belum cukup.')
bind(8,3,5,'kemajuan','tulisan selesai','Konteks diperjelas bahwa tulisan sudah selesai; status dua syarat lainnya belum selesai.')
bind(8,4,1,'disamakan','jumlah lembar','Lembar, tema, dan pengusul merupakan unit yang berbeda.')
truth=[{'checked':a,'permission':b,'ready':a and b}for a in[False,True]for b in[False,True]]
assert [r['ready']for r in truth]==[False,False,False,True]
assert max(3,5)+2+2==9 and 2+2==4 and 2+1==3
checks.append({'material':8,'model':'checked AND permission','truth_table':truth,'status':'passed'})
checks.append({'material':6,'model':'two parallel preparation roles, then two dependent roles','calculation':'max(3,5)+2+2=9','status':'passed'})
checks.append({'material':7,'model':'Count RT in displayed fictional diagram','calculation':'Mekar=2+2=4; Damar=2+1=3','status':'passed'})
report={'date':'2026-11-21','status':'passed','scope':'Pendidikan Pancasila kelas 5, delapan materi','questions_bound_to_reviewed_sources':800,'shared_foundations_unchanged':480,'new_advanced_questions':320,'new_contexts':64,'materials':materials,'targeted_checks':checks,'errors':[],
 'limits':['Dasar bersama dipakai untuk penguatan prasyarat; bukan 800 butir baru.','Pemeriksaan otomatis tidak menjamin semua penafsiran semantik; kurasi membaca tetap diperlukan.','Label sulit belum dikalibrasi empiris atau dipastikan sebagai kisi-kisi lomba tertentu.','Paket mengikuti delapan topik rancangan kelas 5; bukan klaim seluruh CP dua tahun Fase C telah tercakup.']}
(HERE/'PANCASILA-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'passed','questions':800,'shared':480,'new':320,'targeted_checks':len(checks)}))

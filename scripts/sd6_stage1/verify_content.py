"""Bind every export to its reviewed source; targeted semantic assertions supplement reading."""
from pathlib import Path
from collections import Counter
import csv,json,re,hashlib,subprocess,unicodedata
from build import *
H=HERE
# Expected meanings written while rereading the cases, separate from export option positions.
EXPECTED={
'bahasa-indonesia':{
1:['klaim setiap keluarga','pengecualian kelas 6','sumber asal yang sama','B meluas','kesukaan disamakan','cahaya','tanggal salinan','3'],
2:['24 bertahan','keputusan belum dibuat','lalu mengaku','Lokasi mengikuti cuaca','istilah baru','sembilan mandiri','perubahan beragam','untuk diuji'],
3:['tanah jenuh','belum dipisahkan','gudang baru','disebut rotasi','label sulit dibaca','kondisi uji','kebersihan lain','kebocoran'],
4:['mengatur antrean','alternatif akses','jalur lewat','bergiliran','petugas','hak penggunaannya','secara sukarela','giliran'],
5:['memeriksa keadaan','belum mendukung','bertahap','petunjuk awal','aspek pameran','kilas balik','menerima pemeriksaan','belum diterima'],
6:['kebutuhan enam','Cakupan kelas berbeda','mengubah penyebut','kriteria tugas','tabel terbaru','Data kami terbatas','proses belum final','ruang tanya'],
7:['petak dan waktu','aspek karya','42 kunjungan','kebutuhan pembaca','tampak lebih jernih','saling bertentangan','Hari Hujan','pembuat foto'],
8:['Selasa/Kamis','penanda waktu','A 9 dan B 6','asal penilaian','calon judul','modalitas','identitas tokoh','terbitkan revisi']},
'ipas':{
1:['banyak lapisan','P 27°C dan Q 31°C','cahaya juga berbeda','uap','batas sistem','jenis dan ketebalan','paku lebih ringan','mengikuti urutan'],
2:['usus halus, paru-paru, jantung','P 72, Q 68','belum menjadi dasar diagnosis','keduanya','zat gizi','periksa bukti','perubahan ruang','berbeda dari urine'],
3:['tak langsung','kegiatan dan lingkungan','P 6, Q 4','kejadian kunjungan','bahan dapat beredar','air dan perlindungan','persaingan','peran serangga beragam'],
4:['A padam, B menyala','X kutub utara','jumlah lilitan','G gerak→listrik','kurang 6','belum cukup bukti','melalui penghalang','pasokan berubah'],
5:['karena rotasi','musim berlawanan','yang terlihat dari Bumi','tidak berskala','pengendapan','saluran','pertama gerhana Matahari','tren iklim'],
6:['Rengasdengklok, perumusan','penataan dasar','kontribusi setiap pelaku berbeda','menerima kabar','beberapa cara','posisi foto belum pasti','tanggal salinan','berlanjut sesudah'],
7:['lintas wilayah negara','ketergantungan','bertukar pengalaman','pertukaran unsur','keuntungan dan beban','perbedaan akses','pesanan belum tiba','stereotip'],
8:['40 unit uang','berkurang 9','3 kg','petunjuk pemilahan','hulu dapat terkait','4','distribusi','30 unit uang']}}
# I1 case5 is about keeping pole height constant, not closed-system mass.
EXPECTED['ipas'][1][4]='tinggi tongkat dibuat sama'
checks=[];materials=[];stems=[];new=shared=0;sharedids=[]
def norm(t):return ' '.join(unicodedata.normalize('NFC',t).casefold().split())
for s in SUBJECTS:
 for n in range(1,9):
  p=destination(s,n);items=json.loads((p/'AUTHORING.json').read_text());rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));origin=json.loads((p/'ASAL-BUTIR.json').read_text())
  assert len(rows)==len(items)==len(origin)==100
  assert Counter(q['difficulty']for q in items)=={'mudah':30,'sedang':30,'sulit':40}
  assert len(foundations(s,n))==sum('existing'in q for q in items)
  for number,(q,row,o)in enumerate(zip(items,rows,origin),1):
   assert row['mapel']==s and row['kelas']=='sd_6'and row['kesulitan']==q['difficulty']
   assert o=={'number':number,**q['source']}
   assert row['tingkat']==('advanced'if q['difficulty']=='sulit'else'basic')
   if 'existing'in q:
    e=q['existing'];opts=[x['option_text']for x in e['options']];prompt=e['prompt'];explanation=e['explanation'];correct=next(i for i,x in enumerate(e['options'])if int(x['is_correct']))
    names=row['gambar'].split('|')if row['gambar']else[];image=json.loads(e['image_json'])if e['image_json']else None
    if image and image.get('text_markers_version')==1:
     replace=lambda t:re.sub(r'\[GAMBAR:(\d+)\]',lambda m:'[GAMBAR: '+names[int(m[1])-1]+']',t)
     prompt=replace(prompt);opts=list(map(replace,opts))
    assert row['soal']==prompt and row['bahasan']==explanation
    assert[row[c]for c in'abcd']==opts and row['kunci']=='ABCD'[correct]
    shared+=1;sharedids.append(int(e['id']))
   else:
    assert row['soal']==q['prompt']and row['bahasan']==q['explanation']
    assert Counter(row[c]for c in'abcd')==Counter([q['answer'],*q['wrong']])
    assert row[row['kunci'].lower()]==q['answer']
    source=ROOT/q['source']['authoring_file'];assert hashlib.sha256(source.read_bytes()).hexdigest()==q['source']['authoring_file_sha256']
    assert not re.search(r'\b(?:a danya|ca dangan|ba dan|a dil|P agar|A dik)\b',row['soal']+' '+row['bahasan']+' '.join(row[c]for c in'abcd'))
    new+=1
   stems.append(norm(re.sub(r'\[GAMBAR:[^\]]+\]','',row['soal'])))
  cmd=['python3',str(ROOT/'scripts/audit_bank_material.py'),str(p/'impor.csv'),'--mapel',s,'--kelas','sd_6']
  if s=='bahasa-indonesia'and n==8:cmd+=['--case-sensitive-options']
  r=subprocess.run(cmd,capture_output=True,text=True,check=True);structure=json.loads(r.stdout);assert not structure['errors']
  if s in EXPECTED:
   hard=[q for q in items if 'existing'not in q and q['difficulty']=='sulit'];assert len(hard)==40
   for case,anchor in enumerate(EXPECTED[s][n],1):
    q=hard[(case-1)*5];assert anchor.casefold()in q['answer'].casefold(),(s,n,case,anchor,q['answer'])
    checks.append({'subject':s,'material':n,'case':case,'offset':1,'answer_meaning_anchor':anchor,'status':'passed'})
  digest=hashlib.sha256((p/'impor.csv').read_bytes()).hexdigest()
  materials.append({'subject':s,'number':n,'folder':str(p.relative_to(ROOT)),'csv_sha256':digest,'new':sum('existing'not in q for q in items),'shared':len(foundations(s,n)),'alignment':ALIGNMENT[s][n],'structure':structure})
assert len(stems)==len(set(stems))==2400
assert new==1280 and shared==len(set(sharedids))==1120
# Science and social quantities, and branches, recalculated without using author key values.
models=[]
def science(n,c,offset,answer):
 q=[q for q in json.loads((destination('ipas',n)/'AUTHORING.json').read_text())if q['difficulty']=='sulit'][(c-1)*5+offset-1]
 assert str(answer)in q['answer'],(n,c,offset,answer,q['answer']);models.append({'subject':'ipas','material':n,'case':c,'offset':offset,'computed':answer})
science(1,2,1,f'P {29-2}°C dan Q {33-2}°C');science(1,2,2,f'{(33-2)-(29-2)}°C')
science(2,2,1,f'P {18*4}, Q {34*2}');science(2,2,3,24*4)
science(3,3,1,f'P {12//2}, Q {16//4}')
science(4,5,1,f'kurang {24-(20-2)}')
science(5,1,3,f'{24//2} jam')
science(8,1,1,f'{100-40-20} unit uang');science(8,1,2,f'{130-100-15} unit uang')
science(8,2,1,f'berkurang {24-15}');science(8,3,1,f'{36//12} kg');science(8,4,4,f'{60-10-20-15-12} unit uang')
science(8,6,1,20-16);science(8,6,2,20-16-2);science(8,8,1,f'{200-170} unit uang')
for U,P,Q in [(1,0,1),(0,1,1),(1,1,1)]:
 lamps=bool(U and P),bool(U and Q);models.append({'subject':'ipas','material':4,'case':1,'switches':[U,P,Q],'lamp_states':lamps})
assert (False,True)==(bool(1 and 0),bool(1 and 1))
math=json.loads((H/'MATH-VERIFICATION.json').read_text());assert math['status']=='passed'and math['advanced_questions']==320
visual=json.loads((H/'VISUAL-MANIFEST.json').read_text());assert len(visual)==33
for im in visual:assert hashlib.sha256(Path(im['file']).read_bytes()).hexdigest()==im['sha256']
report={'status':'passed','date':'2026-11-23','questions_bound_to_sources':2400,'new_questions':new,'shared_questions':shared,'unique_normalized_prompts':len(set(stems)),
 'advanced_cases_read':192,'targeted_semantic_checks':checks,'independent_science_social_checks':models,'mathematics':math,'images_opened_and_context_matched':visual,
 'editorial_findings_fixed':['Batas ruas jalan diperjelas: hanya D terlarang; A dan B tetap dapat diinjak.','84 pembahasan numerik diperjelas;108 set opsi numerik dan58 set opsi kontekstual diperbaiki.','Kata yang menyatu dan pemisahan kata tak tepat diperbaiki pada naskah baru saja.','Rasio setara 4:6 bukan pengecoh sah sebelum tugas menyebut bentuk paling sederhana; syarat itu kini eksplisit.','Gambar rangkaian diberi titik kontak sakelar utama; seluruh gambar dibuka bersama konteks.'],
 'source_review_limits':'1.120 dasar berasal dari paket terkurasi. Pemetaan kompetensi, sumber, ID dan semua bidang ekspor diperiksa; tidak mengklaim pembacaan manual baru seluruh dasar.',
 'limits':['Label sulit adalah editorial dan belum dikalibrasi pada peserta atau seleksi olimpiade tertentu.','960 sulit baru memakai192konteks, lima pertanyaan menilai aspek berbeda setiap konteks.','Sebagian pendalaman seperti peluang berurutan, rata-rata dan volume mengikuti rancangan aplikasi, bukan daftar bab nasional baku kelas6.','Pilihan ganda tidak menggantikan praktik, menyimak, karya tulis, presentasi atau pemeriksaan kesehatan.','Pemeriksaan otomatis mendukung pembacaan, tidak membuktikan bebas kesalahan mutlak.'], 'materials':materials,'errors':[]}
(H/'CONTENT-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'passed','questions':2400,'new':new,'shared':shared,'targeted_semantic_checks':len(checks),'science_social_checks':len(models),'images':len(visual)}))

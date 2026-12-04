"""Verify live content and preserve existing grades before marking eight materials active."""
from pathlib import Path
from collections import Counter
from PIL import Image,ImageChops
import csv,json,hashlib,re,os
from build_music import ROOT,HERE,SUBJECT,BACKUP,destination,ALIGNMENT,EXPECTED_NEW
BASE=ROOT/'docs/kurikulum/kelas-05-sd/bank-soal';SUB=BASE/SUBJECT
old=json.loads((BACKUP/'before-grade5.json').read_text())
live=json.loads(Path('/tmp/sd5-musik-current-bank.json').read_text())
key=lambda q:(int(q['id']),q['subject'])
by_scope={key(q):q for q in live['questions']};old_scope={key(q):q for q in old['questions']}
fields=['id','prompt','explanation','status','content_version','fingerprint','image_json','question_difficulty','subject','grade','scope_difficulty','options','rights_status','source_note']
assert len(old_scope)==5122
for scope,q in old_scope.items():
 for field in fields:assert by_scope[scope][field]==q[field],(scope,field,'Prior Grade5 content changed')
for grade in ['sd_3','sd_4']:
 previous=json.loads((BACKUP/('before-grade'+grade[-1]+'.json')).read_text())['questions']
 current={key(q):q for q in json.loads(Path('/tmp/sd5-musik-'+grade+'-preservation.json').read_text())['questions']}
 assert len(previous)==len(current)==11200
 for q in previous:
  for field in fields:assert current[key(q)][field]==q[field],(grade,q['id'],field,'Prior content changed')

ids=[];prompts=[];fps=[];new_ids=[];shared_ids=[];images=set();refs=0;materials=[]
for n in range(1,9):
 folder=destination(SUBJECT,n);rows=list(csv.DictReader((folder/'impor.csv').open(encoding='utf-8-sig')))
 receipt=json.loads((folder/'import-receipt.json').read_text());review=json.loads((folder/'review.json').read_text())
 origin=json.loads((folder/'ASAL-BUTIR.json').read_text());digest=hashlib.sha256((folder/'impor.csv').read_bytes()).hexdigest()
 assert receipt['status']=='published'and receipt['new']==EXPECTED_NEW[n] and receipt['reused']==100-EXPECTED_NEW[n] and receipt['readback_exact_matches']==100
 assert len(rows)==len(origin)==len(receipt['question_ids'])==100
 assert digest==receipt['sha256_csv']==review['sha256_csv']
 assert Counter(r['kesulitan']for r in rows)=={'mudah':30,'sedang':30,'sulit':40}
 for row,ident,fp,source in zip(rows,receipt['question_ids'],receipt['fingerprints'],origin):
  q=by_scope[int(ident),SUBJECT];assert q['status']=='published'and q['grade']=='sd_5'
  assert q['fingerprint']==fp and q['explanation']==row['bahasan']and q['scope_difficulty']==row['tingkat']
  assert q['question_difficulty']=={'mudah':'easy','sedang':'medium','sulit':'hard'}[row['kesulitan']]
  names=[name for name in row['gambar'].split('|')if name]
  def canonical(text):
   return re.sub(r'\[GAMBAR:\s*([^\]]+)\s*\]',lambda m:'[GAMBAR:'+str(names.index(m[1].strip())+1)+']',text)
  assert q['prompt']==canonical(row['soal'])and len(q['options'])==4
  assert sum(int(o['is_correct'])for o in q['options'])==1
  for letter,option in zip('abcd',q['options']):
   assert option['option_text']==canonical(row[letter])
   assert int(option['is_correct'])==int(letter.upper()==row['kunci'])
  if source['kind']=='shared_reviewed_foundation':
   assert int(ident)==source['question_id']and fp==source['fingerprint']
   assert int(q['content_version'])==source['content_version'];shared_ids.append(int(ident))
  else:
   assert source['grade']=='sd_5'and int(q['content_version'])==1;new_ids.append(int(ident))
  bundle=json.loads(q['image_json'])if q['image_json']else None
  attachments=[bundle]+bundle.get('additional_images',[])if bundle else[]
  assert len(attachments)==len(names)
  for name,image in zip(names,attachments):
   src=folder/'gambar'/name;stored=Path('/www/study-private/lesson-images')/image['storage_key']
   assert hashlib.sha256(src.read_bytes()).hexdigest()==review['sha256_images'][name]
   assert hashlib.sha256(stored.read_bytes()).hexdigest()==image['sha256']
   with Image.open(src)as a,Image.open(stored)as b:
    assert a.size==b.size and ImageChops.difference(a.convert('RGB'),b.convert('RGB')).getbbox()is None
   images.add(image['sha256']);refs+=1
  ids.append(int(ident));prompts.append(q['prompt']);fps.append(fp)
 materials.append({'number':n,'folder':folder.name,'questions':100,'new':EXPECTED_NEW[n],'shared':100-EXPECTED_NEW[n],'exact_database_content_matches':100,'csv_sha256':digest,'question_ids':receipt['question_ids'],'alignment':ALIGNMENT[n]})
assert len(ids)==len(set(ids))==len(set(prompts))==len(set(fps))==800
assert len(set(new_ids))==360 and len(set(shared_ids))==440
assert not set(ids)&{int(q['id'])for q in old['questions']}
assert len(live['questions'])==len(by_scope)==5922
active=len({int(q['id'])for q in live['questions']if q['status']=='published'})
assert active==5875 and sum(q['status']=='draft'for q in live['questions'])==47
assert len(images)==10 and refs==10
old_counts={q['code']:int(q['published'])for q in old['grade_counts']}
counts={q['code']:int(q['published'])for q in live['grade_counts']}
for grade,count in old_counts.items():assert counts[grade]==count+(800 if grade=='sd_5'else 0)
audit={'date':'2026-11-21','status':'complete','scope':'Kelas 5 tahap 5: Seni Musik','active_materials':8,'verified_questions':800,
 'unique_question_ids':800,'unique_prompts':800,'new_question_ids':360,'shared_foundation_ids':440,'exact_database_content_matches':800,
 'difficulty':{'mudah':240,'sedang':240,'sulit':320},'new_advanced_contexts':64,
 'media':{'distinct_images':10,'new_distinct_images':8,'question_image_references':10,'source_and_stored_pixels_match':True},
 'prior_grade5_scopes_and_content_preserved':5122,'grade3_scopes_and_content_preserved':11200,'grade4_scopes_and_content_preserved':11200,
 'grade5_total_active_unique_questions':active,'grade5_prior_drafts_preserved':47,'published_grade_counts':counts,
 'errors':[],'materials':materials,'limits':['Bukan 800 butir baru: 440 dasar memakai ID bersama tanpa mengubah isi.',
 'Kesulitan belum dikalibrasi pada peserta atau dinyatakan kisi-kisi olimpiade tertentu.','Paket mengikuti delapan topik tahunan aplikasi, bukan klaim seluruh CP dua tahun Fase C tercakup.']}
(BASE/'AUDIT-TAHAP-5.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
(SUB/'AUDIT-IMPOR.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
(SUB/'VERIFIKASI.json').write_text((HERE/'MUSIC-REVIEW.json').read_text())

progress_file=ROOT/'docs/kurikulum/bank-soal-progres.csv';before=progress_file.read_bytes()
with progress_file.open(encoding='utf-8-sig',newline='')as f:
 reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
selected=[r for r in rows if r['jalur']=='inti'and r['kelas']=='kelas-05-sd'and r['mapel']==SUBJECT]
assert len(selected)==8
for row in selected:
 row['status']='aktif';folder=ROOT/row['folder'];review=json.loads((folder/'review.json').read_text())
 review.update(import_status='published',readback_exact_matches=100)
 (folder/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
 (folder/'README.md').write_text(f"""# {row['materi']} — Seni Musik kelas 5 SD

1. Materi {row['nomor_materi']}, semester {row['semester']}; [rancangan tahunan](../../../seni-musik.md).
2. **100 soal aktif:** 30 mudah, 30 sedang, 40 sulit, lengkap dengan empat opsi, satu kunci dan pembahasan.
3. **Komposisi:** {100-EXPECTED_NEW[int(row["nomor_materi"]) ]} butir dasar terkurasi dengan ID bersama serta {EXPECTED_NEW[int(row["nomor_materi"])]} soal baru kelas 5. Bagian sulit terdiri atas delapan kasus baru. Isi sumber lama tetap; tidak dibuat salinan untuk dasar yang sama.
4. [Soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [CSV impor](impor.csv), [checksum](impor.csv.sha256). Gambar ada pada naskah dan folder gambar.
5. [Data penulisan](AUTHORING.json), [asal butir](ASAL-BUTIR.json), [kurasi](KURASI.json), [review](review.json), [bukti impor](import-receipt.json).
6. [Riset dan batas cakupan](../RESEARCH.md), [pemeriksaan](../VERIFIKASI.json), [audit impor](../AUDIT-IMPOR.json). Seluruh 100 butir cocok dengan bank setelah impor.
7. Paket terbit dibekukan; koreksi berikutnya harus memakai revisi tercatat yang mempertahankan ID dan memperhatikan kelas lain pada butir bersama.
""")
tmp=progress_file.with_suffix('.csv.sd5-musik.tmp')
with tmp.open('w',encoding='utf-8',newline='')as f:
 writer=csv.DictWriter(f,fieldnames=headers);writer.writeheader();writer.writerows(rows)
assert progress_file.read_bytes()==before,'Concurrent progress update; reread before writing.'
os.replace(tmp,progress_file)
lines=['# Seni Musik — bank soal kelas 5 SD','',
 '1. **Delapan materi / 800 soal diimpor dan aktif.** Setiap materi 30 mudah, 30 sedang, 40 sulit, lengkap dengan kunci dan pembahasan.',
 '2. **360 butir baru serta 440 dasar terkurasi dengan ID bersama.** Semua 320 soal sulit baru, memakai 64 konteks. Empat puluh dasar baru menambah cakupan ekspresi, frasa, konteks alat dan dokumentasi.',
 '3. [Kurikulum tahunan](../../seni-musik.md), [riset dan kurasi](RESEARCH.md), [pemeriksaan sumber](VERIFIKASI.json), [audit bank](AUDIT-IMPOR.json).',
 '4. Sepuluh gambar berbeda dipakai pada sepuluh soal; delapan diagram baru dan dua gambar dasar. Seluruh gambar diperiksa visual dan dicocokkan dengan hasil simpan.',
 '5. Label kesulitan belum dikalibrasi pada peserta atau dinyatakan kisi-kisi lomba tertentu. Soal tertulis tidak menggantikan praktik menyimak, bernyanyi, memainkan, mencipta serta menilai musik.',
 '6. [Pedoman mutu pekerjaan berikutnya](../../../PEDOMAN-MUTU-BANK-SOAL.md). Berikutnya Seni Rupa kemudian Seni Tari kelas 5.','', '## Materi','']
for row in sorted(selected,key=lambda r:int(r['nomor_materi'])):
 folder=ROOT/row['folder'];n=int(row['nomor_materi'])
 lines.append(f"{n}. **{row['materi']}**, semester {row['semester']}: [soal dan pembahasan]({folder.name}/SOAL-DAN-PEMBAHASAN.md), [CSV]({folder.name}/impor.csv), [rincian]({folder.name}/README.md). Komposisi {EXPECTED_NEW[n]} baru dan {100-EXPECTED_NEW[n]} dasar bersama.")
(SUB/'README.md').write_text('\n'.join(lines)+'\n')
print(json.dumps({k:v for k,v in audit.items()if k not in['materials','limits']},ensure_ascii=False,indent=2))

"""Read-only content verification before updating exactly eight English progress rows."""
from pathlib import Path
from collections import Counter
from PIL import Image,ImageChops
import csv,json,hashlib,re,os
from build_english import ROOT,HERE,destination

BASE=ROOT/'docs/kurikulum/kelas-05-sd/bank-soal'
ENGLISH=BASE/'bahasa-inggris'
BACKUP=Path('/root/backups/sd5-stage2-20261120')
old=json.loads((BACKUP/'before-grade5.json').read_text())
current=json.loads(Path('/tmp/sd5-current-bank.json').read_text())
key=lambda q:(int(q['id']),q['subject'])
by_scope={key(q):q for q in current['questions']}
old_scopes={key(q):q for q in old['questions']}
assert len(old_scopes)==2722
preserved=['id','prompt','explanation','status','content_version','fingerprint','image_json','question_difficulty','subject','grade','scope_difficulty','options']
for scope,q in old_scopes.items():
 for field in preserved:assert by_scope[scope][field]==q[field],(scope,field,'Existing content changed')

ids=[];prompts=[];fingerprints=[];materials=[];images=set();image_refs=0
for n in range(1,9):
 folder=destination('bahasa-inggris',n)
 receipt=json.loads((folder/'import-receipt.json').read_text())
 review=json.loads((folder/'review.json').read_text())
 rows=list(csv.DictReader((folder/'impor.csv').open(encoding='utf-8-sig')))
 digest=hashlib.sha256((folder/'impor.csv').read_bytes()).hexdigest()
 assert receipt['status']=='published'and receipt['new']==100 and receipt['reused']==0
 assert len(receipt['question_ids'])==len(rows)==100 and receipt['readback_exact_matches']==100
 assert digest==receipt['sha256_csv']==review['sha256_csv']
 assert (folder/'impor.csv.sha256').read_text()==digest+'  impor.csv\n'
 assert Counter(row['kesulitan']for row in rows)=={'mudah':30,'sedang':30,'sulit':40}
 for row,ident,fingerprint in zip(rows,receipt['question_ids'],receipt['fingerprints']):
  q=by_scope[int(ident),'bahasa-inggris']
  assert q['status']=='published'and q['grade']=='sd_5'and int(q['content_version'])==1
  assert q['fingerprint']==fingerprint and q['explanation']==row['bahasan']
  assert q['scope_difficulty']==row['tingkat']
  assert q['question_difficulty']=={'mudah':'easy','sedang':'medium','sulit':'hard'}[row['kesulitan']]
  names=[name for name in row['gambar'].split('|')if name]
  def markers(text):
   return re.sub(r'\[GAMBAR:\s*([^\]]+)\s*\]',lambda m:'[GAMBAR:'+str(names.index(m[1].strip())+1)+']',text)
  assert q['prompt']==markers(row['soal'])
  assert len(q['options'])==4 and sum(int(o['is_correct'])for o in q['options'])==1
  for letter,option in zip('abcd',q['options']):
   assert option['option_text']==markers(row[letter])
   assert int(option['is_correct'])==int(letter.upper()==row['kunci'])
  bundle=json.loads(q['image_json'])if q['image_json']else None
  attachments=[bundle]+bundle.get('additional_images',[])if bundle else[]
  assert len(attachments)==len(names)
  for name,image in zip(names,attachments):
   src=folder/'gambar'/name;stored=Path('/www/study-private/lesson-images')/image['storage_key']
   assert hashlib.sha256(src.read_bytes()).hexdigest()==review['sha256_images'][name]
   assert hashlib.sha256(stored.read_bytes()).hexdigest()==image['sha256']
   with Image.open(src)as a,Image.open(stored)as b:
    assert a.size==b.size and ImageChops.difference(a.convert('RGB'),b.convert('RGB')).getbbox()is None
   images.add(image['sha256']);image_refs+=1
  ids.append(int(ident));prompts.append(q['prompt']);fingerprints.append(fingerprint)
 materials.append({'number':n,'folder':folder.name,'questions':100,'new':100,'reused':0,'exact_database_content_matches':100,'sha256_csv':digest,'question_ids':receipt['question_ids']})
assert len(ids)==len(set(ids))==len(set(prompts))==len(set(fingerprints))==800
assert not set(ids)&{int(q['id'])for q in old['questions']}
assert len(current['questions'])==3522 and len(images)==image_refs==8
active=sum(q['status']=='published'for q in current['questions'])
assert active==3475
old_counts={r['code']:int(r['published'])for r in old['grade_counts']}
counts={r['code']:int(r['published'])for r in current['grade_counts']}
for grade,count in old_counts.items():assert counts[grade]==count+(800 if grade=='sd_5'else 0)
audit={'date':'2026-11-20','status':'complete','scope':'Kelas 5 tahap 2: Bahasa Inggris saja','active_materials':8,'verified_questions':800,
 'new_items':800,'reused_items':0,'unique_ids':800,'unique_prompts':800,'exact_database_content_matches':800,
 'difficulty':{'mudah':240,'sedang':240,'sulit':320},'source_contexts':80,
 'media':{'distinct_images':8,'question_references':8,'source_and_stored_pixels_match':True},
 'prior_grade5_scope_rows_and_content_preserved':2722,'grade5_total_active_unique_questions':active,
 'published_grade_counts':counts,'errors':[],'materials':materials,
 'limits':['Tahap ini menyelesaikan Bahasa Inggris; Pendidikan Pancasila dan PJOK belum dibuat pada tahap ini.','Kurasi serta pemeriksaan tidak menjamin semua penafsiran; kesulitan belum dikalibrasi pada peserta.']}
(BASE/'AUDIT-TAHAP-2.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
(ENGLISH/'AUDIT-IMPOR.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
content=json.loads((HERE/'ENGLISH-REVIEW.json').read_text())
(ENGLISH/'VERIFIKASI.json').write_text(json.dumps(content,ensure_ascii=False,indent=2)+'\n')

progress_file=ROOT/'docs/kurikulum/bank-soal-progres.csv';before=progress_file.read_bytes()
with progress_file.open(encoding='utf-8-sig',newline='')as stream:
 reader=csv.DictReader(stream);headers=reader.fieldnames;rows=list(reader)
selected=[r for r in rows if r['jalur']=='inti'and r['kelas']=='kelas-05-sd'and r['mapel']=='bahasa-inggris']
assert len(selected)==8
for row in selected:
 row['status']='aktif'
 folder=ROOT/row['folder'];review=json.loads((folder/'review.json').read_text())
 review.update(import_status='published',readback_exact_matches=100)
 (folder/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
 (folder/'README.md').write_text(f"""# {row['materi']} — Bahasa Inggris kelas 5 SD

1. Materi {row['nomor_materi']}, semester {row['semester']}; mengikuti [rancangan tahunan](../../../bahasa-inggris.md).
2. **100 soal baru, telah diimpor dan aktif:** 30 mudah, 30 sedang, 40 sulit. Sepuluh konteks berbeda, empat opsi, satu kunci dan pembahasan per soal.
3. [Naskah dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [CSV impor](impor.csv), [checksum](impor.csv.sha256). Gambar tercantum pada naskah dan folder gambar.
4. [Data penulisan](AUTHORING.json), [asal butir](ASAL-BUTIR.json), [kurasi](KURASI.json), [review](review.json), [bukti impor](import-receipt.json).
5. [Riset dan catatan kurasi](../RESEARCH.md), [pemeriksaan](../VERIFIKASI.json), [audit impor](../AUDIT-IMPOR.json).
6. Seluruh prompt, opsi, kunci, pembahasan, kelas, tingkat dan media cocok dengan bank setelah impor. Paket terbit dibekukan; koreksi berikutnya harus memakai revisi tercatat yang mempertahankan ID.
""")
tmp=progress_file.with_suffix('.csv.sd5-stage2.tmp')
with tmp.open('w',encoding='utf-8',newline='')as stream:
 writer=csv.DictWriter(stream,fieldnames=headers);writer.writeheader();writer.writerows(rows)
assert progress_file.read_bytes()==before,'Concurrent progress update; reread before writing.'
os.replace(tmp,progress_file)
lines=['# Bahasa Inggris — bank soal kelas 5 SD','',
 '1. **Delapan materi / 800 soal baru, diimpor dan aktif.** Setiap materi 30 mudah, 30 sedang, 40 sulit.',
 '2. [Rancangan tahunan](../../bahasa-inggris.md), [riset dan kurasi](RESEARCH.md), [pemeriksaan](VERIFIKASI.json), [audit impor](AUDIT-IMPOR.json).',
 '3. Delapan puluh konteks asli tentang kehidupan sehari-hari. Kunci dan pembahasan diperiksa sesudah pengacakan opsi dan dicocokkan lagi dengan bank.',
 '4. Gambar asli dipakai pada delapan soal; teks tetap menjelaskan informasi utama gambar.',
 '5. Pilihan ganda tidak menggantikan produksi tulisan bebas, menyimak, atau praktik percakapan. Label sulit merupakan penilaian editorial, belum kalibrasi empiris.','', '## Materi','']
for row in sorted(selected,key=lambda r:int(r['nomor_materi'])):
 folder=ROOT/row['folder'];lines.append(f"{row['nomor_materi']}. **{row['materi']}**, semester {row['semester']}: [soal dan pembahasan]({folder.name}/SOAL-DAN-PEMBAHASAN.md), [CSV]({folder.name}/impor.csv), [rincian]({folder.name}/README.md).")
(ENGLISH/'README.md').write_text('\n'.join(lines)+'\n')
print(json.dumps({k:v for k,v in audit.items()if k not in['materials','limits']},ensure_ascii=False,indent=2))

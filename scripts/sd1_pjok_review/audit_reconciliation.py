from pathlib import Path
import json,csv,hashlib,re,collections
root=Path('/www/wwwroot/study');base=root/'docs/kurikulum/kelas-01-sd/bank-soal';db={int(q['id']):q for q in json.load(open('/tmp/sd1-current-bank.json'))};errors=[];materials=[];allids=[]
for subject,code in [('matematika','matematika'),('pendidikan-pancasila','ppkn'),('pjok','penjaskes')]:
 for f in sorted((base/subject).glob('*/impor.csv')):
  p=f.parent;receipt=json.loads((p/'import-receipt.json').read_text());review=json.loads((p/'review.json').read_text());rows=list(csv.DictReader(f.open(encoding='utf-8-sig')))
  assert len(rows)==100 and len(set(receipt['question_ids']))==100
  assert hashlib.sha256(f.read_bytes()).hexdigest()==receipt['sha256_csv']==review['sha256_csv']
  for i,(row,ident,fp)in enumerate(zip(rows,receipt['question_ids'],receipt['fingerprints']),1):
   q=db.get(ident);names=row['gambar'].split('|')if row['gambar']else[]
   def compile(t):return re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'[GAMBAR:'+str(names.index(m[1].strip())+1)+']',t)
   if not q or q['status']!='published' or q['subject']!=code or q['fingerprint']!=fp or q['prompt']!=compile(row['soal']) or q['explanation']!=row['bahasan']:errors.append([subject,p.name,i,'question mismatch']);continue
   opts=q['options'];assert len(opts)==4
   for key,o in zip('abcd',opts):
    if o['option_text']!=compile(row[key])or int(o['is_correct'])!=int(row['kunci']==key.upper()):errors.append([subject,p.name,i,'option mismatch'])
   if q['question_difficulty']!={'mudah':'easy','sedang':'medium','sulit':'hard'}[row['kesulitan']]:errors.append([subject,p.name,i,'difficulty mismatch'])
   if row['gambar']:
    im=json.loads(q['image_json']);assert im['mime_type']in['image/png','image/jpeg'];assert (Path('/www/study-private/lesson-images')/im['storage_key']).is_file()
   allids.append(ident)
  materials.append({'subject':subject,'topic':p.name,'questions':100,'exact_matches':100,'question_ids':receipt['question_ids'],'difficulty':dict(collections.Counter(row['kesulitan']for row in rows))})
assert len(allids)==len(set(allids))==2400 and not errors,errors
report={'date':'2026-11-17','status':'complete','scope':'Rekonsiliasi Matematika, Pendidikan Pancasila, dan PJOK kelas 1; bukan kurasi ulang seluruh mapel lama.','materials':24,'verified_questions':2400,'active_questions_grade1':len({q['id']for q in db.values()if q['status']=='published'}),'new_published_questions':1312,'math':{'published_unique':800,'retained':768,'duplicate_csv_rows_replaced':32,'latest_reported_question_correction_preserved':6936},'pancasila':{'published_unique':800,'retained':320,'template_duplicates_kept_archived':480,'individually_authored_replacements':480},'pjok':{'published_unique':800,'materials':8,'images':8,'structural_errors':0,'clarified_contexts_in_materials_03_to_08':106,'individually_rewritten_hard_questions':280,'hard_revision_materials':7,'hard_revision_exact_readbacks':280},'repair_during_import':{'image_reencoding_duplicates_created':68,'duplicates_archived':68,'original_question_ids_preserved':True,'media_reuse_added_before_conversion':True},'limitations':['Soal PJOK menilai pengetahuan dan penalaran; penilaian praktik memerlukan pengamatan langsung.','Sulit pada Pendidikan Pancasila dan PJOK adalah tantangan penalaran internal sesuai fase, bukan klaim olimpiade nasional.'],'errors':errors,'material_details':materials}
(base/'AUDIT-REKONSILIASI-20261117.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items()if k!='material_details'},ensure_ascii=False))
(base/'README.md').write_text('# Bank soal kelas 1 SD\n\n1. Bank aktif saat pemeriksaan 17 November 2026: **10.400 soal unik**.\n2. Rekonsiliasi tiga mapel: **Matematika 800**, **Pendidikan Pancasila 800**, **PJOK 800**.\n3. [Laporan rekonsiliasi dan ID soal](AUDIT-REKONSILIASI-20261117.json).\n4. Matematika: 32 baris duplikat diganti; 768 soal unik lama dan koreksi terkini dipertahankan.\n5. Pendidikan Pancasila: 480 soal pengulangan tetap diarsipkan dan diganti 480 soal baru; 320 soal lama dipertahankan.\n6. PJOK: 800 soal diimpor dan diaktifkan. Pemeriksaan akhir mengganti 280 soal sulit di tujuh materi yang masih memakai keluarga jawaban berulang; ID soal/opsi dipertahankan. [Audit revisi sulit](pjok/AUDIT-SULIT-20261117.json).\n7. Setiap materi memuat `impor.csv`, `SOAL-DAN-PEMBAHASAN.md`, `review.json`, `import-receipt.json`, dan gambar yang dipakai menurut manifest.\n8. Saat rekonsiliasi gambar sempat terbentuk 68 salinan soal Matematika; semuanya sudah diarsipkan. Identitas soal lama dipertahankan dan media identik kini dipakai ulang sebelum konversi.\n')

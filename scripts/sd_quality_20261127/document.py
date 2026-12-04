"""Readable evidence and class/subject review exports; no reporter data is published."""
from pathlib import Path
from collections import defaultdict,Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1];B=Path('/root/backups/sd-quality-20261127');OUT=ROOT/'docs/kurikulum/audit-mutu-sd/2026-11-27';assert not(OUT/'VERIFIKASI.json').exists(),'Final audit frozen';OUT.mkdir(parents=True,exist_ok=True)
P=json.loads((HERE/'REVISION-PLAN.json').read_text());J=json.loads((HERE/'APPLY-RECEIPT.json').read_text());R=json.loads((HERE/'RECONCILED.json').read_text());T=json.loads((HERE/'AFTER-TRIAGE.json').read_text());BEF=json.loads((B/'before.json').read_text());AFT=json.loads((B/'after.json').read_text());before={int(q['id']):q for q in BEF['questions']};after={int(q['id']):q for q in AFT['questions']};E={e['id']:e for e in P['entries']}
assert J['status']=='published_revisions'and R['source_rows_verified']==400 and not T['flags']and not T['image_integrity_errors']
# Add links to current catalogs without rewriting historical stage totals or progress rows.
backupfiles=B/'catalogs';backupfiles.mkdir(mode=0o700,exist_ok=True)
catalogs=[ROOT/'docs/kurikulum/bank-soal-progres.md',ROOT/'docs/kurikulum/bank-soal-progres.csv',ROOT/'docs/kurikulum/kelas-01-sd/bank-soal/README.md',ROOT/'docs/kurikulum/kelas-02-sd/bank-soal/README.md',ROOT/'docs/kurikulum/kelas-05-sd/bank-soal/README.md',ROOT/'docs/kurikulum/kelas-06-sd/bank-soal/README.md']
for p in catalogs:
 dst=backupfiles/p.name if p.name.startswith('bank-soal-progres')else backupfiles/(p.parents[1].name+'-README.md');assert not dst.exists(),'Catalog backup exists';shutil.copyfile(p,dst);dst.chmod(0o600)
exports=defaultdict(list)
for e in P['entries']:
 q=after[e['id']];s=q['scopes'][0];exports[(s['grade'],s['subject'],q['status'])].append((q,e))
HEADERS=['mapel','kelas','tingkat','soal','a','b','c','d','kunci','bahasan','gambar','kesulitan'];exportrecords=[]
for (grade,subject,status),items in sorted(exports.items()):
 folder=OUT/('kelas-'+grade[3:].zfill(2)+'-sd')/subject;folder.mkdir(parents=True,exist_ok=True);rows=[];md=[f'# {subject.replace("-"," ").capitalize()} — kelas {grade[3:]} SD','',('Soal aktif sesudah revisi.'if status=='published'else'Soal lama yang dinonaktifkan sementara. Berkas ini untuk peninjauan, bukan paket siap diaktifkan.'),'']
 for number,(q,e)in enumerate(items,1):
  bundle=json.loads(q['image_json'])if q['image_json']else None;ims=([bundle]+bundle.get('additional_images',[]))if bundle else[];names=[]
  for j,im in enumerate(ims,1):
   name=str(q['id'])+'-'+str(j)+('.png'if im['mime_type']=='image/png'else'.jpg');src=Path('/www/study-private/lesson-images')/im['storage_key'];dest=folder/'gambar'/name;dest.parent.mkdir(exist_ok=True);assert hashlib.sha256(src.read_bytes()).hexdigest()==im['sha256'];shutil.copyfile(src,dest);names.append(name)
  def markers(t):return re.sub(r'\[GAMBAR:(\d+)\]',lambda m:'[GAMBAR: '+names[int(m[1])-1]+']',t)
  prompt=markers(q['prompt']);opts=[markers(o['option_text'])for o in q['options']];key='ABCD'[next(i for i,o in enumerate(q['options'])if int(o['is_correct']))]
  row=dict(zip(HEADERS,[subject,grade,s['difficulty'],prompt,*opts,key,q['explanation'],'|'.join(names),{'easy':'mudah','medium':'sedang','hard':'sulit',None:''}[q['question_difficulty']]]));rows.append(row)
  def media(t):return re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'\n\n![Ilustrasi soal](gambar/'+m[1].strip()+')\n\n',t)
  md += [f'## {number}. ID {q["id"]} — versi {q["content_version"]}','',f'1. Status: {status}.',f'2. Alasan tindakan: {e["reason"]}','',media(prompt),'']+[f'{c.upper()}. {media(row[c])}'for c in'abcd']+['',f'**Kunci: {key}.** '+(q['explanation']or'Pembahasan sumber lama kosong; soal tetap draft untuk ditinjau.'),'']
 name='soal-aktif'if status=='published'else'soal-draf'
 with(folder/(name+'.csv')).open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=HEADERS);w.writeheader();w.writerows(rows)
 (folder/(name+'.md')).write_text('\n'.join(md));meta={'grade':grade,'subject':subject,'status':status,'questions':len(items),'question_ids':[int(q['id'])for q,_ in items],'versions':[int(q['content_version'])for q,_ in items],'csv_sha256':hashlib.sha256((folder/(name+'.csv')).read_bytes()).hexdigest(),'native_receipt':'../../BUKTI-REVISI.json','note':'CSV is a review export. The versioned update has already been applied; draft exports must not be activated as a batch.'};(folder/(name+'.json')).write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n');exportrecords.append(dict(meta,folder=str(folder.relative_to(OUT)),csv=name+'.csv',readable=name+'.md'))
for name,dest in [('APPLY-RECEIPT.json','BUKTI-REVISI.json'),('SEMANTIC-REVIEW.json','KURASI-TERARAH.json'),('TRIAGE.json','PENYARINGAN-SEBELUM.json'),('AFTER-TRIAGE.json','PENYARINGAN-SESUDAH.json'),('RESEARCH.json','SUMBER.json'),('DUPLICATE-DECISIONS.json','KEPUTUSAN-DUPLIKASI.json'),('SUBJECT-SAMPLE.json','SAMPEL-LINTAS-MAPEL.json')]:shutil.copyfile(HERE/name,OUT/dest)
counts=[]
for grade in['sd_1','sd_2','sd_3','sd_4','sd_5','sd_6']:
 q=[q for q in AFT['questions']if q['status']=='published'and any(s['grade']==grade for s in q['scopes'])];scopes=sum(s['grade']==grade for item in q for s in item['scopes']);counts.append({'grade':grade,'active_unique':len(q),'active_scopes':scopes})
initial=set(P['legacy_level_ids_reviewed'])|{18408,18412,18414,18416,18430};dups=json.loads((HERE/'DUPLICATE-DECISIONS.json').read_text());retired={int(i)for g in dups for i in g['retired']}
audit={'date':'2026-11-27','status':'complete','scope':'Global structural/media screening plus targeted semantic corrections, legacy duplicate and level review; not a new manual reading of every SD question.','bank_unique_before':len(before),'bank_unique_after':len(after),'published_unique_before':sum(q['status']=='published'for q in before.values()),'published_unique_after':sum(q['status']=='published'for q in after.values()),'versioned_revisions':179,'revised_active':34,'new_drafts':145,'new_question_ids':0,'deleted_question_ids':0,'unrelated_questions_preserved':52222,'source_packages_verified':4,'source_rows_verified':400,'original_drafts_preserved':{'sd_2':120,'sd_5':47},'current_drafts':{'sd_2':265,'sd_5':47},'duplicate_groups':90,'strict_same_option_groups':34,'duplicate_retirement_ids':sorted(retired),'level_review_ids':sorted(initial),'quarantine_ids':P['quarantine_ids'],'all_original_option_ids_and_key_positions_preserved':True,'all_original_scopes_and_media_preserved':True,'reports':{'open_before':0,'open_after':0,'previous_resolved':1,'status_history_preserved':True,'external_messages_sent':0},'current_grade_counts':counts,'exports':exportrecords,'limits':P['limits']+['52legacy level candidates were read against the local class2curriculum; unfamiliar or unsupported material is held for review rather than silently reassigned.','432class4cross-subject references are compatible IPAS/enrichment mappings;25samples read. Different subject scopes sharing one ID are not automatically duplicates.','Case-sensitive options preserve capitalization tasks;354baseline and290current exact-arithmetic expressions checked with Indonesian thousands separators.','No new whole-interface, user-trial calibration or full manual audit of51,683baseline active questions is claimed.']}
(OUT/'HASIL-AUDIT.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
lines=['# Audit mutu bank soal SD — 27 November 2026','',
'1. **Selesai: 34 soal aktif diperbaiki dan 145 soal lama dinonaktifkan sementara sebagai draft.** Tidak ada ID dihapus atau soal baru ditambahkan. Seluruh 179 tindakan memakai penyimpanan native, versi isi bertambah satu, dan hasil baca balik sesuai.',
'2. Perbaikan aktif: 21 Bahasa Indonesia kelas 1, 11 Matematika kelas 2, satu Bahasa Inggris kelas 2 dan satu Koding/KA Pradasar kelas 5. Bahasa diperjelas, pembuka monoton dihilangkan, model pertumbuhan/jam diperbaiki dan pembahasan kosong dilengkapi. Arti kunci serta posisi pilihan benar tetap.',
'3. Penahanan sementara: 135 Matematika dan 10 IPA lama kelas 2, karena pengulangan atau perlu peninjauan jenjang. Dari 90 kelompok pertanyaan/kunci/media berulang, 34 juga mempunyai opsi sama setelah normalisasi tanda baca; kelompok lain berbeda pengecoh. Kasus di luar jenjang ditahan seluruhnya, bukan dipaksakan tetap aktif.',
'4. **Paket kurikulum 100 soal per materi tetap utuh.** Empat paket sumber yang memuat revisi disamakan dengan database: 400/400 baris sesuai. Naskah baca, CSV, checksum, manifest asal dan bukti revisi diperbarui. Naskah mentah awal serta laporan tahap lama tetap menjadi riwayat.',
'5. Sebanyak 47 draft kelas 5 dan 120 draft lama kelas 2 tetap dipertahankan; metadata sumbernya menyatakan pending_review. Audit ini tidak mengaktifkan atau mengganti status sumbernya. Kini kelas 2 memiliki 265 draft termasuk 145 yang baru ditahan.',
'6. Penyaringan sebelum tindakan mencakup 51.683 soal unik aktif: 51.466 pilihan ganda dan 217 uraian. Pemeriksaan sesudah tindakan mencakup 51.538 aktif, tanpa pembahasan kosong, opsi identik peka huruf besar-kecil, jumlah kunci tidak sah, penanda gambar rusak, konflik kunci identik atau kegagalan hitungan pada ekspresi yang berhasil diurai.',
'7. Pemeriksaan gambar: 1.195 berkas sebelum dan 1.193 yang masih dipakai soal aktif sesudah tindakan lolos hash, ukuran dan dekode. Seluruh media serta cakupan soal tetap; berkas yang tak lagi dipakai soal aktif tidak dihapus. Gambar balon/pisang dan soal negatif dibuka pada pembacaan terarah.',
'8. Tidak ada laporan pengguna yang masih terbuka. Satu laporan lama telah resolved dan koreksinya dipertahankan. Tidak ada pesan atau notifikasi eksternal dikirim.',
'9. Penyaringan struktural mencakup seluruh bank SD, sedangkan pembacaan semantik dilakukan terarah pada temuan serta 25 sampel dari 432 referensi kelas 4 yang dipakai bersama IPAS/pengayaan. Ini bukan klaim semua soal telah dibaca ulang manual atau bebas kesalahan mutlak.',
'10. Berikutnya disarankan mulai Matematika, Bahasa Indonesia dan IPA kelas 7 dengan riset Fase D. Catatan audit ini menjadi acuan untuk koreksi SD berikutnya bila ada laporan atau bukti baru.','','## Berkas pemeriksaan','']
for i,e in enumerate(exportrecords,1):lines.append(f'{i}. Kelas {e["grade"][3:]} — {e["subject"]}, {e["questions"]} {e["status"]}: [soal/kunci/pembahasan]({e["folder"]}/{e["readable"]}), [CSV]({e["folder"]}/{e["csv"]}).')
lines+=['','## Bukti dan batas','',
'1. [Hasil audit](HASIL-AUDIT.json), [bukti revisi native](BUKTI-REVISI.json), [kurasi terarah](KURASI-TERARAH.json), [verifikasi akhir](VERIFIKASI.json).',
'2. [Penyaringan sebelum](PENYARINGAN-SEBELUM.json), [sesudah](PENYARINGAN-SESUDAH.json), [keputusan pengulangan](KEPUTUSAN-DUPLIKASI.json), [sampel lintas mapel](SAMPEL-LINTAS-MAPEL.json).',
'3. [Panduan resmi Matematika 2025](https://repositori.kemendikdasmen.go.id/33608/1/5.%20Final%20Panduan%20Mata%20Pelajaran%20Matematika_12_09_2025_Revisi%203.pdf), bagian Fase A, hasil ekstraksi sekitar baris 684–719: intuisi bilangan sampai 100, operasi konkret sampai 20, setengah/seperempat, pengukuran dan posisi. Rancangan kelas 2 aplikasi juga dibaca; nominal mata uang tidak otomatis dinilai salah jenjang hanya karena besar. [Hash dan ruang baca](SUMBER.json).',
'4. [Kurikulum Matematika kelas 2](../../kelas-02-sd/matematika.md), [Bahasa Indonesia kelas 1](../../kelas-01-sd/bahasa-indonesia.md), [Bahasa Inggris kelas 2](../../kelas-02-sd/bahasa-inggris.md), [pedoman mutu](../../PEDOMAN-MUTU-BANK-SOAL.md).',
'5. Pemeriksa hitungan menjaga pemisah ribuan Indonesia: 1.000 berarti seribu dalam soal terkait. Persamaan cerita, gambar, elipsis, cakupan usia serta bahasa tetap memerlukan pembacaan sesuai konteks. Huruf besar-kecil tidak disamakan pada soal yang memang menguji kapitalisasi.',
'6. Kelas 4 tetap 11.200 cakupan materi dengan 10.768 ID unik, karena 432 ID dipakai bersama IPAS dan pengayaan. Kelas 6 tetap 12.000 ID unik aktif; audit tidak mengubah pertanyaan kelas 3, 4 atau 6.','','## Jumlah unik aktif per kelas','']
for i,c in enumerate(counts,1):lines.append(f'{i}. Kelas {c["grade"][3:]} SD: {c["active_unique"]:,} ID unik aktif; {c["active_scopes"]:,} cakupan kelas/mapel.'.replace(',', '.'))
(OUT/'README.md').write_text('\n'.join(lines)+'\n')
# Only append a bounded audit section; preserve all existing progress/history text.
marker='sd-quality-20261127'
for p in [q for q in catalogs if q.suffix=='.md']:
 old=p.read_bytes();assert marker.encode()not in old
 if p.name=='bank-soal-progres.md':link='audit-mutu-sd/2026-11-27/README.md'
 else:link='../../audit-mutu-sd/2026-11-27/README.md'
 addition=f'''\n\n<!-- {marker} -->

## Audit mutu SD — 27 November 2026

1. Audit global struktur/media dan kurasi terarah selesai: 34 soal aktif diperbaiki, 145 soal lama kelas 2 ditahan sebagai draft; ID, posisi kunci, media dan cakupan dipertahankan.
2. Paket kurikulum 100 soal per materi tetap utuh. Empat paket sumber diperbarui dengan bukti revisi; 400 baris cocok dengan database. Sebanyak 47 draft lama kelas 5 tetap draft.
3. Kelas 2 kini 11.980 ID unik aktif; kelas 5 tetap 12.275 dan kelas 6 tetap 12.000. Kelas 4 memiliki 11.200 cakupan/10.768 ID unik karena penggunaan bersama lintas IPAS/pengayaan.
4. [Rincian soal, alasan tindakan dan bukti audit]({link}). Penyaringan struktural bukan kurasi manual baru seluruh bank. Selanjutnya tiga mapel prioritas kelas 7: Matematika, Bahasa Indonesia dan IPA.

<!-- /{marker} -->
'''
 p.write_bytes(old.rstrip()+addition.encode())
print(json.dumps({'documented':str(OUT.relative_to(ROOT)),'review_export_groups':len(exportrecords),'active_rows_exported':34,'draft_rows_exported':145,'grade_counts':counts},ensure_ascii=False))

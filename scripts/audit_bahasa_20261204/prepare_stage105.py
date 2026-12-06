"""Digest-bound editorial revision of SD2 listening items, all existing audio unchanged."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-105';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def sha_text(t):return hashlib.sha256(t.encode()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-02-sd/bank-soal/bahasa-indonesia/01-menyimak-cerita-dan-menemukan-tokoh'
F=ROOT/folder
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
assert packet['exact_published_matches']==100 and not packet['unmatched_numbers'] and len(set(packet['ids']))==100
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=F/'impor.csv';assert sha(path)==packet['csv_sha256']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
storyfile=F/'teks-final.json';manifestfile=F/'audio-final-manifest.json';smallfile=F/'transkripsi-final.json';mediumfile=F/'transkripsi-pemeriksaan-medium.json';reviewfile=F/'review-audio-final.json'
stories=json.loads(storyfile.read_text())['items'];audio=json.loads(manifestfile.read_text());small=json.loads(smallfile.read_text());medium=json.loads(mediumfile.read_text());review=json.loads(reviewfile.read_text())
assert len(stories)==len(audio['records'])==len(small['records'])==100 and len(medium['records'])==28
assert review['semantic_transcript_review_completed'] and review['sha256_audio_manifest']==sha(manifestfile) and review['sha256_transcripts_small']==sha(smallfile) and review['sha256_transcripts_medium']==sha(mediumfile) and audio['source_json_sha256']==sha(storyfile)==review['source_json_sha256']
medium_by={x['number']:x for x in medium['records']}
authored=[]
for line in(HERE/'bi2-01.txt').read_text().splitlines():
 v=line.split('|');assert len(v)==6;n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert len(wrongs)==3 and len(set([answer,*wrongs]))==4
 authored.append(dict(number=n,skill=skill,prompt=prompt,answer=answer,wrong=wrongs,explanation=why))
assert [a['number']for a in authored]==list(range(1,101)) and len({a['prompt']for a in authored})==100
entries=[];newrows=[];records=[];slots=[]
revised_media=F/'rekaman-revisi-20261204';revised_media.mkdir(exist_ok=True)
for a,r,ident,s,m,t in zip(authored,rows,packet['ids'],stories,audio['records'],small['records']):
 n=a['number'];assert n==s['number']==m['number']==t['number']
 q=qs[ident];assert q['status']=='published'and len(q['scopes'])==1 and q['rights_status']=='owned' and q['scopes'][0]['grade']=='sd_2' and q['scopes'][0]['subject']=='bahasa-indonesia'
 assert not r['gambar']and not q['image_json'] and q['prompt']==r['soal'].strip() and q['explanation']==r['bahasan'].strip()
 assert q['prompt']==s['prompt']+'\n[SUARA:'+m['audio_sha256']+']'
 assert q['explanation']==s['explanation'] and [o['option_text']for o in q['options']]==[r[c]for c in'abcd']==[s['options'][c]for c in'ABCD']
 assert r['kunci']==s['key'] and r['kesulitan']==s['difficulty']==m['difficulty']==('mudah'if n<=30 else 'sedang'if n<=60 else 'sulit')
 correct='ABCD'.index(r['kunci']);assert int(q['options'][correct]['is_correct'])==1
 h=m['audio_sha256'];assert re.fullmatch('[0-9a-f]{64}',h) and t['audio_sha256']==h and sha_text(s['story'])==s['story_sha256']==m['story_sha256']==t['story_sha256'] and t['story']==s['story']
 med=medium_by.get(n);assert med is None or med['audio_sha256']==h and med['story_sha256']==s['story_sha256']
 local=F/'rekaman-final'/(h+'.mp3');native=ROOT/'assets/question-audio'/(h+'.mp3');dest=revised_media/(h+'.mp3')
 assert local.is_file()and native.is_file()and sha(local)==sha(native)==h and local.stat().st_size==m['bytes']
 if dest.exists():assert sha(dest)==h
 else:shutil.copyfile(local,dest)
 assert sha(dest)==h
 options=a['wrong'].copy();options.insert(correct,a['answer'])
 prompt=a['prompt']+'\n[SUARA:'+h+']'
 # Never change a listening stimulus without a new validated recording. All original stories retained.
 assert prompt!=q['prompt'] or options!=[o['option_text']for o in q['options']] or a['explanation']!=q['explanation']
 e=dict(id=ident,number=n,competency=a['skill'],old=q,new_prompt=prompt,new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=False,reason='Pertahankan cerita dan rekaman yang sudah tersedia; perjelas pertanyaan, pengecoh, rujukan tokoh dan pembahasan sesuai bukti cerita.')
 entries.append(e);nr=r.copy();nr.update(soal=prompt,bahasan=a['explanation'])
 for c,text in zip('abcd',options):nr[c]=text
 newrows.append(nr)
 records.append(dict(number=n,id=ident,story=s['story'],story_sha256=s['story_sha256'],audio_sha256=h,source_bytes=m['bytes'],seconds=m['seconds'],small_transcript=t['transcript'],small_similarity=t['similarity'],small_changes=t['changes'],medium_transcript=med['transcript'] if med else None,medium_changes=med['changes'] if med else None,local_copy_sha256=sha(dest),native_sha256=sha(native),retained_audio=True))
 slots.append(dict(number=n,authored_number=n,difficulty=r['kesulitan'],audio_retained=True))
assert len(set(rec['audio_sha256']for rec in records))==100
save(stage/'AUDIO-RETAINED.json',dict(status='source_and_native_hashes_verified_existing_audio',source_json_sha256=sha(storyfile),source_manifest_sha256=sha(manifestfile),source_transcripts_small_sha256=sha(smallfile),source_transcripts_medium_sha256=sha(mediumfile),old_review_sha256=sha(reviewfile),human_listening_claim=False,records=records))
save(stage/'ORDERING.json',dict(note='Source/draft same 30/30/40 and same audio/row identities',slots=slots))
for f in F.iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-105-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='105',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in F.iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'bi2-01.txt'),ordering_sha256=sha(stage/'ORDERING.json'),retained_audio_sha256=sha(stage/'AUDIO-RETAINED.json'),questions=100,entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,
findings='All 100 original stories, stems, options, keys, explanations and small recognition differences read, all 28 medium transcripts read, revised questions individually authored and checked against the same story. Preserved existing 100 distinct MP3s with source-story, native and local SHA256 evidence. #26 tests choice of person rather than exact syllable pelangi; #37 tests task rather than Tia pronunciation, #41 role-based instead of exact Tio sound, #61 changed position without requiring rack articulation. #36 time not overclaimed, #42 unnamed actor, #60 ownership not assumed, #74 pronouns, #87 strongest performance evidence, #98 roles and hat colors. No human listening claim. Source narratives not modified.',
audio={'source_audio_retained':100,'manifest_sha256':sha(stage/'AUDIO-RETAINED.json'),'source_and_native_files_verified':True,'source_transcript_records_reviewed':100,'medium_transcript_records_reviewed':28,'human_listening_claim':False},images={'source_image_references':0,'new_images':0},
research={'curriculum_path':'docs/kurikulum/kelas-02-sd/bahasa-indonesia.md','url':'https://kurikulum.kemendikdasmen.go.id/file/panduan/dokumen/4.%20Panduan%20Mata%20Pelajaran%20Bahasa%20Indonesia_16_09_2025_Revisi%203.pdf','pdf_sha256':sha(BACK/'rujukan-bahasa.pdf'),'actually_read':'Official Fase A lines683–729 aural narratives and conversation; local semester1 unit01. Original research/QA preserved as evidence.'},
difficulty_alignment={'status':'reviewed','draft_tiers':'30 direct aural details and roles;30 paired roles, possession, sequence and direct evidence;40 multi-step relations, pronouns, changes, inference and limits','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 existing questions, 100 original stories and original audio retained. No new database questions.','IDs, option IDs, key positions, scopes, status and difficulty tags preserved.','Audio verification via digest/source/ASR; no human listening or subjective pronunciation certification.','Difficulty editorial, not empirical competition calibration.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'105','questions':100,'retained_audio':len(records),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))

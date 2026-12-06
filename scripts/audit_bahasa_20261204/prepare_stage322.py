"""Digest-bound revision of 100 grade-4 listening items. Keep all 20 audio stimuli."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil,subprocess
H=Path(__file__).resolve().parent;ROOT=H.parents[1];BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204';S=H/'stage-322';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def sha_text(t):return hashlib.sha256(t.encode()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-04-sd/bank-soal/bahasa-indonesia/05-menyimak-paparan-dan-mencatat-informasi';F=ROOT/folder
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
assert packet['exact_published_matches']==100 and not packet['unmatched_numbers'] and len(set(packet['ids']))==100
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=F/'impor.csv';assert sha(path)==packet['csv_sha256']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);rows=list(reader);headers=reader.fieldnames
manifest=F/'audio-manifest.json';smallfile=F/'transkripsi-small.json';mediumfile=F/'transkripsi-medium.json';reviewfile=F/'AUDIO-REVIEW.json';transcriptfile=F/'TRANSKRIP-PAPARAN.md'
audio=json.loads(manifest.read_text());small=json.loads(smallfile.read_text());medium=json.loads(mediumfile.read_text());review=json.loads(reviewfile.read_text())
assert len(audio['records'])==len(small['records'])==20 and len(medium['records'])==10
assert review['question_count']==100 and review['recording_count']==20 and review['status']=='passed' and review['human_auditory_review'] is False
small_by={x['case']:x for x in small['records']};medium_by={x['case']:x for x in medium['records']}
mp={};media=[]
for m in audio['records']:
 c=m['case'];h=m['audio_sha256'];t=small_by[c];med=medium_by.get(c)
 assert re.fullmatch('[0-9a-f]{64}',h) and h==t['audio_sha256'] and sha_text(m['story'])==m['story_sha256']==t['story_sha256'] and m['story']==t['story']
 assert med is None or med['audio_sha256']==h and med['story_sha256']==m['story_sha256'] and med['story']==m['story']
 assert m['story'] in transcriptfile.read_text() and f'rekaman/{h}.mp3' in transcriptfile.read_text()
 local=F/'rekaman'/(h+'.mp3');native=ROOT/'assets/question-audio'/(h+'.mp3')
 assert local.is_file() and native.is_file() and sha(local)==sha(native)==h and local.stat().st_size==m['bytes']
 subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(local),'-f','null','-'],check=True,capture_output=True)
 rec=dict(case=c,story=m['story'],story_sha256=m['story_sha256'],audio_sha256=h,source_bytes=m['bytes'],seconds=m['seconds'],small_transcript=t['transcript'],small_similarity=t['similarity'],small_changes=t['changes'],medium_transcript=med['transcript']if med else None,medium_changes=med['changes']if med else None,local_copy_sha256=sha(local),native_sha256=sha(native),decode_passed=True,retained_audio=True)
 assert h not in mp;mp[h]=rec;media.append(rec)
draft={}
for l in(H/'indonesia4-05.txt').read_text().splitlines():
 v=l.split('|');assert len(v)==6;n,skill,prompt,answer,wrong,why=v;n=int(n)
 wrongs=wrong.split('~');assert n not in draft and len(wrongs)==3 and len(set([answer,*wrongs]))==4
 draft[n]=dict(skill=skill,prompt=prompt.strip(),answer=answer,wrong=wrongs,explanation=why)
assert set(draft)==set(range(1,101))
entries=[];newrows=[];slots=[];refs=[]
for n,(r,ident)in enumerate(zip(rows,packet['ids']),1):
 q=qs[ident];assert q['status']=='published'and q['rights_status']=='owned'and {(s['grade'],s['subject'])for s in q['scopes']}=={('sd_4','bahasa-indonesia')}
 assert not r['gambar']and not q['image_json']and q['prompt']==r['soal'].strip() and q['explanation']==r['bahasan'].strip() and [o['option_text']for o in q['options']]==[r[c]for c in 'abcd']
 correct='ABCD'.index(r['kunci']);assert int(q['options'][correct]['is_correct'])==1 and r['kesulitan']==('mudah'if n<=30 else 'sedang'if n<=60 else 'sulit')
 matches=re.findall(r'\[SUARA:([0-9a-f]{64})\]',q['prompt']);assert len(matches)==1 and matches[0]in mp;h=matches[0]
 c=mp[h]['case'];assert c==((n-1)//6+1 if n<=60 else (n-61)//4+11)
 a=draft[n];options=a['wrong'].copy();options.insert(correct,a['answer']);prompt=a['prompt']+'\n[SUARA:'+h+']'
 e=dict(id=ident,number=n,action='revise',competency=a['skill'],old=q,new_prompt=prompt,new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=False,reason='Pertahankan rekaman asli; pertanyaan, pengecoh, hubungan informasi dan pembahasan dirancang ulang sesuai isi paparan.')
 assert prompt!=q['prompt']or options!=[o['option_text']for o in q['options']]or a['explanation']!=q['explanation']
 entries.append(e);nr=r.copy();nr.update(soal=prompt,bahasan=a['explanation'])
 for k,t in zip('abcd',options):nr[k]=t
 newrows.append(nr)
 refs.append(dict(number=n,id=ident,case=c,audio_sha256=h,story_sha256=mp[h]['story_sha256'],retained_audio=True))
 slots.append(dict(number=n,difficulty=r['kesulitan'],action='revise',audio_retained=True))
assert len({e['new_prompt']for e in entries})==100 and Counter(x['case']for x in refs)=={c:6 if c<=10 else 4 for c in range(1,21)}
save(S/'AUDIO-RETAINED.json',dict(status='source_and_native_hashes_verified_existing_audio',source_manifest_sha256=sha(manifest),source_transcripts_small_sha256=sha(smallfile),source_transcripts_medium_sha256=sha(mediumfile),source_transcript_markdown_sha256=sha(transcriptfile),old_review_sha256=sha(reviewfile),human_listening_claim=False,records=refs,unique_recordings=media,unique_recording_count=20))
save(S/'ORDERING.json',dict(source_row_order_retained=True,slots=slots))
for p in F.iterdir():
 if not p.is_file():continue
 dest=BACK/'stage-322-files'/p.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(p)
 else:shutil.copyfile(p,dest);dest.chmod(0o600)
# Ensure no source alias shares these IDs.
assert not any(set(p['ids'])&set(packet['ids'])for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']!=packet['csv'])
plan=dict(stage='322',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in F.iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(H/'indonesia4-05.txt'),ordering_sha256=sha(S/'ORDERING.json'),retained_audio_sha256=sha(S/'AUDIO-RETAINED.json'),questions=100,entries=entries,alias_sources=[])
save(S/'PLAN.json',plan)
with(S/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(S/'PLAN.json'),questions_read=100,questions_reauthored=100,questions_retained=0,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,
findings='All 100 original stems, options, keys and explanations read; all 20 original scripts, 20 small ASR and 10 medium ASR records read. Retain all 20 audio stimuli, exact hashes and 100 references. #11 small-ASR missing final sentence and #19 small-ASR tampak vs tanpa resolved in original medium ASR; #1/5 aula, #2 Sabtu, #4 mendampingi, #8 massa, #10 meringkas, #20 berjarak spelling variations consistent with context. Reauthor all 100 questions with related distractors; hard questions require multiple evidence pieces, changed quantities, chronology and precise summaries. Old shuffled-position references #35/53/64/72/73/79/88/95/96/99 removed. Paparan5 observation of emergency workers only; no operational instructions. Paparan18 supervised toy exercise signals only. No claim human listening or live browser playback.',
audio={'source_audio_retained':100,'unique_recordings':20,'manifest_sha256':sha(S/'AUDIO-RETAINED.json'),'source_and_native_files_verified':True,'source_transcript_records_reviewed':20,'medium_transcript_records_reviewed':10,'ffmpeg_decodes':20,'human_listening_claim':False},images={'source_image_references':0,'new_images':0},
research={'curriculum_path':'docs/kurikulum/kelas-04-sd/bahasa-indonesia.md','source':'Local semester2 topic1 Fase B and original packet README/audio review. Original cited official 2025 Bahasa Indonesia guide, no claim latest legal standard.','support_sources':['https://repositori.kemendikdasmen.go.id/33598/1/4.%20Panduan%20Mata%20Pelajaran%20Bahasa%20Indonesia_16_09_2025_Revisi%203.pdf']},
difficulty_alignment={'status':'reviewed','draft_tiers':'30 direct aural facts,30 relations and context,40 evidence, multistep inference, synthesis and careful evaluation','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 unique IDs, 20 original audio recordings and 100 original references verified. No shared alias rows.','No human-auditory certification; source/native SHA-256, original ASR transcripts and current decode/render checks.','Editorial difficulty, not empirical competition calibration.'])
save(S/'REVIEW.json',review)
print(json.dumps({'stage':'322','questions':100,'revised':100,'unique_recordings':20,'plan_sha256':sha(S/'PLAN.json')}))

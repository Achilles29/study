"""Seal the individually authored/re-read Music1 material04 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-44';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/seni-musik/04-kuat-lemah-bunyi'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
assert packet['exact_published_matches']==100 and len(packet['ids'])==len(set(packet['ids']))==100 and None not in packet['ids']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
audio=json.loads((stage/'AUDIO.json').read_text())
assert audio['authored_sha256']==sha(HERE/'sm1-04.txt') and len(audio['records'])==14
qc=json.loads((stage/'AUDIO-REVIEW.json').read_text())
assert qc['status']=='decoded_answer_reference_verified' and qc['audio_manifest_sha256']==sha(stage/'AUDIO.json')
by_number={r['number']:r for r in audio['records']}
authored=[]
for line in(HERE/'sm1-04.txt').read_text().splitlines():
 if not line or line.startswith('#'):continue
 v=line.split('|');assert len(v)==6
 n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert len(wrongs)==3
 rec=by_number.get(n)
 if rec:
  assert rec['correct_answer']==answer
  assert sha(stage/'rekaman'/(rec['sha256']+'.mp3'))==rec['sha256']
  assert sha(ROOT/'assets/question-audio'/(rec['sha256']+'.mp3'))==rec['sha256']
  prompt+='\n[SUARA:'+rec['sha256']+']'
 authored.append(dict(number=n,skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why))
assert [a['number']for a in authored]==list(range(1,101))
assert len({a['prompt']for a in authored})==100
entries=[];newrows=[]
for a,r,ident in zip(authored,rows,packet['ids']):
 q=qs[ident];assert q['status']=='published'and len(q['scopes'])==1 and q['rights_status']=='owned'
 names=r['gambar'].split('|')if r['gambar']else[]
 if names:
  from PIL import Image,ImageChops
  im=json.loads(q['image_json']);src_img=Image.open(ROOT/folder/'gambar'/names[0]).convert('RGB');native_img=Image.open(Path('/www/study-private/lesson-images')/im['storage_key']).convert('RGB')
  assert src_img.size==native_img.size and ImageChops.difference(src_img,native_img).getbbox() is None
 canonical=lambda t:re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'[GAMBAR:'+str(int(m[1])if m[1].strip().isdigit()else names.index(m[1].strip())+1)+']',t.strip())
 assert q['prompt']==canonical(r['soal'])and q['explanation']==r['bahasan'].strip()
 assert [o['option_text']for o in q['options']]==[canonical(r[c])for c in'abcd']
 correct='ABCD'.index(r['kunci']);assert int(q['options'][correct]['is_correct'])==1
 options=a['wrong'].copy();options.insert(correct,a['answer']);assert len(set(options))==4
 keep_image=a['number']==80;assert bool('[GAMBAR:1]'in a['prompt'])==keep_image
 assert not keep_image or q['image_json']
 e=dict(id=ident,number=a['number'],competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=keep_image,reason='Rancang ulang soal monoton; variasikan kompetensi dan konteks, benahi pengecoh serta kunci, hilangkan konteks/gambar tidak cocok.')
 entries.append(e)
 nr=r.copy();nr.update(soal=a['prompt'],bahasan=a['explanation'],gambar=r['gambar']if keep_image else'')
 for c,text in zip('abcd',options):nr[c]=text
 newrows.append(nr)
assert Counter(r['kesulitan']for r in rows)==Counter(r['kesulitan']for r in newrows)
for f in (ROOT/folder).iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-44-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='44',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'sm1-04.txt'),questions=100,entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,findings='First60 original items recycled 10-row blocks. Old58 gives no middle strong cue although key assumes it, old14/20 ambiguity of slow versus soft, old62 assumes slow tempo not specified, old71 does not map 3 dynamic labels to 4 beats, old80 repeats image and references missing recordings, old83 light force and timing conflated, old100 assumes only final volume changed with incomplete evidence. Rewritten distinct relative volume, duration, pitch and tempo, intentional expression, accents, rests, balance, pattern constraints, evidence and accessible auditory exercises.',
selected_post_reading_corrections={'4':'First stronger actual clip.','8':'First softer actual clip.','9':'Distinct distractors, fixed pitch.','12':'Three rising amplitude levels.','16':'Second strongest of three.','19':'Relative strength not discomfort.','20':'Alternating K-L.','25':'Equal same waveform.','34':'Falling amplitudes, last softer.','38':'Do not add beat.','41':'Actual LKL versus KLK groups.','48':'Only group1 has single final strong.','49':'Listener distance confounding.','54':'Last higher pitch but second stronger.','58':'Descending 4 to1.','63':'Third too early with other beats correct; move to middle and soften.','64':'Same dynamics different tempo.','67':'Explicit six counts two performances of pattern.','71':'Four distinct cards with position constraints.','76':'Actual group1 LKKL group2 LKLK.','79':'Three distinct criteria.','80':'Actual visual three sections two beats each.','82':'Reverse then invert.','84':'Actual first longer second stronger.','86':'Unique 2-3-1-4.','89':'Clear two signs from each card.','94':'Actual ascending then descending.','95':'Delete one adjacent early K.','100':'Independent discrepancies per group.'},
audio={'manifest_sha256':sha(stage/'AUDIO.json'),'review_sha256':sha(stage/'AUDIO-REVIEW.json'),'mp3_files':14,'decoded_events':audio['decoded_events'],'audio_type':'original digital tones with relative amplitude, some pitch and duration variations, not real instrument recordings','source_and_audio_link_verified':True,'human_listening_claim':False,'decoded_answer_review':qc},
images={'source_image_references':1,'kept_numbers':[80],'detached_numbers':[],'visual_review':'Original source opened: Urutan kuat dan lemah; AWAL pelan, TENGAH kuat, AKHIR pelan. Assign two beats per section, middle positions3,4. Source/native pixels matched.'},
research={'curriculum_path':'docs/kurikulum/kelas-01-sd/seni-musik.md','official_guide':'https://repositori.kemendikdasmen.go.id/33605/1/19.%20Final%20Panduan%20Mata%20Pelajaran%20Seni%20Musik_13_09_2025_Revisi%203.pdf','guide_read':'Fase A lines592–615,946–1007,1023–1050 read earlier; sound exploration, beat/pitch/music patterns and reflection. Local grade1 grouping introduces strong/soft dynamics in simple everyday language. Formal advanced dynamic markings not tested.','limits':'Fourteen actual digital listening clips, decoded RMS amplitude, onset, duration and pitch verified against keys. No human audition, absolute loudness measurements or browser playback claim. Comfortable volume, no forced loud playing. Written assessment does not replace practice. Difficulty editorial, not empirical Olympiad calibration.'},
limits=['100 existing questions reviewed and rewritten; fourteen original digital audio references added; one original image retained. Rest of bank pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved. No original files removed.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'44','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))

"""Seal the individually authored/re-read English1 material01 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-17';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/bahasa-inggris/01-sapaan-dan-perkenalan'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
audio=json.loads((stage/'AUDIO.json').read_text());assert audio['story_source_sha256']==sha(HERE/'en1-01.txt')
assert len(audio['records'])==32
by_number={r['number']:r for r in audio['records']}
assert len(by_number)==32
qc=json.loads((stage/'AUDIO-REVIEW.json').read_text());assert qc['status']=='semantic_review_passed' and qc['audio_manifest_sha256']==sha(stage/'AUDIO.json')
authored=[]
for line in(HERE/'en1-01.txt').read_text().splitlines():
 if not line or line.startswith('#'):continue
 v=line.split('|');assert len(v)==7
 n,skill,story,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert len(wrongs)==3
 rec=by_number.get(n);assert bool(rec)==bool(story)
 if rec:
  assert rec['story']==story
  assert sha(stage/'rekaman'/(rec['sha256']+'.mp3'))==rec['sha256']
  prompt=prompt+'\n[SUARA:'+rec['sha256']+']'
 authored.append(dict(number=n,skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why))
assert [a['number']for a in authored]==list(range(1,101))
assert len({a['prompt']for a in authored})==100
assert len(packet['ids'])==len(set(packet['ids']))==100 and None not in packet['ids']
entries=[];newrows=[]
for a,r,ident in zip(authored,rows,packet['ids']):
 q=qs[ident];assert q['status']=='published'and len(q['scopes'])==1 and q['rights_status']=='owned'
 names=r['gambar'].split('|')if r['gambar']else[]
 canonical=lambda t:re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'[GAMBAR:'+str(int(m[1])if m[1].strip().isdigit()else names.index(m[1].strip())+1)+']',t.strip())
 assert q['prompt']==canonical(r['soal'])and q['explanation']==r['bahasan'].strip()
 assert [o['option_text']for o in q['options']]==[canonical(r[c])for c in'abcd']
 correct='ABCD'.index(r['kunci']);assert int(q['options'][correct]['is_correct'])==1
 options=a['wrong'].copy();options.insert(correct,a['answer']);assert len(set(options))==4
 keep_image=a['number']in[];assert bool('[GAMBAR:1]'in a['prompt'])==keep_image
 assert not keep_image or q['image_json']
 e=dict(id=ident,number=a['number'],competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=keep_image,reason='Rancang ulang soal monoton; variasikan kompetensi dan konteks, benahi pengecoh serta kunci, hilangkan konteks/gambar tidak cocok.')
 entries.append(e)
 nr=r.copy();nr.update(soal=a['prompt'],bahasan=a['explanation'],gambar=r['gambar']if keep_image else'')
 for c,text in zip('abcd',options):nr[c]=text
 newrows.append(nr)
assert Counter(r['kesulitan']for r in rows)==Counter(r['kesulitan']for r in newrows)
for f in (ROOT/folder).iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-17-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='17',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'en1-01.txt'),questions=100,entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_review_extent='All100 old prompts, options, keys and explanations read. Old nine-pattern easy, six-pattern medium and eight-pattern hard repeated names and situations; literal {name} remained in options, school arrival at night repeated, and some questions had Hello and Good evening both defensible. No audio existed. New items vary names, pronouns, greeting function, farewell and time, context, word choice, responding to question, speaker identity, sequence, correction and two or more constraints. Indonesian scaffolding reduces unnecessary English reading load; learner still selects or interprets short English utterances. 32 actual English oral stimuli added.',audio={'manifest_sha256':sha(stage/'AUDIO.json'),'review_sha256':sha(stage/'AUDIO-REVIEW.json'),'mp3_files':32,'source_and_audio_link_verified':True,'human_listening_claim':False,'recognizer_review':qc},images={'source_image_references':0,'new_images':0},research={'curriculum_path':'docs/kurikulum/kelas-01-sd/bahasa-inggris.md','source':'https://repositori.kemendikdasmen.go.id/33628/1/3.%20Final%20Panduan%20Mata%20Pelajaran%20Bahasa%20Inggris_12_09_2025_Revisi%203.pdf','actually_read':'Panduan Bahasa Inggris2025 PDF lines551–577 and918–941 (printed pages15–16,27–28): optional Fase A language introduction/oral ability; Fase B greetings and leave-taking. Local semester1 topic1.','limits':'Fase A is optional enrichment, not a separate national mandatory English CP. Short contextual responses, vocabulary and oral recognition; multiple choice does not measure productive speaking proficiency. No empirical competition calibration.'},selected_post_reading_corrections={'23':'Specify self-introduction so friend is not another valid completion.','31':'Remove direct revelation of speaker.','54':'Clarify later need not imply a particular day.','61':'Do not infer arrival from greeting alone.','65':'Specify condition and answer to make uniqueness exact.','72':'Clarify whose name remains unknown.','80':'Scramble utterances before asking chronological order.','92':'Use natural arrival/bedtime scenario.','93':'Improve group greeting reasoning.','87':'Rerecord with Emma name; final recognized key and names match.'},limits=['100 old questions reviewed and rewritten; 32 audio clips added.','Difficulty editorial, not formal competition calibration; speaking still requires practical exercise.','Question IDs, option IDs, key positions, scopes, status and difficulty retained. Entire rest of bank pending.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'17','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))

"""Seal the individually authored/re-read Music1 material06 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-46';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/seni-musik/06-irama-dengan-tubuh'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
assert packet['exact_published_matches']==100 and len(packet['ids'])==len(set(packet['ids']))==100 and None not in packet['ids']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
audio=json.loads((stage/'AUDIO.json').read_text())
assert audio['authored_sha256']==sha(HERE/'sm1-06.txt') and len(audio['records'])==14
qc=json.loads((stage/'AUDIO-REVIEW.json').read_text())
assert qc['status']=='decoded_answer_reference_verified' and qc['audio_manifest_sha256']==sha(stage/'AUDIO.json')
by_number={r['number']:r for r in audio['records']}
authored=[]
for line in(HERE/'sm1-06.txt').read_text().splitlines():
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
 dest=BACK/'stage-46-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='46',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'sm1-06.txt'),questions=100,entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,findings='First60 original questions are repeated blocks; old23/27/29 omit actual order, old60 key follows song rather than explicit stop, old62 unclear boundary, old69/70 near duplicates, old87 omits first beat, old80 ignores missing element of pictured card. Distractors often reference unsafe motions. Rewritten body sound versus silent gesture, regular pulse versus rhythm, patterns, echoes, rests, cues, inclusive participation, group roles, evidence, and actual digital timing and cue-pattern examples.',
selected_post_reading_corrections={'4':'Actual three tones.','8':'High/low cue explicitly assigned; first high.','12':'Actual four tones with three equal gaps.','16':'Endpoints stated, missing beat3 inferred from 0.55/1.10 gaps.','20':'Actual high-low-high.','25':'Same two-note motif repeated.','31':'Three sounds four beats.','34':'Largest gap between third and fourth.','37':'Pulse continuous despite rests.','41':'Actual second group alternates twice.','48':'Four sounds versus three.','53':'Seated, comfortable motion without tools.','54':'Middle relative accent.','56':'Keep timing, accommodate movement.','64':'Same sequence, second faster.','67':'T at1,6,7.','70':'Unique swap1,4.','76':'Actual group patterns differ middle swap.','77':'One silent beat and two types on4.','80':'Actual missing tepuk and six total.','84':'Decoded sound slots1,2,4,6; rests3,5.','90':'Visual cue plus partner provides sound.','92':'Four movements, two produce sound.','94':'Second actual reverse.','95':'Three-card motif with specified repeat.','99':'Explicit motion or rest per beat.','100':'Complementary even beats except final common rest.'},
audio={'manifest_sha256':sha(stage/'AUDIO.json'),'review_sha256':sha(stage/'AUDIO-REVIEW.json'),'mp3_files':14,'decoded_events':audio['decoded_events'],'audio_type':'original digital timing and high/low cues, not actual body percussion','source_and_audio_link_verified':True,'human_listening_claim':False,'decoded_answer_review':qc},
images={'source_image_references':1,'kept_numbers':[80],'detached_numbers':[],'visual_review':'Original image Pola bunyi tubuh, URUTAN and DIULANG tepuk-hentak-tepuk; BERIKUT tepuk-hentak-?. Used actual missing element and count across three cards. Source/native pixels matched.'},
research={'curriculum_path':'docs/kurikulum/kelas-01-sd/seni-musik.md','official_guide':'https://repositori.kemendikdasmen.go.id/33605/1/19.%20Final%20Panduan%20Mata%20Pelajaran%20Seni%20Musik_13_09_2025_Revisi%203.pdf','guide_read':'Fase A lines592–615 and 946–1007,1023–1050 previously read: active listening, rhythmic or melodic patterns and body sound exploration, musical collaboration/reflection. Local grade1 grouping.','limits':'Fourteen digital clips, decoded cue type, onset, count, gaps, relative RMS and answer verified. No human audition or browser playback claim. Movement adaptations and comfortable participation, no forced movement. Selected-response questions do not replace body rhythm practice. Difficulty editorial, not empirical Olympiad calibration.'},
limits=['100 existing questions reviewed and rewritten; fourteen original digital audio references added; one original image retained. Rest of bank pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved. No original files removed.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'46','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))

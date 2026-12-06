"""Seal the individually authored/re-read Music1 material03 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-43';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/seni-musik/03-lagu-anak-dan-artikulasi'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
assert packet['exact_published_matches']==100 and len(packet['ids'])==len(set(packet['ids']))==100 and None not in packet['ids']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
audio=json.loads((stage/'AUDIO.json').read_text())
assert audio['authored_sha256']==sha(HERE/'sm1-03.txt') and len(audio['records'])==9
qc=json.loads((stage/'AUDIO-REVIEW.json').read_text())
assert qc['status']=='transcript_answer_reference_verified' and qc['audio_manifest_sha256']==sha(stage/'AUDIO.json')
by_number={r['number']:r for r in audio['records']}
authored=[]
for line in(HERE/'sm1-03.txt').read_text().splitlines():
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
 dest=BACK/'stage-43-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='43',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'sm1-03.txt'),questions=100,entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,findings='First60 original questions recycled identical groups of options and explanations. Original84 assumes changed words from a different sung line without explicit evidence; original95 assumes stable tempo without a specified target. Original97 counts correctly placed breath as a difficulty. Several others imply audio without attaching media. Revised clear articulation, distinct lyric and melody, meaning and expression, intact words and syllables, phrase boundaries, cue timing, lyric patterns, creative selection and evidence-based feedback. Avoid forcing voice or treating illness.',
selected_post_reading_corrections={'4':'Actual speech clip, after bunga.', '12':'Actual lyric rehearsal about playing ball.', '19':'Actual speech clip, next word biru.', '34':'Text versus spoken substitution.', '44':'Second spoken phrase verified.', '46':'Two-syllable choice.', '53':'ber-se-ri.', '54':'Actual two opening words.', '57':'Masking does not prove articulation changed.', '61':'C directly after B with A repeated.', '62':'Four syllables and activity.', '64':'Corrected count to eight, exact original lyric.', '65':'Actual phrase order.', '66':'Four slots, ends pagi.', '67':'Both entries shifted +1.', '69':'Latest observed missing word3.', '72':'No implied supplied recording.', '75':'Actual missing third phrase.', '76':'Two explicit criteria.', '78':'Controlled comparison.', '79':'Four syllables and expression.', '80':'Actual visual cards and purpose.', '84':'Three syllables, pause, two syllables.', '86':'Corrected count to seven.', '87':'Actual swapped phrases.', '91':'Corrected count to six.', '93':'Five syllables and different final word.', '99':'Comparison limits including practice order.'},
audio={'manifest_sha256':sha(stage/'AUDIO.json'),'review_sha256':sha(stage/'AUDIO-REVIEW.json'),'mp3_files':9,'audio_type':'original Indonesian synthesized spoken lyric rehearsal, NOT singing','source_and_audio_link_verified':True,'human_listening_claim':False,'transcript_answer_review':qc},
images={'source_image_references':1,'kept_numbers':[80],'detached_numbers':[],'visual_review':'Original opened: Kata dinyanyikan jelas; CONTOH A kata utuh, diucap terang; CONTOH B kata tertelan, tergesa; TUJUAN mudah dipahami. Source/native pixels matched. Revised reads A and right-hand goal, with common lyric specified.'},
research={'curriculum_path':'docs/kurikulum/kelas-01-sd/seni-musik.md','official_guide':'https://repositori.kemendikdasmen.go.id/33605/1/19.%20Final%20Panduan%20Mata%20Pelajaran%20Seni%20Musik_13_09_2025_Revisi%203.pdf','guide_read':'Fase A lines592–615, 946–1007, 1023–1050, 5698–5724 of PDF layout. Singing simple melodies, reflection and feedback, differentiating spoken lyric from sung words. Project Pintar local grade1 grouping.','limits':'Nine actual speech clips, decoded and machine-transcribed against answer; no human listening or browser playback claim. No copied lyrics, no fake singing. Real singing and practical observation remain necessary. Difficulty editorial, not empirical Olympiad calibration.'},
limits=['100 existing questions reviewed and rewritten; nine original speech audio references added; one original image retained. Rest of bank remains pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved. No original files removed.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'43','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))

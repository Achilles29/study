"""Seal the individually authored/re-read Music1 material01 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-41';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/seni-musik/01-bunyi-sekitar-dan-sumbernya'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
assert packet['exact_published_matches']==100 and len(packet['ids'])==len(set(packet['ids']))==100 and None not in packet['ids']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
audio=json.loads((stage/'AUDIO.json').read_text())
assert audio['authored_sha256']==sha(HERE/'sm1-01.txt') and len(audio['records'])==6
qc=json.loads((stage/'AUDIO-REVIEW.json').read_text())
assert qc['status']=='decoded_answer_reference_verified' and qc['audio_manifest_sha256']==sha(stage/'AUDIO.json')
by_number={r['number']:r for r in audio['records']}
authored=[]
for line in(HERE/'sm1-01.txt').read_text().splitlines():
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
 dest=BACK/'stage-41-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='41',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'sm1-01.txt'),questions=100,entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,findings='First60 originals use repeated option/explanation blocks. Critical wrong key/explanations #4 and #9 jangkrik and #5 katak labeled bird. Old70 ordinary bicycle bell attributed to wheel movement, old84 body/benda ambiguous for footsteps, old78 water vs faucet oversimple, #82 fair comparison weak, #97 confuses stopped and sounding source. New source recognition based on actual scenes, human/body, animals, environmental interactions, instruments and ways played, sound versus source and location, original versus imitation and playback, observation and artistic use, feedback and hearing comfort. Six original digital listening clips test discrimination, not falsely represented as actual recordings of instruments or animals.',selected_post_reading_corrections={'4':'Explicit observed katak and koak, no bird key.','5':'Rain striking roof, not false animal category.','9':'Human humming.','11':'Some mechanical clocks tick, not universal.','13':'Interaction of moving sheets.','19':'Benda buatan distinct from animal sounds.','22':'Creative imitation is not actual rain.','24':'Hearing comfort and adult support.','27':'Human imitation vs actual animal.','28':'Unknown source recorded as unknown.','31':'Location does not classify source.','37':'Same tambourine can be played differently.','42':'Only active source after bell stops.','43':'Audio ABCB, fourth matches second.','45':'Recorded source vs current speaker.','49':'Audio ABAC, three distinct.','51':'Class map convention explicitly named.','57':'Audio ABBA paired positions.','61':'Regularity does not determine source.','64':'Vibrating string observed.','67':'Compare separately, comparable listening conditions.','70':'Bell explicitly sounded by rider, not wheel.','74':'Simultaneous sounds remain distinct sources.','76':'Audio ABBAB, last three BAB.','78':'Water/container interaction not label alone.','80':'Read actual map column and add new example.','82':'Same instrument, two approved ways played.','83':'Playback source vs recorded content unknown.','84':'Audio ABM, mixture of A and B.','87':'Interaction between two objects; proximity does not determine cause.','88':'Two changed factors cannot be isolated.','94':'Audio ABAB, no clue in stem gives sequence.','97':'One source stops, the other continues.','100':'Report relation of actual sources to story.'},audio={'manifest_sha256':sha(stage/'AUDIO.json'),'review_sha256':sha(stage/'AUDIO-REVIEW.json'),'mp3_files':6,'decoded_segments':audio['decoded_segments'],'audio_type':'original nonverbal digital examples, not recordings of real sources','source_and_audio_link_verified':True,'human_listening_claim':False,'decoded_answer_review':qc},images={'source_image_references':1,'kept_numbers':[80],'detached_numbers':[],'visual_review':'Original source opened: Peta sumber bunyi, ALAM burung kicau; BENDA jam tik-tik; TUBUH tepuk tangan. Source/native pixels matched. New item reads actual column and adds senandung to TUBUH, class convention not universal scientific ontology.'},research={'curriculum_path':'docs/kurikulum/kelas-01-sd/seni-musik.md','official_guide':'https://repositori.kemendikdasmen.go.id/33605/1/19.%20Final%20Panduan%20Mata%20Pelajaran%20Seni%20Musik_13_09_2025_Revisi%203.pdf','guide_read':'PDF layout extraction lines592–615,920–999,1080–1126 actual read: Fase A experiences sounds/rhythm/pitch, environmental inspiration, recognize instruments and sound, safe care, reflection, creativity, audiovisual exploration. Project Pintar local grade1 grouping.','teacher_book':'https://repositori.kemendikdasmen.go.id/35947/1/Seni_Musik_BG_KLS_I_Rev.pdf search excerpt environmental sounds.','limits':'Written source-recognition uses described evidence, not auditory guess without sample. Six audio questions use original synthetic digital samples and decoded waveform/sequence evidence, not human listening verification. No hazardous sounds, operational risky procedures or copied recordings. Practice and actual audition still valuable; difficulty editorial, not empirical Olympiad calibration.'},limits=['100 existing questions reviewed and rewritten; six original digital audio references added; one original image retained. Rest of bank remains pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved. No original files removed.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'41','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))

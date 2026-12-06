"""Seal the individually authored/re-read Music1 material07 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-47';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/seni-musik/07-bernyanyi-bersama'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
assert packet['exact_published_matches']==100 and len(packet['ids'])==len(set(packet['ids']))==100 and None not in packet['ids']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
audio=json.loads((stage/'AUDIO.json').read_text())
assert audio['authored_sha256']==sha(HERE/'sm1-07.txt') and len(audio['records'])==14
qc=json.loads((stage/'AUDIO-REVIEW.json').read_text())
assert qc['status']=='decoded_answer_reference_verified' and qc['audio_manifest_sha256']==sha(stage/'AUDIO.json')
by_number={r['number']:r for r in audio['records']}
authored=[]
for line in(HERE/'sm1-07.txt').read_text().splitlines():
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
 dest=BACK/'stage-47-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='47',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'sm1-07.txt'),questions=100,entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,findings='First60 original questions recycled near-identical option and explanation blocks. Old9 unclear alternate vs same melody; old11 assumes gesture without rule; old26 lowering volume not necessarily stopping; old41–50 individual comfort conflated with group pitch; old64 implies synchronized breathing requirement; old70 does not establish sufficient leading roles; old83 and100 encourage rigid breath or indefinite held note. Rewritten shared preparation, melody, lyrics, timing, turns, cue meaning, comfortable inclusive participation and evidence-based feedback.',
selected_post_reading_corrections={'4':'Two short prep tones, then long cue.','8':'Identical three-note groups.','12':'Second actually longer.','13':'B enters after A.','16':'High then low, A-B.','20':'Same pitch.','22':'Words spoken clearly while singing.','25':'Two groups, equal intervals.','34':'Only final pitch differs.','41':'Second B-A.','44':'Swap2,3 B.','48':'Same melody, second faster.','52':'Four syllables A-yo ma-in.','54':'Final tone2 softer, same pitch.','64':'Same sequence but second slower.','68':'Original short lyric fragments, exchange roles not garble words.','70':'Group slots2,4,6.','74':'Restore first and second.','76':'Third response should high/A.','79':'Different pitch only position3.','80':'Actual original image end hand lowered, next raised.','83':'First cue correction only.','84':'Actual slots1,2,4,6 and high-high-low-high.','89':'Alternative leader role.','94':'Same notes, last response longer.','96':'Common lyric and count.','100':'Complementary groups and shared slots.'},
audio={'manifest_sha256':sha(stage/'AUDIO.json'),'review_sha256':sha(stage/'AUDIO-REVIEW.json'),'mp3_files':14,'decoded_events':audio['decoded_events'],'audio_type':'original digital cue and melodic examples, not human singing','source_and_audio_link_verified':True,'human_listening_claim':False,'decoded_answer_review':qc},
images={'source_image_references':1,'kept_numbers':[80],'detached_numbers':[],'visual_review':'Original image Tanda dalam nyanyian: MULAI tangan terangkat, BERNYANYI ikuti pemimpin, AKHIR tangan turun. Question applies these signs across two rounds rather than universal gesture assumption. Source/native pixels matched.'},
research={'curriculum_path':'docs/kurikulum/kelas-01-sd/seni-musik.md','official_guide':'https://repositori.kemendikdasmen.go.id/33605/1/19.%20Final%20Panduan%20Mata%20Pelajaran%20Seni%20Musik_13_09_2025_Revisi%203.pdf','guide_read':'Fase A lines592–615,946–1007,1023–1050 previously read: listening, simple melody/vocal practice, participation and musical reflection; local class1 grouping.','limits':'Fourteen actual digital models checked via decoded FFT, onset, durations, RMS, count, order and answer. No synthetic human singing, human listening or browser playback claim. No forced voice or medical breathing instruction. Original tiny lyric fragments. Selected-response assessment cannot replace practical group singing. Difficulty editorial, not empirical Olympiad calibration.'},
limits=['100 existing questions reviewed and rewritten; fourteen original digital audio references added; one original image retained. Rest of bank pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved. No original files removed.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'47','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))

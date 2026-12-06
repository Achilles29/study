"""Seal the individually authored/re-read Seni Tari1 material02 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-58';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/seni-tari/02-gerak-mengikuti-ketukan'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
assert packet['exact_published_matches']==100 and len(packet['ids'])==len(set(packet['ids']))==100 and None not in packet['ids']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
audio=json.loads((stage/'AUDIO.json').read_text());qc=json.loads((stage/'AUDIO-REVIEW.json').read_text())
assert audio['authored_sha256']==sha(HERE/'st1-02.txt') and len(audio['records'])==16
assert qc['status']=='decoded_answer_reference_verified' and qc['audio_manifest_sha256']==sha(stage/'AUDIO.json') and len(qc['checks'])==16
by_audio={r['number']:r for r in audio['records']}
authored=[]
ordering=json.loads((stage/'ORDERING.json').read_text());by_number={x['number']:x for x in ordering['slots']}
for line in(HERE/'st1-02-ordered.txt').read_text().splitlines():
 if not line or line.startswith('#'):continue
 v=line.split('|');assert len(v)==6
 n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert len(wrongs)==3
 rec=by_audio.get(n)
 if rec:
  assert rec['correct_answer']==answer and '[GAMBAR:1]' not in prompt
  for f in [stage/'rekaman'/(rec['sha256']+'.mp3'),ROOT/'assets/question-audio'/(rec['sha256']+'.mp3'),ROOT/folder/'rekaman-revisi-20261204'/(rec['sha256']+'.mp3')]:assert sha(f)==rec['sha256']
  prompt+='\n[SUARA:'+rec['sha256']+']'
 authored.append(dict(number=n,skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why))
assert [a['number']for a in authored]==list(range(1,101))
assert len({a['prompt']for a in authored})==100
from PIL import Image,ImageChops
manifest=json.loads((stage/'MEDIA-SOURCE.json').read_text());native=json.loads((stage/'MEDIA-NATIVE.json').read_text());design=json.loads((stage/'MEDIA-DESIGN.json').read_text())
assert manifest['stage']=='58' and manifest['folder']==folder and native['manifest_sha256']==sha(stage/'MEDIA-SOURCE.json')
assert set(manifest['files'])==set(native['files'])=={x['file'] for x in design['cards'].values()}
design['cards']={str(n):dict(design['cards'][str(x['authored_number'])],authored_number=x['authored_number']) for n,x in by_number.items()if str(x['authored_number']) in design['cards']}
assert set(map(int,design['cards']))=={a['number'] for a in authored if '[GAMBAR:1]' in a['prompt'] and a['number']!=6}
for name,h in manifest['files'].items():
 source=ROOT/folder/'gambar'/name;im=native['files'][name];private=Path('/www/study-private/lesson-images')/im['storage_key']
 assert sha(source)==h and sha(private)==im['sha256'] and im['original_name']==name
 x=Image.open(source).convert('RGB');y=Image.open(private).convert('RGB');assert x.size==y.size and ImageChops.difference(x,y).getbbox() is None
entries=[];newrows=[]
for a,r,ident in zip(authored,rows,packet['ids']):
 assert by_number[a['number']]['difficulty']==r['kesulitan']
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
 keep_image=a['number']==6;assert not keep_image or (names==['02-kartu-ketukan.png'] and q['image_json'])
 new_card=design['cards'].get(str(a['number']));assert bool('[GAMBAR:1]'in a['prompt'])==bool(new_card or keep_image);assert not new_card or new_card['answer']==a['answer']
 e=dict(id=ident,number=a['number'],competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=keep_image,reason='Rancang ulang soal monoton; variasikan kompetensi dan konteks, benahi pengecoh serta kunci, hilangkan konteks/gambar tidak cocok.')
 if new_card:
  name=new_card['file'];e['new_image']=native['files'][name];e['new_image_source_sha256']=manifest['files'][name]
 entries.append(e)
 nr=r.copy();nr.update(soal=a['prompt'],bahasan=a['explanation'],gambar=new_card['file'] if new_card else r['gambar'] if keep_image else '')
 for c,text in zip('abcd',options):nr[c]=text
 newrows.append(nr)
assert Counter(r['kesulitan']for r in rows)==Counter(r['kesulitan']for r in newrows)
for f in (ROOT/folder).iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-58-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='58',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'st1-02-ordered.txt'),draft_sha256=sha(HERE/'st1-02.txt'),ordering_sha256=sha(stage/'ORDERING.json'),questions=100,audio_manifest_sha256=sha(stage/'AUDIO.json'),audio_review_sha256=sha(stage/'AUDIO-REVIEW.json'),media_native_sha256=sha(stage/'MEDIA-NATIVE.json'),media_source_sha256=sha(stage/'MEDIA-SOURCE.json'),media_design_sha256=sha(stage/'MEDIA-DESIGN.json'),entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,
findings='Original six blocks repeated generic prompts and answers. Old6 wrongly describes claps 1 and 3; old15/26/35 use flawed tempo diagram with overlapping irregular dots and right clipping; old45 references absent siap/mulai icons; old55 claims four claps with final pause but actual card two claps, pause, step; old11 and 18 confuse tempo with softer sound or mood; old61–70 merely restate given patterns, old63/66 confuse sound and movement, old78 describes absent arrow, old82 duration unspecified, old88 explanation mentions absent event, old89/96/98/99/100 add facts not supplied. Revised actual beat observations, cues, gesture mapping, tempo vs loudness and duration, silent counts, artistic time, shared synchrony, accessible signs, evidence and safe pacing. Audio uses original digital tones for observation, not real instrument performance.',
selected_post_reading_corrections_draft_numbers={'4':'Four audible pulses, no count in prompt.','6':'Original actual 3=diam retained.','8':'Audio groups slower then faster.','11':'Separate loudness and tempo with distinct options.','12':'Missing slot recovered from decoded timing rather than supplied clue.','15':'New evenly spaced timeline on a common scale.','20':'Group counts 4/3.','22':'Clear hand/foot/line icons.','25':'Choose gesture during denser group, not repeat same cue.','26':'P uneven, Q regular; not repeat simple tempo comparison.','34':'Actual low/low/high/low; first high is third.','35':'Four claps and two rests.','38':'Missing slot not given directly.','41':'Actual discrepancy at 4.','44':'Three slow vs four fast, select exact movement count and longer interval.','45':'R actual complete symbol sequence.','49':'High positions 2,4.','52':'Both rows silent only 4,8.','55':'Four low gestures then high stop, count not given in prompt.','58':'Repeated missing-slot patterns independently decoded.','60':'Two preparation cues, three movements, stop.','64':'P [1,3,4] Q [1,2,4], latter matches target.','66':'Only S complementary on all eight counts.','71':'Clarify two rounds and one extra preparation slot.','72':'Equal tempo, lower amplitude only.','75':'Four rows and equal-scale compared within segments.','80':'Regular group reference, missing 2 in second.','82':'Q one-slot fix; all distractors use defined symbols.','84':'Fixed separators and distinguish pause/stop.','85':'Q-P-Q claps at 3,8.','87':'Same music, different frequency of gestures.','88':'Even-numbered long cues.','91':'R satisfies A/B alternating, collective rest, finish.','96':'Same alternating pitch sequence, second faster.','98':'Q complete six slots.','100':'Fixed separator, safe supervised pace and pose.'},
images={'source_image_references':6,'kept_numbers':[6],'new_numbers':sorted(map(int,design['cards'])),'new_source_count':13,'media_design_sha256':sha(stage/'MEDIA-DESIGN.json'),'media_source_sha256':sha(stage/'MEDIA-SOURCE.json'),'media_native_sha256':sha(stage/'MEDIA-NATIVE.json'),'visual_review':'Both original files viewed; original #6 card tepuk-tepuk-diam-langkah retained; flawed mixed/clipped tempo dots and repeated misdescribed cards detached in #15,26,35,45,55 without deleting files. Thirteen new drawings inspected via contact sheets and #82 re-opened after replacing undefined square distractor with defined triangle. Keys: #15 P,22 langkah,26 Q,35 four,41 hitungan4,45 R,52 4&8,60 3&6,66 S,75 R,82 Q,91 R,98 Q. Source and native pixel equality checked.','cards':design['cards'],'files_deleted':0},
audio={'manifest_sha256':sha(stage/'AUDIO.json'),'review_sha256':sha(stage/'AUDIO-REVIEW.json'),'mp3_files':16,'decoded_events':audio['decoded_events'],'audio_type':'original digital beat cues for dance mapping, not live performers or copyrighted recordings','source_and_audio_link_verified':True,'human_listening_claim':False,'decoded_answer_review':qc},
research={'curriculum_path':'docs/kurikulum/kelas-01-sd/seni-tari.md','official_guide_2025':'https://repositori.kemendikdasmen.go.id/33632/1/21.%20Final%20Panduan%20Mata%20Pelajaran%20Seni%20Tari_12_09_2025_Revisi%203.pdf','teacher_guide':'https://repositori.kemendikdasmen.go.id/35924/1/Seni_Tari_BG_KLS_I_Rev.pdf','guide_read':'2025 actual text lines639–656,968–1006,1077–1098; teacher guide actual lines4983–5000 audio tempo and freeze,5554–5577 varied music,5768–5787 rhythm and beat. Local syllabus first semester.','limits':'Fase A spans grade1–2; written/audio response is observation and reasoning, not physical performance. Practice teacher-guided, accessible adaptable signals and comfortable pace. Difficulty tags editorial, not calibrated Olympiad.'},
difficulty_alignment={'status':'verified','ordering_sha256':sha(stage/'ORDERING.json'),'draft_tiers':'30 recognition,30 intermediate,40 reasoning','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 existing questions reviewed and rewritten; remaining bank pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved. One existing diagram retained, thirteen original diagrams and sixteen original digital audio cues added.','No original or unrelated files removed.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'58','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))

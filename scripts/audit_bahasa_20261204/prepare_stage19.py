"""Seal the individually authored/re-read English1 material03 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-19';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/bahasa-inggris/03-angka-dan-usia'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
audio=json.loads((stage/'AUDIO.json').read_text());assert audio['story_source_sha256']==sha(HERE/'en1-03.txt')
assert len(audio['records'])==20
by_number={r['number']:r for r in audio['records']}
assert len(by_number)==20
qc=json.loads((stage/'AUDIO-REVIEW.json').read_text());assert qc['status']=='semantic_review_passed' and qc['audio_manifest_sha256']==sha(stage/'AUDIO.json')
authored=[]
for line in(HERE/'en1-03.txt').read_text().splitlines():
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
 if names:
  from PIL import Image,ImageChops
  im=json.loads(q['image_json']);src_img=Image.open(ROOT/folder/'gambar'/names[0]).convert('RGB');native_img=Image.open(Path('/www/study-private/lesson-images')/im['storage_key']).convert('RGB')
  assert src_img.size==native_img.size and ImageChops.difference(src_img,native_img).getbbox() is None
 canonical=lambda t:re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'[GAMBAR:'+str(int(m[1])if m[1].strip().isdigit()else names.index(m[1].strip())+1)+']',t.strip())
 assert q['prompt']==canonical(r['soal'])and q['explanation']==r['bahasan'].strip()
 assert [o['option_text']for o in q['options']]==[canonical(r[c])for c in'abcd']
 correct='ABCD'.index(r['kunci']);assert int(q['options'][correct]['is_correct'])==1
 options=a['wrong'].copy();options.insert(correct,a['answer']);assert len(set(options))==4
 keep_image=a['number']in range(1,13);assert bool('[GAMBAR:1]'in a['prompt'])==keep_image
 assert not keep_image or q['image_json']
 e=dict(id=ident,number=a['number'],competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=keep_image,reason='Rancang ulang soal monoton; variasikan kompetensi dan konteks, benahi pengecoh serta kunci, hilangkan konteks/gambar tidak cocok.')
 entries.append(e)
 nr=r.copy();nr.update(soal=a['prompt'],bahasan=a['explanation'],gambar=r['gambar']if keep_image else'')
 for c,text in zip('abcd',options):nr[c]=text
 newrows.append(nr)
assert Counter(r['kesulitan']for r in rows)==Counter(r['kesulitan']for r in newrows)
for f in (ROOT/folder).iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-19-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='19',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'en1-03.txt'),questions=100,entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_review_extent='All100 old prompts, choices, keys, explanations, and twelve count images examined. Repeated number-name matching, counting-strip and age templates dominated; old34/40/46/52/58 confuse previous spoken word during backward count with lower integer; some options missing the actually previous word. Age puzzles implicitly assume whole years and tasks often pure math with English number words. New items use simple vocabulary and age expressions in context, quantity versus identifiers or age, plural forms, questions, replies, correcting information, owner/speaker reference, and multiple verbal constraints. 20 audio clips added.',audio={'manifest_sha256':sha(stage/'AUDIO.json'),'review_sha256':sha(stage/'AUDIO-REVIEW.json'),'mp3_files':20,'source_and_audio_link_verified':True,'human_listening_claim':False,'recognizer_review':qc},images={'source_image_references':12,'kept_numbers':list(range(1,13)),'visual_review':'All twelve cards opened and matched pixelwise. Counts A/B/C/D: [6,4,6,2],[9,1,5,3],[2,4,4,4],[5,1,3,5],[8,4,2,6],[1,1,1,1],[4,4,6,2],[7,1,5,3],[10,4,4,4],[3,1,3,5],[6,4,2,6],[9,1,1,1]. A/C stars, B/D balls. Questions distinguish specified cards, kind, color, and one item; answer labels refer to picture, not randomized option letter. No new images.'},research={'curriculum_path':'docs/kurikulum/kelas-01-sd/bahasa-inggris.md','source':'https://repositori.kemendikdasmen.go.id/33628/1/3.%20Final%20Panduan%20Mata%20Pelajaran%20Bahasa%20Inggris_12_09_2025_Revisi%203.pdf','actually_read':'Prior stage17 lines551–577 and918–924; current lines1054–1101 printed pages31–32, introducing yourself and age utterances, Fase B. Local semester1 topic3 early numbers and age.','limits':'Optional Fase A enrichment, short number words one–ten, age and quantity utterances, basic dialogue comprehension; not formal advanced English or pure arithmetic. Speaking remains a practical skill; difficulty editorial.'},selected_post_reading_corrections={'2':'Written label rather than imply audio that does not exist.','8':'Image essential, avoid giving seven in question.','39':'Use consistent type of reply options.','55':'Written spelling correction, not pretend to judge audio.','58':'Use matching table with actual error.','60':'Fix mixed-language typo.','61':'Re-record unclear self-introduction.','86':'Natural table-setting context.','87':'Natural age reply.','89':'Re-record explicit corrected request.','90':'Use fictional game code without real phone number.'},limits=['100 existing questions reviewed and rewritten; 20 oral stimuli added; 12 original picture references retained.','Question IDs, option IDs, key positions, scopes, status and difficulty retained. Whole bank remains pending.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'19','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))

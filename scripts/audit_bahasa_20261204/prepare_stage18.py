"""Seal the individually authored/re-read English1 material02 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-18';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/bahasa-inggris/02-benda-dan-warna-di-kelas'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
audio=json.loads((stage/'AUDIO.json').read_text());assert audio['story_source_sha256']==sha(HERE/'en1-02.txt')
assert len(audio['records'])==20
by_number={r['number']:r for r in audio['records']}
assert len(by_number)==20
qc=json.loads((stage/'AUDIO-REVIEW.json').read_text());assert qc['status']=='semantic_review_passed' and qc['audio_manifest_sha256']==sha(stage/'AUDIO.json')
authored=[]
for line in(HERE/'en1-02.txt').read_text().splitlines():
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
 dest=BACK/'stage-18-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='18',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'en1-02.txt'),questions=100,entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_review_extent='All100 old prompts, options, keys, explanations and twelve picture cards examined. Six-pattern easy/medium and eight-pattern hard rotations relied on simple name/colour matches and ambiguous assumed colors of sun or leaves or implied furniture; old crayon picture resembles sharpened pencil. New items test word-object matching, colors, labels, function, questions and responses, ownership, corrections, choice constraints, context and limited inference. Full grade-level language remains deliberately short; Indonesian scaffolding. 20 English audio clips added.',audio={'manifest_sha256':sha(stage/'AUDIO.json'),'review_sha256':sha(stage/'AUDIO-REVIEW.json'),'mp3_files':20,'source_and_audio_link_verified':True,'human_listening_claim':False,'recognizer_review':qc},images={'source_image_references':12,'kept_numbers':list(range(1,13)),'visual_review':'All12 opened and pixel-matched native. 02 red/pink shades and picture8 writing tool not relied on as crayon; questions3/9 avoid red-versus-pink ambiguity,8 asks blue door. Each card label refers to picture, not answer-option letter. No new images.'},research={'curriculum_path':'docs/kurikulum/kelas-01-sd/bahasa-inggris.md','source':'https://repositori.kemendikdasmen.go.id/33628/1/3.%20Final%20Panduan%20Mata%20Pelajaran%20Bahasa%20Inggris_12_09_2025_Revisi%203.pdf','actually_read':'Prior stage17 lines551–577 and918–924; current lines1137–1168 (classroom objects and simple position, Fase B),1177–1199 and1202–1254 (describing things, Fase C). Local semester1 topic2 uses only early word/colour recognition and short contextual utterances, not full Fase C description competence.','limits':'Fase A local optional enrichment; no claim of national mandatory class1 CP or empirical Olympiad calibration. Oral recognition not speaking assessment.'},selected_post_reading_corrections={'3':'Avoid ambiguous red versus pink bag color.','8':'Use unambiguous door rather than ambiguous pencil/crayon image.','9':'Name ball without relying on red/pink hue.','20':'Rerecord ruler, final recognized correctly.','21':'Simplify box label.','50':'Rerecord pink eraser, final recognized correctly.','60':'Clarify ownership as speaker, not exact personal identity.','63':'Separate wrong mark from line being measured.','79':'Three physical objects, not two.','82':'Avoid equivalent reversed distractor, restrict choice to listed pairs.','85':'Use bag intended for Emma rather than assert ownership.','86':'Provide the actual yes/no question.'},limits=['100 existing questions reviewed and rewritten; 20 oral stimuli added; 12 original picture references retained.','Question IDs, option IDs, key positions, scopes, status and difficulty retained. Whole bank remains pending.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'18','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))

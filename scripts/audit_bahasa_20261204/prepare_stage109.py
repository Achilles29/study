"""Seal mixed editorial dispositions: only noncompliant questions are mutated."""
from pathlib import Path
from collections import Counter
import csv,json,re,hashlib,shutil
from PIL import Image,ImageChops
H=Path(__file__).resolve().parent;ROOT=H.parents[1];BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204';S=H/'stage-109';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-02-sd/bank-soal/bahasa-indonesia/05-menulis-kalimat-dengan-ejaan-awal';F=ROOT/folder
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv');assert packet['exact_published_matches']==100 and not packet['unmatched_numbers'] and len(set(packet['ids']))==100
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=F/'impor.csv';assert sha(path)==packet['csv_sha256']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);rows=list(reader);headers=reader.fieldnames
draft={}
for l in(H/'bi2-05.txt').read_text().splitlines():
 v=l.split('|');assert len(v)==6;n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert n not in draft and len(wrongs)==3 and len(set([answer,*wrongs]))==4
 draft[n]=dict(skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why)
retain={}
for l in(H/'bi2-05-retain.txt').read_text().splitlines():
 n,note=l.split('|');n=int(n);assert n not in retain and len(note)>30;retain[n]=note
assert len(draft)==61 and len(retain)==39 and not(draft.keys()&retain.keys())and draft.keys()|retain.keys()==set(range(1,101))
manifest=json.loads((S/'MEDIA-SOURCE.json').read_text());native=json.loads((S/'MEDIA-NATIVE.json').read_text());design=json.loads((S/'MEDIA-DESIGN.json').read_text())
assert manifest['stage']=='109'and manifest['folder']==folder and native['manifest_sha256']==sha(S/'MEDIA-SOURCE.json')
assert set(manifest['files'])==set(native['files'])=={x['file'] for x in design['cards'].values()}
assert set(map(int,design['cards']))=={n for n,a in draft.items()if '[GAMBAR:1]'in a['prompt']}
for name,h in manifest['files'].items():
 src=F/'gambar'/name;im=native['files'][name];private=Path('/www/study-private/lesson-images')/im['storage_key'];assert sha(src)==h and sha(private)==im['sha256'] and im['original_name']==name
 x=Image.open(src).convert('RGB');y=Image.open(private).convert('RGB');assert x.size==y.size and ImageChops.difference(x,y).getbbox() is None
entries=[];newrows=[];slots=[];retained=[]
for n,(r,ident)in enumerate(zip(rows,packet['ids']),1):
 q=qs[ident];assert q['status']=='published'and q['rights_status']=='owned' and len(q['scopes'])==1 and q['scopes'][0]['grade']=='sd_2' and q['scopes'][0]['subject']=='bahasa-indonesia'
 assert not r['gambar']and not q['image_json'] and q['prompt']==r['soal'].strip() and q['explanation']==r['bahasan'].strip()
 assert [o['option_text']for o in q['options']]==[r[c]for c in'abcd']
 correct='ABCD'.index(r['kunci']);assert int(q['options'][correct]['is_correct'])==1 and r['kesulitan']==('mudah' if n<=30 else 'sedang' if n<=60 else 'sulit')
 nr=r.copy()
 if n in retain:
  e=dict(id=ident,number=n,action='retain',competency='Kurasi ejaan awal, kapital, pemisahan kata dan tanda baca',old=q,new_prompt=q['prompt'],new_options=[o['option_text']for o in q['options']],new_explanation=q['explanation'],correct=correct,keep_image=False,reason=retain[n])
  retained.append(dict(number=n,id=ident,correct=r['kunci'],answer=r['abcd'[correct]],reason=retain[n],original_content_sha256=hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()))
 else:
  a=draft[n];options=a['wrong'].copy();options.insert(correct,a['answer']);assert len(set(options))==4
  new_card=design['cards'].get(str(n));assert bool(new_card)==('[GAMBAR:1]'in a['prompt']) and (not new_card or new_card['answer']==a['answer'])
  e=dict(id=ident,number=n,action='revise',competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=False,reason='Variasikan penyuntingan, tanda baca, kapital, spasi, dan penjagaan isi serta konteks; kurangi pola pemilihan ejaan yang berulang.')
  if new_card:
   name=new_card['file'];e['new_image']=native['files'][name];e['new_image_source_sha256']=manifest['files'][name]
  nr.update(soal=a['prompt'],bahasan=a['explanation'],gambar=new_card['file'] if new_card else '')
  for c,txt in zip('abcd',options):nr[c]=txt
 entries.append(e);newrows.append(nr);slots.append(dict(number=n,difficulty=r['kesulitan'],action=e['action'],image=bool(nr['gambar'])))
assert len({e['new_prompt']for e in entries})==100
save(S/'ORDERING.json',dict(source_row_order_retained=True,slots=slots))
save(S/'REVIEW-RETAINED.json',dict(status='editorially_reviewed_no_mutation',count=len(retained),records=retained))
for f in F.iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-109-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='109',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in F.iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(H/'bi2-05.txt'),retained_notes_sha256=sha(H/'bi2-05-retain.txt'),retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),ordering_sha256=sha(S/'ORDERING.json'),questions=100,media_native_sha256=sha(S/'MEDIA-NATIVE.json'),media_source_sha256=sha(S/'MEDIA-SOURCE.json'),media_design_sha256=sha(S/'MEDIA-DESIGN.json'),entries=entries)
save(S/'PLAN.json',plan)
with(S/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(S/'PLAN.json'),questions_read=100,questions_reauthored=61,questions_retained=39,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),
findings='All 100 original items individually read. 39 retained with item-specific rationale; 61 revised to diversify spelling from repeated case choices to word boundaries, punctuation, editing source vs copy, contextual capitalization, dialogue, combining partial corrections, preserving meaning and evaluating revisions. #57 explicit first-person narrator, #61 source comparisons, #66 title and body, #75 retain original actor, #82 preserve day, #94 natural name Melati, #97 plausible competing rules, #98 familial relation and address. Visual prompts checked.',
images={'source_image_references':0,'kept_numbers':[],'new_numbers':sorted(map(int,design['cards'])),'new_source_count':21,'media_design_sha256':sha(S/'MEDIA-DESIGN.json'),'media_source_sha256':sha(S/'MEDIA-SOURCE.json'),'media_native_sha256':sha(S/'MEDIA-NATIVE.json'),'visual_review':'All 21 illustrations viewed in six sheets. Verified missing letters/punctuation, intended misspellings, underlining, source/draft text, choices and fish/cat drawings.','cards':design['cards'],'files_deleted':0},
research={'curriculum_path':'docs/kurikulum/kelas-02-sd/bahasa-indonesia.md','url':'https://kurikulum.kemendikdasmen.go.id/file/panduan/dokumen/4.%20Panduan%20Mata%20Pelajaran%20Bahasa%20Indonesia_16_09_2025_Revisi%203.pdf','guide_sha256':sha(BACK/'rujukan-bahasa.pdf'),'guide_read':'Official Fase A lines683–716, writing simple sentences and improving early writing skills; local semester2 unit05.'},
difficulty_alignment={'status':'reviewed','draft_tiers':'30 basic capitalization, punctuation and spaces;30 editing and contextual spelling;40 multi-rule editing, comparison and meaning preservation','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 existing questions audited, 61 revised and 39 retained with exact original content and versions; no new questions.','21 new illustrations; none removed.','Multiple choice assesses recognition and editing decisions, not independent writing production.','Difficulty editorial, not empirical competition calibration.'])
save(S/'REVIEW.json',review)
print(json.dumps({'stage':'109','questions':100,'revised':61,'retained':39,'plan_sha256':sha(S/'PLAN.json')},ensure_ascii=False))

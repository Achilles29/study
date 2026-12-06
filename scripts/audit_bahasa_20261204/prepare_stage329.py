from pathlib import Path
from shared_sources import prepare_aliases
from collections import Counter
import csv,json,re,hashlib,shutil
from PIL import Image,ImageChops
H=Path(__file__).resolve().parent;ROOT=H.parents[1];BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204';S=H/'stage-329';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-04-sd/bank-soal/bahasa-inggris/02-bertanya-dan-menjawab-waktu';F=ROOT/folder
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv');assert packet['exact_published_matches']==100 and not packet['unmatched_numbers'] and len(set(packet['ids']))==100
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=F/'impor.csv';assert sha(path)==packet['csv_sha256']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);rows=list(reader);headers=reader.fieldnames
draft={}
for l in(H/'english4-02.txt').read_text().splitlines():
 n,skill,prompt,answer,wrong,why=l.split('|');n=int(n);wrongs=wrong.split('~');assert n not in draft and len(wrongs)==3 and len(set([answer,*wrongs]))==4
 draft[n]=dict(skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why)
assert set(draft)==set(range(1,101))
entries=[];newrows=[];slots=[];media=[]
for n,(r,ident)in enumerate(zip(rows,packet['ids']),1):
 q=qs[ident];assert q['status']=='published'and q['rights_status']=='owned' and {(s['grade'],s['subject'])for s in q['scopes']}=={('sd_4','bahasa-inggris')}
 names=r['gambar'].split('|')if r['gambar']else[]
 canonical=lambda t:re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'[GAMBAR:'+str(int(m[1])if m[1].strip().isdigit()else names.index(m[1].strip())+1)+']',t.strip())
 assert q['prompt']==canonical(r['soal'])and q['explanation']==r['bahasan'].strip() and bool(names)==bool(q['image_json'])
 assert [o['option_text']for o in q['options']]==[canonical(r[c])for c in'abcd']
 correct='ABCD'.index(r['kunci']);assert int(q['options'][correct]['is_correct'])==1 and r['kesulitan']==('mudah' if n<=30 else 'sedang' if n<=60 else 'sulit')
 if names:
  assert len(names)==1
  im=json.loads(q['image_json']);src=F/'gambar'/names[0];private=Path('/www/study-private/lesson-images')/im['storage_key'];assert im['original_name']==names[0] and sha(private)==im['sha256']
  x=Image.open(src).convert('RGB');y=Image.open(private).convert('RGB');assert x.size==y.size and ImageChops.difference(x,y).getbbox() is None
  media.append(dict(number=n,id=ident,source=names[0],source_sha256=sha(src),native_sha256=sha(private),pixels_match=True,disposition='kept'))
 a=draft[n];options=a['wrong'].copy();options.insert(correct,a['answer']);assert len(set(options))==4 and bool(names)==('[GAMBAR:1]'in a['prompt'])
 e=dict(id=ident,number=n,action='revise',competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=bool(names),reason='Natural short dialogues, notices, schedules, time vocabulary and evidence-bound constraints; retain original clock pictures.')
 nr=r.copy();nr.update(soal=a['prompt'],bahasan=a['explanation'])
 for c,t in zip('abcd',options):nr[c]=t
 entries.append(e);newrows.append(nr);slots.append(dict(number=n,difficulty=r['kesulitan'],action='revise',image=bool(names)))
assert len({e['new_prompt']for e in entries})==100 and {m['number']for m in media}==set(range(6,11))|set(range(31,41))|set(range(71,76))
save(S/'ORDERING.json',dict(source_row_order_retained=True,slots=slots))
save(S/'REVIEW-RETAINED.json',dict(status='editorially_reviewed_no_mutation',count=0,records=[]))
save(S/'MEDIA-RETAINED.json',dict(status='original_image_read_and_native_pixels_matched',count=len(media),records=media,visual='Four clocks 7:30, 4:15, 4:45, 3:40, each five references; hour/minute hand positions visually verified, source/native pixels exact. Prompts use picture rather than giving away positions.'))
for f in F.iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-329-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='329',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in F.iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(H/'english4-02.txt'),retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),ordering_sha256=sha(S/'ORDERING.json'),questions=100,retained_media_sha256=sha(S/'MEDIA-RETAINED.json'),entries=entries)
aliases=prepare_aliases(S,plan,newrows);assert not aliases
save(S/'PLAN.json',plan)
with(S/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(S/'PLAN.json'),questions_read=100,questions_reauthored=100,questions_retained=0,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),findings='All 100 originals and final prompts, options, keys and explanations read. Original 20 contexts repeated five times each and often stated the clock reading in the prompt. Some explanations #35/44 referred to first option rather than shuffled position. Revised all 100 with independent natural contexts, English time vocabulary, a.m./p.m., before/after, by vs before, exact duration, notices, scheduling conflicts, multi-stage plans, fictional games, and day rollovers. All 20 original clock references retained; no actual transport schedules or unsafe routes. English language beginner-friendly; explanatory Indonesian; difficulty follows local Fase B communication, not advanced grammar.',
images={'source_image_references':20,'kept_numbers':list(range(6,11))+list(range(31,41))+list(range(71,76)),'detached_numbers':[],'new_numbers':[],'retained_media_sha256':sha(S/'MEDIA-RETAINED.json'),'visual_review':'All four clock graphics visually checked, 20 native references, exact source/native pixels.','files_deleted':0},
research={'curriculum_path':'docs/kurikulum/kelas-04-sd/bahasa-inggris.md','source':'Local curriculum Fase B semester1 topic2 and original guide citation; no claim of new source verification.','support_sources':['https://repositori.kemendikdasmen.go.id/33628/1/3.%20Final%20Panduan%20Mata%20Pelajaran%20Bahasa%20Inggris_12_09_2025_Revisi%203.pdf']},
difficulty_alignment={'status':'reviewed','draft_tiers':'30 direct expressions and time comprehension,30 relational reading and dialogue,40 multi-fact English schedule interpretation/constraints','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 unique IDs; no shared source rows.','Editorial difficulty, not empirical Olympiad calibration.'])
save(S/'REVIEW.json',review)
print(json.dumps({'stage':'329','questions':100,'revised':100,'plan_sha256':sha(S/'PLAN.json')}))

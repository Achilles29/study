from pathlib import Path
from shared_sources import prepare_aliases
from collections import Counter
import csv,json,re,hashlib,shutil
from PIL import Image,ImageChops
H=Path(__file__).resolve().parent;ROOT=H.parents[1];BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204';S=H/'stage-343';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-04-sd/bank-soal/pjok/04-atletik-dasar';F=ROOT/folder
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv');assert packet['exact_published_matches']==100 and not packet['unmatched_numbers'] and len(set(packet['ids']))==100
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
current={int(q['id']):q for q in json.loads((BACK/'after-342.json').read_text())['questions']}
assert all(qs[i]==current[i] for i in packet['ids'])
path=F/'impor.csv';assert sha(path)==packet['csv_sha256']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);rows=list(reader);headers=reader.fieldnames
draft={}
for l in(H/'pjok4-04.txt').read_text().splitlines():
 n,skill,prompt,answer,wrong,why=l.split('|');n=int(n);wrongs=wrong.split('~');assert n not in draft and len(wrongs)==3 and len(set([answer,*wrongs]))==4
 draft[n]=dict(skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why)
assert set(draft)==set(range(1,101))
entries=[];newrows=[];slots=[];media=[]
for n,(r,ident)in enumerate(zip(rows,packet['ids']),1):
 q=qs[ident];assert q['status']=='published'and q['rights_status']=='owned' and {(s['grade'],s['subject'])for s in q['scopes']}=={('sd_4','penjaskes')}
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
 e=dict(id=ident,number=n,action='revise',competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=bool(names),reason='Replace repeated passages with natural foundational athletics, safe participation, movement and measurement, fair play, varied data and bounded planning models; preserve originals.')
 nr=r.copy();nr.update(soal=a['prompt'],bahasan=a['explanation'])
 for c,t in zip('abcd',options):nr[c]=t
 entries.append(e);newrows.append(nr);slots.append(dict(number=n,difficulty=r['kesulitan'],action='revise',image=bool(names)))
assert len({e['new_prompt']for e in entries})==100 and {m['number']for m in media}==set(range(6,11))|set(range(81,86))
save(S/'ORDERING.json',dict(source_row_order_retained=True,slots=slots))
save(S/'REVIEW-RETAINED.json',dict(status='editorially_reviewed_no_mutation',count=0,records=[]))
save(S/'MEDIA-RETAINED.json',dict(status='original_image_read_and_native_pixels_matched',count=len(media),records=media,visual='Original start-position image: P behind, Q straddles line, R ahead; arrow right. Original rectangle A bottom-left, B top-left, C top-right, D bottom-right; AB/CD 2 cells, BC/DA 3, no diagonal. Ten references visually read and source/native pixels verified.'))
for f in F.iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-343-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='343',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in F.iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(H/'pjok4-04.txt'),retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),ordering_sha256=sha(S/'ORDERING.json'),questions=100,retained_media_sha256=sha(S/'MEDIA-RETAINED.json'),entries=entries)
aliases=prepare_aliases(S,plan,newrows);assert not aliases
save(S/'PLAN.json',plan)
with(S/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(S/'PLAN.json'),questions_read=100,questions_reauthored=100,questions_retained=0,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),findings='All100 original prompts, options, keys and explanations read. Original twenty passages repeated five questions per passage. Rewritten diverse 30 foundational,30 applied,40 difficult bounded tasks on run/jump/throw/relay, rules, measurements, scoring, scheduling, uncertainty, fairness and routes. Start diagram retained five times and rectangular model retained five times with distinct tasks. Activities described under teacher guidance, numbers are explicitly fictional observations or rules, not exercise prescriptions or medical diagnosis.',
images={'source_image_references':10,'kept_numbers':list(range(6,11))+list(range(81,86)),'detached_numbers':[],'new_numbers':[],'retained_media_sha256':sha(S/'MEDIA-RETAINED.json'),'visual_review':'Both source diagrams visually read; all ten native/source matches.','files_deleted':0},
research={'curriculum_path':'docs/kurikulum/kelas-04-sd/pjok.md','source':'Local curriculum Fase B semester1 topic4; World Athletics Kids Athletics and categories run/walk, jump, throw, and relay checked; Kemdikdasmen Fase B guide search extracts read.','support_sources':['https://kurikulum.kemendikdasmen.go.id/file/panduan/dokumen/Panduan%20Mata%20Pelajaran%20PJOK.pdf#page=27','https://worldathletics.org/kids-athletics','https://worldathletics.org/en/kids-athletics/teaching-athletics/lets-explore','https://worldathletics.org/en/kids-athletics/teaching-athletics/sprinting-running-relay']},
difficulty_alignment={'status':'reviewed','draft_tiers':'30 foundational athletics,30 applied rules and measurements,40 bounded scheduling, scoring, data and route models','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 unique IDs; no shared source rows.','Editorial difficulty, not empirical Olympiad calibration.'])
save(S/'REVIEW.json',review)
print(json.dumps({'stage':'343','questions':100,'revised':100,'plan_sha256':sha(S/'PLAN.json')}))

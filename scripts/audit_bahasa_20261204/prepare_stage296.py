"""Seal mixed editorial dispositions with verified audio and retained images."""
from pathlib import Path
from shared_sources import prepare_aliases
from collections import Counter
import csv,json,re,hashlib,shutil
from PIL import Image,ImageChops
H=Path(__file__).resolve().parent;ROOT=H.parents[1];BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204';S=H/'stage-296';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/informatika-dan-literasi-digital/08-etika-privasi-dan-keseimbangan-layar';F=ROOT/folder
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv');assert packet['exact_published_matches']==100 and not packet['unmatched_numbers'] and len(set(packet['ids']))==100
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=F/'impor.csv';assert sha(path)==packet['csv_sha256']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);rows=list(reader);headers=reader.fieldnames
draft={}
for l in(H/'digital3-08.txt').read_text().splitlines():
 v=l.split('|');assert len(v)==6;n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert n not in draft and len(wrongs)==3 and len(set([answer,*wrongs]))==4
 draft[n]=dict(skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why)
retain={}
for l in(H/'digital3-08-retain.txt').read_text().splitlines():
 n,note=l.split('|');n=int(n);assert n not in retain and len(note)>30;retain[n]=note
assert len(draft)==99 and len(retain)==1 and not(draft.keys()&retain.keys())and draft.keys()|retain.keys()==set(range(1,101))
manifest=json.loads((S/'MEDIA-SOURCE.json').read_text());native=json.loads((S/'MEDIA-NATIVE.json').read_text());design=json.loads((S/'MEDIA-DESIGN.json').read_text())
assert manifest['stage']=='296'and manifest['folder']==folder and native['manifest_sha256']==sha(S/'MEDIA-SOURCE.json')
assert set(manifest['files'])==set(native['files'])=={x['file']for x in design['cards'].values()}
assert set(map(int,design['cards']))=={68,85,98}
for name,h in manifest['files'].items():
 src=F/'gambar'/name;im=native['files'][name];private=Path('/www/study-private/lesson-images')/im['storage_key'];assert sha(src)==h and sha(private)==im['sha256'] and im['original_name']==name
 x=Image.open(src).convert('RGB');y=Image.open(private).convert('RGB');assert x.size==y.size and ImageChops.difference(x,y).getbbox() is None
entries=[];newrows=[];slots=[];retained=[];media=[];detached=[];detach={68}
for n,(r,ident)in enumerate(zip(rows,packet['ids']),1):
 q=qs[ident];assert q['status']=='published'and q['rights_status']=='owned' and {(s['grade'],s['subject'])for s in q['scopes']}  in [{('sd_3','informatika-dan-literasi-digital')},{(g,'informatika-dan-literasi-digital')for g in ['sd_3','sd_4']},{(g,'informatika-dan-literasi-digital')for g in ['sd_3','sd_4']}|{(g,'koding-dan-kecerdasan-artifisial-pradasar')for g in ['sd_5','sd_6']}]
 assert (any(s['subject']=='koding-dan-kecerdasan-artifisial-pradasar' for s in q['scopes']))==(n==51 and ident==45142)
 names=r['gambar'].split('|')if r['gambar']else[]
 canonical=lambda t:re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'[GAMBAR:'+str(int(m[1])if m[1].strip().isdigit()else names.index(m[1].strip())+1)+']',t.strip())
 assert q['prompt']==canonical(r['soal'])and q['explanation']==r['bahasan'].strip() and bool(names)==bool(q['image_json'])
 assert [o['option_text']for o in q['options']]==[canonical(r[c])for c in'abcd']
 correct='ABCD'.index(r['kunci']);assert int(q['options'][correct]['is_correct'])==1 and r['kesulitan']==('mudah' if n<=30 else 'sedang' if n<=60 else 'sulit')
 if names:
  assert len(names)==1
  im=json.loads(q['image_json']);src=F/'gambar'/names[0];private=Path('/www/study-private/lesson-images')/im['storage_key'];assert im['original_name']==names[0] and sha(private)==im['sha256']
  x=Image.open(src).convert('RGB');y=Image.open(private).convert('RGB');assert x.size==y.size and ImageChops.difference(x,y).getbbox() is None
  (detached if n in detach else media).append(dict(number=n,id=ident,source=names[0],source_sha256=sha(src),native_sha256=sha(private),pixels_match=True,disposition="replaced_with_group_aggregate_scope" if n in detach else "kept"))
 nr=r.copy()
 if n in retain:
  assert not names or (len(names)==1 and n not in detach)
  e=dict(id=ident,number=n,action='retain',competency='Etika komunikasi, privasi, persetujuan, desain inklusif, keseimbangan perangkat dan ketidakpastian',old=q,new_prompt=q['prompt'],new_options=[o['option_text']for o in q['options']],new_explanation=q['explanation'],correct=correct,keep_image=bool(names),reason=retain[n])
  retained.append(dict(number=n,id=ident,correct=r['kunci'],answer=r['abcd'[correct]],reason=retain[n],original_content_sha256=hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()))
  nr.update(soal=e['new_prompt'],bahasan=e['new_explanation'])
  for c,txt in zip('abcd',e['new_options']):nr[c]=txt
 else:
  a=draft[n];options=a['wrong'].copy();options.insert(correct,a['answer']);assert len(set(options))==4
  e=dict(id=ident,number=n,action='revise',competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=bool(names) and n not in detach,reason='Bahasa alami, komunikasi hormat, perlindungan privasi, pendampingan, desain inklusif dan jadwal rekaan.')
  new_card=design['cards'].get(str(n));assert not (names and new_card and n not in detach) and bool((names and n not in detach) or new_card)==('[GAMBAR:1]' in a['prompt']) and (not new_card or new_card['answer']==a['answer'])
  if new_card:
   name=new_card['file'];e['new_image']=native['files'][name];e['new_image_source_sha256']=manifest['files'][name]
  nr.update(soal=a['prompt'],bahasan=a['explanation'],gambar=new_card['file'] if new_card else r['gambar'])
  for c,txt in zip('abcd',options):nr[c]=txt
 entries.append(e);newrows.append(nr);slots.append(dict(number=n,difficulty=r['kesulitan'],action=e['action'],image=bool(nr['gambar'])))
assert len({e['new_prompt']for e in entries})==100 and {m['number']for m in media}=={61,95} and {m['number']for m in detached}==detach
save(S/'ORDERING.json',dict(source_row_order_retained=True,slots=slots))
save(S/'REVIEW-RETAINED.json',dict(status='editorially_reviewed_no_mutation',count=len(retained),records=retained))
save(S/'MEDIA-RETAINED.json',dict(status='original_image_read_and_native_pixels_matched',count=len(media),records=media,visual='Two original diagrams: fictional public poster fields #61 and screen/audio timeline #95. #68 original matching graphic reviewed but detached and preserved. visually inspected; exact native pixels matched.'))
save(S/'MEDIA-DETACHED.json',dict(status='original_images_read_and_preserved_new_references_replace',count=len(detached),records=detached,reason='Question #68 replaced person-level matching with protective aggregate group scope; original media kept on disk and in version history.'))
for f in F.iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-296-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='296',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in F.iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(H/'digital3-08.txt'),retained_notes_sha256=sha(H/'digital3-08-retain.txt'),retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),ordering_sha256=sha(S/'ORDERING.json'),questions=100,retained_media_sha256=sha(S/'MEDIA-RETAINED.json'),detached_media_sha256=sha(S/'MEDIA-DETACHED.json'),media_source_sha256=sha(S/'MEDIA-SOURCE.json'),media_native_sha256=sha(S/'MEDIA-NATIVE.json'),media_design_sha256=sha(S/'MEDIA-DESIGN.json'),entries=entries)
aliases=prepare_aliases(S,plan,newrows)
assert sum(len(a["hits"])for a in aliases)==72 and len(aliases)==3
save(S/'PLAN.json',plan)
with(S/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)















review=dict(status='reviewed_with_limits',plan_sha256=sha(S/'PLAN.json'),questions_read=100,questions_reauthored=99,questions_retained=1,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),
findings='100 original and final items read. 99 revised,1 retained. Respectful communication, consent, safe adult help, nonidentifying publication, balanced activity, time-model reasoning and inclusive design. #51 ID45142 (also SD5/6 coding/KA responsible projects) now tests app prototype design with shared instruction list for text/audio selectable modes and user-supported test. #68/98 replace person-level matching or inference with protective aggregate scope/output selection; #68 original image detached and preserved. #85 approved asset selection instead of private-content manipulation; #94 harmless keyword model checks schedule context, not evasion. #61 paper planning, no hidden data in final. #73/81/86/91/92 fictional model only, authorized, no actual account or bypass. Unsafe sharing, credential and harassment distractors removed. Quiet time does not prohibit urgent help. Time amounts are fictional plan, not medical threshold.',
images={'source_image_references':3,'kept_numbers':[61,95],'detached_numbers':[68],'new_numbers':[68,85,98],'new_source_count':3,'retained_media_sha256':sha(S/'MEDIA-RETAINED.json'),'detached_media_sha256':sha(S/'MEDIA-DETACHED.json'),'media_source_sha256':sha(S/'MEDIA-SOURCE.json'),'media_native_sha256':sha(S/'MEDIA-NATIVE.json'),'media_design_sha256':sha(S/'MEDIA-DESIGN.json'),'visual_review':'Three original images visually inspected; two kept, #68 old individual matching chart replaced by group-only counts and preserved. Three new tables, #98 v2 readable short labels; superseded v1 not referenced, preserved. Exact native pixels.','files_deleted':0},
research={'curriculum_path':'docs/kurikulum/pengayaan-sd/kelas-03-sd/informatika-dan-literasi-digital.md','source':'Original RESEARCH.md; eSafety pages reopened 6 December2026','support_sources':['https://www.esafety.gov.au/kids/I-want-help-with/being-safe-online','https://www.esafety.gov.au/parents/issues-and-advice/screen-time','https://www.esafety.gov.au/parents/issues-and-advice/privacy-child','https://www.esafety.gov.au/parents/resources/family-tech-agreement','https://www.unicef.org/lac/en/parenting-lac/security-protection/digital-world-how-keep-your-child-safe-online'],'guide_read':'Local enrichment semester2 unit8 and original CP2025 Pendidikan Pancasila Fase B local text. eSafety current pages read relevant sections (safe trusted adults, private information, consent and sharing, balanced sleep/physical/social activity and joint plans). No Australian legal age restriction or universal screen-time threshold asserted. Original UNICEF and family agreements support respectful communication.'},
difficulty_alignment={'status':'reviewed','draft_tiers':'30 direct respectful and safe choices,30 applied privacy/help/routine,40 multi-condition consent, ethical data planning, time constraints and evidence','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 unique IDs, 72 shared export rows in three packets, not extra IDs; #51 cross-program competency checked.','Editorial difficulty; no empirical Olympiad calibration.'])
save(S/'REVIEW.json',review)
print(json.dumps({'stage':'296','questions':100,'revised':99,'retained':1,'shared_rows':72,'plan_sha256':sha(S/'PLAN.json')},ensure_ascii=False))

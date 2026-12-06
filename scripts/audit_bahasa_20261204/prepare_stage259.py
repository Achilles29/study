"""Seal mixed editorial dispositions with verified audio and retained images."""
from pathlib import Path
from shared_sources import prepare_aliases
from collections import Counter
import csv,json,re,hashlib,shutil
from PIL import Image,ImageChops
H=Path(__file__).resolve().parent;ROOT=H.parents[1];BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204';S=H/'stage-259';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-03-sd/bank-soal/seni-musik/03-lagu-daerah-dan-maknanya';F=ROOT/folder
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv');assert packet['exact_published_matches']==100 and not packet['unmatched_numbers'] and len(set(packet['ids']))==100
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=F/'impor.csv';assert sha(path)==packet['csv_sha256']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);rows=list(reader);headers=reader.fieldnames
draft={}
for l in(H/'musik3-03.txt').read_text().splitlines():
 v=l.split('|');assert len(v)==6;n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert n not in draft and len(wrongs)==3 and len(set([answer,*wrongs]))==4
 draft[n]=dict(skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why)
retain={}
for l in(H/'musik3-03-retain.txt').read_text().splitlines():
 n,note=l.split('|');n=int(n);assert n not in retain and len(note)>30;retain[n]=note
assert len(draft)==67 and len(retain)==33 and not(draft.keys()&retain.keys())and draft.keys()|retain.keys()==set(range(1,101))
manifest=json.loads((S/'MEDIA-SOURCE.json').read_text());native=json.loads((S/'MEDIA-NATIVE.json').read_text());design=json.loads((S/'MEDIA-DESIGN.json').read_text())
assert manifest['stage']=='259'and manifest['folder']==folder and native['manifest_sha256']==sha(S/'MEDIA-SOURCE.json')
assert set(manifest['files'])==set(native['files'])=={x['file']for x in design['cards'].values()}
assert set(map(int,design['cards']))=={2,11,44,49,61,75,80,91}
for name,h in manifest['files'].items():
 src=F/'gambar'/name;im=native['files'][name];private=Path('/www/study-private/lesson-images')/im['storage_key'];assert sha(src)==h and sha(private)==im['sha256'] and im['original_name']==name
 x=Image.open(src).convert('RGB');y=Image.open(private).convert('RGB');assert x.size==y.size and ImageChops.difference(x,y).getbbox() is None
entries=[];newrows=[];slots=[];retained=[];media=[];detached=[];detach=set()
for n,(r,ident)in enumerate(zip(rows,packet['ids']),1):
 q=qs[ident];assert q['status']=='published'and q['rights_status']=='owned' and {(s['grade'],s['subject'])for s in q['scopes']}  in [{('sd_3','seni-musik'),('sd_4','seni-musik')},{(g,'seni-musik')for g in ['sd_3','sd_4','sd_5','sd_6','smp_7','smp_8']}]
 names=r['gambar'].split('|')if r['gambar']else[]
 canonical=lambda t:re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'[GAMBAR:'+str(int(m[1])if m[1].strip().isdigit()else names.index(m[1].strip())+1)+']',t.strip())
 assert q['prompt']==canonical(r['soal'])and q['explanation']==r['bahasan'].strip() and bool(names)==bool(q['image_json'])
 assert [o['option_text']for o in q['options']]==[canonical(r[c])for c in'abcd']
 correct='ABCD'.index(r['kunci']);assert int(q['options'][correct]['is_correct'])==1 and r['kesulitan']==('mudah' if n<=30 else 'sedang' if n<=60 else 'sulit')
 if names:
  assert len(names)==1
  im=json.loads(q['image_json']);src=F/'gambar'/names[0];private=Path('/www/study-private/lesson-images')/im['storage_key'];assert im['original_name']==names[0] and sha(private)==im['sha256']
  x=Image.open(src).convert('RGB');y=Image.open(private).convert('RGB');assert x.size==y.size and ImageChops.difference(x,y).getbbox() is None
  (detached if n in detach else media).append(dict(number=n,id=ident,source=names[0],source_sha256=sha(src),native_sha256=sha(private),pixels_match=True,disposition="replaced_with_paper_symbols" if n in detach else "kept"))
 nr=r.copy()
 if n in retain:
  assert not names or (len(names)==1 and n not in detach)
  e=dict(id=ident,number=n,action='retain',competency='Lagu daerah, konteks budaya, bahasa, pokok makna, sumber, ringkasan, ekspresi, versi dan penalaran',old=q,new_prompt=q['prompt'],new_options=[o['option_text']for o in q['options']],new_explanation=q['explanation'],correct=correct,keep_image=bool(names),reason=retain[n])
  retained.append(dict(number=n,id=ident,correct=r['kunci'],answer=r['abcd'[correct]],reason=retain[n],original_content_sha256=hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()))
  nr.update(soal=e['new_prompt'],bahasan=e['new_explanation'])
  for c,txt in zip('abcd',e['new_options']):nr[c]=txt
 else:
  a=draft[n];options=a['wrong'].copy();options.insert(correct,a['answer']);assert len(set(options))==4
  e=dict(id=ident,number=n,action='revise',competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=bool(names) and n not in detach,reason='Lagu daerah dan makna berdasarkan sumber, bahasa dan konteks, identitas karya vs penampil, penafsiran vs fakta, ringkasan dan koreksi, kartu asli.')
  new_card=design['cards'].get(str(n));assert not (names and new_card and n not in detach) and bool((names and n not in detach) or new_card)==('[GAMBAR:1]' in a['prompt']) and (not new_card or new_card['answer']==a['answer'])
  if new_card:
   name=new_card['file'];e['new_image']=native['files'][name];e['new_image_source_sha256']=manifest['files'][name]
  nr.update(soal=a['prompt'],bahasan=a['explanation'],gambar=new_card['file'] if new_card else r['gambar'])
  for c,txt in zip('abcd',options):nr[c]=txt
 entries.append(e);newrows.append(nr);slots.append(dict(number=n,difficulty=r['kesulitan'],action=e['action'],image=bool(nr['gambar'])))
assert len({e['new_prompt']for e in entries})==100 and {m['number']for m in media}==set() and {m['number']for m in detached}==detach
save(S/'ORDERING.json',dict(source_row_order_retained=True,slots=slots))
save(S/'REVIEW-RETAINED.json',dict(status='editorially_reviewed_no_mutation',count=len(retained),records=retained))
save(S/'MEDIA-RETAINED.json',dict(status='original_image_read_and_native_pixels_matched',count=len(media),records=media,visual='No original images in source packet.'))
save(S/'MEDIA-DETACHED.json',dict(status='original_images_read_and_preserved_new_references_replace',count=len(detached),records=detached,reason='No original native images to detach.'))
for f in F.iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-259-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='259',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in F.iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(H/'musik3-03.txt'),retained_notes_sha256=sha(H/'musik3-03-retain.txt'),retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),ordering_sha256=sha(S/'ORDERING.json'),questions=100,retained_media_sha256=sha(S/'MEDIA-RETAINED.json'),detached_media_sha256=sha(S/'MEDIA-DETACHED.json'),media_source_sha256=sha(S/'MEDIA-SOURCE.json'),media_native_sha256=sha(S/'MEDIA-NATIVE.json'),media_design_sha256=sha(S/'MEDIA-DESIGN.json'),entries=entries)
aliases=prepare_aliases(S,plan,newrows)
assert sum(len(a["hits"])for a in aliases)==300 and len(aliases)==5
save(S/'PLAN.json',plan)
with(S/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)















review=dict(status='reviewed_with_limits',plan_sha256=sha(S/'PLAN.json'),questions_read=100,questions_reauthored=67,questions_retained=33,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),
findings='All100 source and final items individually read. 67 revised,33 retained. Regional song titles, culture/language, meanings verified in primary government teaching sources; no lyrics or copied melodies, no modern administrative overclaim for Papua. Basic and medium prompts made more natural and concrete. Hard #61 matched paired region/theme, #64/68/69/73/75/77/79/81/82/84/86/90/94/95/99 differentiate source evidence, musical presentation, summary, interpretations and missing facts. #65 and #80 distinguish thematic choice and time; #91 explicitly fictitious and enumerated three pairs; #93 conditions and sequence clarified; #96 fixes title/row so two wrong columns must be swapped, not label swap of entire title; #90 no medical or botanical claim. Eight original visual cards checked. 300 extra shared source rows SD4/5/6/SMP7/8, not extra IDs.',
images={'source_image_references':0,'kept_numbers':[],'detached_numbers':[],'new_numbers':list(map(int,design['cards'])),'new_source_count':8,'retained_media_sha256':sha(S/'MEDIA-RETAINED.json'),'detached_media_sha256':sha(S/'MEDIA-DETACHED.json'),'media_source_sha256':sha(S/'MEDIA-SOURCE.json'),'media_native_sha256':sha(S/'MEDIA-NATIVE.json'),'media_design_sha256':sha(S/'MEDIA-DESIGN.json'),'visual_review':'8 original symbolic icons and source/label/fictional table cards inspected. No existing lyrics, melody, map, artwork or recordings copied. Native pixels identical.','files_deleted':0},
research={'curriculum_path':'docs/kurikulum/kelas-03-sd/seni-musik.md','source':'https://kurikulum.kemendikdasmen.go.id/file/panduan/dokumen/19.%20Final%20Panduan%20Mata%20Pelajaran%20Seni%20Musik_13_09_2025_Revisi%203.pdf','song_sources':['https://repositori.kemendikdasmen.go.id/26136/1/Booklet%20Bunga_.pdf#page=15','https://repositori.kemendikdasmen.go.id/5215/1/b_55634170-ffff-45e4-b307-f3c8686c8420.pdf#page=49','https://repositori.kemendikdasmen.go.id/22557/1/Modul%20Guru%20Kelas%206%20Tema%204%20Subtema%201.pdf#page=48','https://repositori.kemendikdasmen.go.id/6972/1/buku%20siswa%20tema%207.pdf#page=19','https://repositori.kemendikdasmen.go.id/6972/1/buku%20siswa%20tema%207.pdf#page=50','https://pkplk.kemendikdasmen.go.id/bukudigital/upload/modules/pdf/Buku_2021_04_TN_SW_Indahnya-kebersamaan.pdf#page=88','https://pkplk.kemendikdasmen.go.id/bukudigital/upload/modules/pdf/Buku_2021_04_TN_SW_Indonesiaku.pdf#page=112','https://balaibahasasulsel.kemendikdasmen.go.id/duta-bahasa/teman-bahasa-manba/bahasa-daerah-melalui-budaya-kesastraan/makassar/anging-mammiri-anging/','https://badanbahasa.kemendikdasmen.go.id/resource/doc/files/Jelajah_Kota_Anging_Mammiri_Muhammad_Randhy_Akbar_0.pdf#page=67','https://bpmpjkt.kemendikdasmen.go.id/tanjidor-di-lpmp-dki-jakarta/'],'guide_read':'Original RESEARCH, fresh official teaching source excerpts 6 Dec2026 and BPMP page line58; Anging Mammiri official search excerpt (direct find unavailable), government booklet and school books for six song associations and broad summaries. 2025 BSKAP guide Fase B previously read. Local semester1 unit3; invented scenarios explicitly examples. No song lyric/melody reproduction; interpretation differentiated from verified fact.'},
difficulty_alignment={'status':'reviewed','draft_tiers':'30 recognition and culture,30 understanding sources/meaning,40 synthesis, source evidence, multi-constraint choices, label correction, finite pair counts, sequencing and inference','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 unique IDs,300 extra shared source rows, not extra IDs.','Editorial difficulty; no empirical Olympiad calibration or practical music performance assessment.'])
save(S/'REVIEW.json',review)
print(json.dumps({'stage':'259','questions':100,'revised':67,'retained':33,'shared_rows':300,'plan_sha256':sha(S/'PLAN.json')},ensure_ascii=False))

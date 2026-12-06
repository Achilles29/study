"""Seal the individually authored/re-read Pengayaan Informatika SD1 material04 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-76';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/informatika-dan-literasi-digital/04-ikon-dan-navigasi'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
assert packet['exact_published_matches']==100 and len(packet['ids'])==len(set(packet['ids']))==100 and None not in packet['ids']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
authored=[]
ordering=json.loads((stage/'ORDERING.json').read_text());by_number={x['number']:x for x in ordering['slots']}
for line in(HERE/'id1-04-ordered.txt').read_text().splitlines():
 if not line or line.startswith('#'):continue
 v=line.split('|');assert len(v)==6
 n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert len(wrongs)==3
 authored.append(dict(number=n,skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why))
assert [a['number']for a in authored]==list(range(1,101))
assert len({a['prompt']for a in authored})==100
from PIL import Image,ImageChops
manifest=json.loads((stage/'MEDIA-SOURCE.json').read_text());native=json.loads((stage/'MEDIA-NATIVE.json').read_text());design=json.loads((stage/'MEDIA-DESIGN.json').read_text())
assert manifest['stage']=='76' and manifest['folder']==folder and native['manifest_sha256']==sha(stage/'MEDIA-SOURCE.json')
assert set(manifest['files'])==set(native['files'])=={x['file'] for x in design['cards'].values()}
design['cards']={str(n):dict(design['cards'][str(x['authored_number'])],authored_number=x['authored_number']) for n,x in by_number.items()if str(x['authored_number']) in design['cards']}
assert set(map(int,design['cards']))=={a['number'] for a in authored if '[GAMBAR:1]' in a['prompt']}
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
 keep_image=False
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
 dest=BACK/'stage-76-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='76',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'id1-04-ordered.txt'),draft_sha256=sha(HERE/'id1-04.txt'),ordering_sha256=sha(stage/'ORDERING.json'),questions=100,media_native_sha256=sha(stage/'MEDIA-NATIVE.json'),media_source_sha256=sha(stage/'MEDIA-SOURCE.json'),media_design_sha256=sha(stage/'MEDIA-DESIGN.json'),entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)


review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,
findings='All100 originals read, no illustrations in old icon material. Repeated icon label and extremely obvious distractors, #10 mismatched menu label, #15/17/18/24 ambiguous icon/history/status semantics, #26 zoom versus brightness, #27 print confirmation, #30 bell meaning, #31/41 just one chain, #32 reopening unknown, #35 resume vs next, #43 uncertain close function, #45 legend needed, #49 missing category, #53/56/57 must define target and effects, #61 shorter possible route, #63 unsaved changes, #69/84/90 help return not guaranteed, #75/77 missing exact data, #79 draft vs send, #83 cancel with defined effect, #85 no personal info, #86 adult power, #88 print behavior, #92/94/99 near repetition, #95 trivial hard, #97 no result not absent, #98/100 next order and criteria. Revisions use explicit original fictional menu maps, comparisons of icons and labels, status vs action, category/title filters, minimal route, defined state transitions, menu hierarchy, prerequisites, and counterexamples. No real account, intrusion, technical exploit or access workflows.',
selected_post_reading_corrections_draft_numbers={'1':'P Home.','7':'Q Pause.','9':'Only session2 checked, legend.','13':'Same button geometry, label R.','20':'Q repeat same section.','25':'Disabled S explicitly dashed and labeled.','31':'Tree Bahasa to Cerita Daun.','35':'Same arrow, different labels.','37':'First unfinished session2.','39':'Direct Isi→Buku labeled.','47':'Grade1 Materi S.','51':'Reverse two next moves from5, initial3.','55':'Pause vs mute by explicit rules.','60':'Read actual five vs two list.','61':'Shortest two graph edges, arrows not necessarily individually labeled.','64':'R save/stay/no copy.','67':'Full text route choices for readability; graph direct roundtrip.','69':'P1 Bacaan unfinished.','70':'Unique 3-step path Next,Awal,Next.','71':'Audio category then Hujan, flower actual artwork.','74':'P paused part2.','77':'C→D→B only.','80':'Passing Petunjuk requires3 edges.','82':'S page2 saved.','85':'Three reachable D/E/F and C impossible, no combined option ambiguity.','88':'Direct C→B.','90':'Two matching rows.','94':'Next opens part3 paused, then Play and Pause.','95':'Full choices in text, direct three via Bahasa.'},
images={'source_image_references':0,'kept_numbers':[],'new_numbers':sorted(map(int,design['cards'])),'new_source_count':33,'media_design_sha256':sha(stage/'MEDIA-DESIGN.json'),'media_source_sha256':sha(stage/'MEDIA-SOURCE.json'),'media_native_sha256':sha(stage/'MEDIA-NATIVE.json'),'visual_review':'All 33 new original diagram assets individually viewed in nine contact sheets, #67/71/85/95 revised and re-viewed for route readability, flower label and unique graph answers. Status legends, labels, graph arrows, categories and counts checked. Native hashes and source/native pixel equality checked.','cards':design['cards'],'files_deleted':0},
research={'curriculum_path':'docs/kurikulum/pengayaan-sd/kelas-01-sd/informatika-dan-literasi-digital.md','official_joint_guidance_2026':'https://www.kemendikdasmen.go.id/download/file/1697#page=32','official_school_device_guidance':'https://gurudikdas.kemendikdasmen.go.id/news/sekolah-bebas-distraksi-belajar-lebih-bermakna-mengembalikan-gawai-pada-fungsi-sejatinya','official_informatics_guide':'https://repositori.kemendikdasmen.go.id/33634/','guide_read':'Stage73 verified actual joint guidance lines681–705,738–754,315–342,838–860, proportionate and supervised child use, basic sequencing. Local topic04 icons and navigation in safe simulations. National Informatics guide Fase D–F, SD1 local enrichment.','limits':'Original paper mockups and classroom navigation only; no live login, real accounts, security circumvention, exploitation or offensive workflow. Editorial difficulty, not empirical contest calibration.'},
difficulty_alignment={'status':'verified','ordering_sha256':sha(stage/'ORDERING.json'),'draft_tiers':'30 recognition of label and simple status,30 scope/navigation and two criteria,40 route planning and graph limits, state changes, comparing two routes and multiple criteria, trace previous choices and counterexamples','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 existing questions reviewed and rewritten; remaining bank pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved. 33 new source diagrams.','No previous original or unrelated image files removed.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'76','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))

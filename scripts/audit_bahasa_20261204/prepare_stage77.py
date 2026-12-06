"""Seal the individually authored/re-read Pengayaan Informatika SD1 material05 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-77';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/informatika-dan-literasi-digital/05-konten-digital-sederhana'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
assert packet['exact_published_matches']==100 and len(packet['ids'])==len(set(packet['ids']))==100 and None not in packet['ids']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
authored=[]
ordering=json.loads((stage/'ORDERING.json').read_text());by_number={x['number']:x for x in ordering['slots']}
for line in(HERE/'id1-05-ordered.txt').read_text().splitlines():
 if not line or line.startswith('#'):continue
 v=line.split('|');assert len(v)==6
 n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert len(wrongs)==3
 authored.append(dict(number=n,skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why))
assert [a['number']for a in authored]==list(range(1,101))
assert len({a['prompt']for a in authored})==100
from PIL import Image,ImageChops
manifest=json.loads((stage/'MEDIA-SOURCE.json').read_text());native=json.loads((stage/'MEDIA-NATIVE.json').read_text());design=json.loads((stage/'MEDIA-DESIGN.json').read_text())
assert manifest['stage']=='77' and manifest['folder']==folder and native['manifest_sha256']==sha(stage/'MEDIA-SOURCE.json')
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
 dest=BACK/'stage-77-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='77',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'id1-05-ordered.txt'),draft_sha256=sha(HERE/'id1-05.txt'),ordering_sha256=sha(stage/'ORDERING.json'),questions=100,media_native_sha256=sha(stage/'MEDIA-NATIVE.json'),media_source_sha256=sha(stage/'MEDIA-SOURCE.json'),media_design_sha256=sha(stage/'MEDIA-DESIGN.json'),entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)


review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,
findings='Read all100 originals. 59 automatic candidates, long keyed options, no actual graphics in visual content unit; repetitive readability, cover and privacy. #10 tools and target color must be given, #16/38/48 audio clarity causes uncertain, #21 exact vs max, #25 sound playback vs storage, #27/32/37/41/56 consent and purpose, #35 real sequence evidence, #43 typo, #44 trial times, #47 attribution and usage rights, #54 ambiguous which content needs correction, #61 conflict one sentence and extra title, #62/66/80 duration measured and inclusive bounds, #65 just object proof, #69 source rights, #72 demonstrated steps, #77 one replacement vs two, #81 no electrical handling, #84/87/88/91/94/98 evidence and no fabricated dates/facts, #96/100 scope of permission. Rewrite with actually visible visual designs, measured fictional test durations, complete and minimum revisions, multiple criteria, original vs example, evidence and uncertainty, safe approved supervised classroom contexts.',
selected_post_reading_corrections_draft_numbers={'1':'Umbrella and raindrops.','4':'Equal size, different contrast.','7':'Large book covers part of title.','10':'Q framing whole star/square excludes book.','13':'R picture+name.','16':'S red fill dark circle outline.','19':'Q title within boundary.','25':'Third storyboard reading.','31':'Actual match from diagram, not answer stated.','34':'S title and uncut flower; P obscured.','37':'R ordered circle/stem/leaf.','40':'Q same heading 2 stars.','43':'Book beyond border read from image.','46':'S no fictional private card.','49':'Q five vs two read from table.','52':'BOLA→BOLU, circle red, R.','55':'Only Q approved example.','57':'Actual larger gap Q, no stated answer.','60':'Four trials, Q 8sec with color, enlarged table text.','61':'R title2C1S.','62':'Total 12 exact.','64':'Q title, two steps, image.','65':'10sec remaining.','67':'S two required parts12sec.','69':'R all inside bounds.','72':'Specified ball and class-approved Q.','74':'Neither complete and <=12.','77':'Newest approved Q.','80':'Two groups five each, S both>=3.','83':'Q complete5min.','85':'P same shapes/places, swap colors.','86':'Cutoff at11s misses closing.','88':'R six positions with exactly1 empty.','90':'S distinct green triangles and yellow circles.','94':'A+B+salam 11≤12 unique.','95':'Q required content and no private data.'},
images={'source_image_references':0,'kept_numbers':[],'new_numbers':sorted(map(int,design['cards'])),'new_source_count':34,'media_design_sha256':sha(stage/'MEDIA-DESIGN.json'),'media_source_sha256':sha(stage/'MEDIA-SOURCE.json'),'media_native_sha256':sha(stage/'MEDIA-NATIVE.json'),'visual_review':'All 34 new illustrations individually viewed, #60 table improved text sizing and re-viewed. Checked correct visual boundaries, overlaps, labels, element count, sequence, color, status, permissions as fictional placeholders, comparative test and duration data. Native hashes and source/native pixel equality checked.','cards':design['cards'],'files_deleted':0},
research={'curriculum_path':'docs/kurikulum/pengayaan-sd/kelas-01-sd/informatika-dan-literasi-digital.md','official_joint_guidance_2026':'https://www.kemendikdasmen.go.id/download/file/1697#page=32','official_school_device_guidance':'https://gurudikdas.kemendikdasmen.go.id/news/sekolah-bebas-distraksi-belajar-lebih-bermakna-mengembalikan-gawai-pada-fungsi-sejatinya','official_informatics_guide':'https://repositori.kemendikdasmen.go.id/33634/','guide_read':'Stage73 verified actual joint guidance lines681–705,738–754,315–342,838–860, proportionate use with adults, privacy and safe alternatives. Local unit05 simple visual/audio contents for learning and safe presentation. National Informatics Fase D–F; local SD1 enrichment.','limits':'No actual identifying data, sharing, account, security access or exploitation workflow. Fictional tables and drawings, adult supervision. Difficulty editorial not empirical contest calibration.'},
difficulty_alignment={'status':'verified','ordering_sha256':sha(stage/'ORDERING.json'),'draft_tiers':'30 basic elements/media and purpose,30 compare layouts, test, evidence and conditions,40 combined content/visibility/permission/time criteria, minimal revisions, compare observed results and trace versions','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 existing questions reviewed and rewritten; remaining bank pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved. 34 new source diagrams.','No previous original or unrelated image files removed.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'77','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))

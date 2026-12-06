"""Seal the individually authored/re-read Pengayaan Informatika SD1 material07 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-79';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/informatika-dan-literasi-digital/07-privasi-dan-bantuan-orang-dewasa'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
assert packet['exact_published_matches']==100 and len(packet['ids'])==len(set(packet['ids']))==100 and None not in packet['ids']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
authored=[]
ordering=json.loads((stage/'ORDERING.json').read_text());by_number={x['number']:x for x in ordering['slots']}
for line in(HERE/'id1-07-ordered.txt').read_text().splitlines():
 if not line or line.startswith('#'):continue
 v=line.split('|');assert len(v)==6
 n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert len(wrongs)==3
 authored.append(dict(number=n,skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why))
assert [a['number']for a in authored]==list(range(1,101))
assert len({a['prompt']for a in authored})==100
from PIL import Image,ImageChops
manifest=json.loads((stage/'MEDIA-SOURCE.json').read_text());native=json.loads((stage/'MEDIA-NATIVE.json').read_text());design=json.loads((stage/'MEDIA-DESIGN.json').read_text())
assert manifest['stage']=='79' and manifest['folder']==folder and native['manifest_sha256']==sha(stage/'MEDIA-SOURCE.json')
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
 dest=BACK/'stage-79-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='79',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'id1-07-ordered.txt'),draft_sha256=sha(HERE/'id1-07.txt'),ordering_sha256=sha(stage/'ORDERING.json'),questions=100,media_native_sha256=sha(stage/'MEDIA-NATIVE.json'),media_source_sha256=sha(stage/'MEDIA-SOURCE.json'),media_design_sha256=sha(stage/'MEDIA-DESIGN.json'),entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)


review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,
findings='All100 originals read; 73 candidates and long correct options, repeated one-step privacy/ask-adult questions. Credential privacy: do not share passwords/codes in messages, no technical recovery or account access instructions; adults handle authorized assistance. Shared device functions supervised without interacting with others accounts. Photo and work permission depends on audience, purpose, owner and guardian/teacher as appropriate; no mere child consent guarantee. Data necessity and label distinctions, real values excluded. Unknown sender, distress, harm and pressure: no engagement/data or meeting, immediate trusted adult, no specific harmful scenarios or operational details; if first adult not helpful, seek another trusted adult. Correct old #26 misleading credential disclosure, #79 ambiguous house number. Revisions include concrete fictional field cards, scope and consent, minimal information, aggregate totals, version comparison, sufficient evidence, permitted alternatives and multiple simultaneous criteria.',
selected_post_reading_corrections_draft_numbers={'1':'Q type home address.','4':'Square bracket placeholders stand for extra information, no actual data.','7':'Distinct book titles vs borrowers.','10':'R word password, label read.','13':'Teacher-only scope.','16':'Q pencil case only; explicit no data box.','19':'Separate membership and observation.','22':'S pending.','25':'Agreed group label, no real identity.','27':'Hidden label not proof global deletion.','30':'S title+count only.','31':'Identify actual contact placeholder.','34':'R classroom board.','36':'Delimiter fixed.','37':'Q two required, no contact.','40':'Permission limited to one page, no repeated crop.','43':'S ball+class.','46':'P no name or person picture.','49':'Q shape/color only.','55':'R two counts no identity.','58':'Version identifiers not real names.','60':'P form and group B.','61':'R title and two counts.','64':'Q two flowers+count, no identity.','67':'S theme+two explicit permissions.','69':'R topic and art only.','71':'Read actual picture; 3 blue and3 yellow total, S.','74':'P/R both themes with class scope.','76/81':'Delimiter repaired.','77':'Q newest class-approved.','79':'S teacher only+image.','82':'Q three conditions.','85':'R topic and group, no extra data.','87':'Distinguish same-topic posters by visible counts.','88':'None meets all criteria.','90':'4+3=7 no identity, S.','94':'Class has C, Q includes A+B only.','95':'R four criteria.','99':'Seek another trusted adult if still unsafe.'},
images={'source_image_references':0,'kept_numbers':[],'new_numbers':sorted(map(int,design['cards'])),'new_source_count':30,'media_design_sha256':sha(stage/'MEDIA-DESIGN.json'),'media_source_sha256':sha(stage/'MEDIA-SOURCE.json'),'media_native_sha256':sha(stage/'MEDIA-NATIVE.json'),'visual_review':'All30 original diagrams individually viewed in eight contact sheets. Labels represent categories or fictitious placeholders; no actual data, credentials or photos of people. Reviewed exact constraints, scope, counts, object images, table values, permitted recipients and answers. Native hashes and pixel equality checked.','cards':design['cards'],'files_deleted':0},
research={'curriculum_path':'docs/kurikulum/pengayaan-sd/kelas-01-sd/informatika-dan-literasi-digital.md','official_joint_guidance_2026':'https://www.kemendikdasmen.go.id/download/file/1697#page=32','official_school_device_guidance':'https://gurudikdas.kemendikdasmen.go.id/news/sekolah-bebas-distraksi-belajar-lebih-bermakna-mengembalikan-gawai-pada-fungsi-sejatinya','official_informatics_guide':'https://repositori.kemendikdasmen.go.id/33634/','guide_read':'Stage73 verified actual joint guidance official lines315–342/681–705/738–754/838–860 on inclusion, privacy, adult supervision and safe basic digital literacy. Local topic07 recognizing private data and trusted adult help. Fase D–F national, local grade1 enrichment.','limits':'Defensive safety and fictional classroom examples only; no real identifiers, no passwords or codes, no live accounts, no data sharing, no security testing, exploits, evasion or user intrusion workflows. No operational harmful messaging. Immediate trusted adult when unsafe and seek another if needed. Difficulty editorial, not empirical contest calibration.'},
difficulty_alignment={'status':'verified','ordering_sha256':sha(stage/'ORDERING.json'),'draft_tiers':'30 basic information types, labels and help,30 compare scopes and requirements,40 multiple constraints, combinations of audience, aggregate counts, consent and version, evidence and noncoercive help','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 existing questions reviewed and rewritten; remaining bank pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved. 30 new source diagrams.','No previous original or unrelated image files removed.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'79','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))

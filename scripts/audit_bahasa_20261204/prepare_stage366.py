from pathlib import Path
from shared_sources import prepare_aliases
from collections import Counter
import csv,json,re,hashlib,shutil
from PIL import Image,ImageChops
H=Path(__file__).resolve().parent;ROOT=H.parents[1];BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204';S=H/'stage-366';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/pengayaan-sd/kelas-04-sd/bank-soal/pengayaan-sains-olimpiade-ipa/07-bumi-cuaca-dan-sumber-daya';F=ROOT/folder
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv');assert packet['exact_published_matches']==100 and not packet['unmatched_numbers'] and len(set(packet['ids']))==100
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
current={int(q['id']):q for q in json.loads((BACK/'after-365.json').read_text())['questions']}
assert all(qs[i]==current[i] for i in packet['ids'])
path=F/'impor.csv';assert sha(path)==packet['csv_sha256']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);rows=list(reader);headers=reader.fieldnames
draft={}
for l in(H/'sains4-07.txt').read_text().splitlines():
 n,skill,prompt,answer,wrong,why=l.split('|');n=int(n);wrongs=wrong.split('~');assert n not in draft and len(wrongs)==3 and len(set([answer,*wrongs]))==4
 draft[n]=dict(skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why)
retain={}
for l in(H/'sains4-07-retain.txt').read_text().splitlines():
 n,note=l.split('|');n=int(n);assert n not in retain and len(note)>30;retain[n]=note
assert len(draft)==53 and len(retain)==47 and not(draft.keys()&retain.keys()) and draft.keys()|retain.keys()==set(range(1,101))
sharednum=set(range(1,61))
entries=[];newrows=[];slots=[];media=[];retained=[]
for n,(r,ident)in enumerate(zip(rows,packet['ids']),1):
 q=qs[ident];assert q['status']=='published'and q['rights_status']=='owned'
 sc={('sd_4','pengayaan-sains-olimpiade-ipa')}
 if n<=60 and n not in {3,18,36,39}:sc|={('sd_5','pengayaan-sains-olimpiade-ipa'),('smp_7','sains-olimpiade-ipa'),('smp_8','sains-olimpiade-ipa')}
 if n in {4,6,8,13,14,16,17,22,23,27,28,31,37,38,41,42,44,45,50,52,54}:sc.add(('smp_9','ipa'))
 assert {(s['grade'],s['subject'])for s in q['scopes']}==sc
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
 nr=r.copy()
 if n in retain:
  e=dict(id=ident,number=n,action='retain',competency='Water cycle, weather and climate, measurement, infiltration/runoff, resource availability, data, budgets, safe models',old=q,new_prompt=q['prompt'],new_options=[o['option_text']for o in q['options']],new_explanation=q['explanation'],correct=correct,keep_image=bool(names),reason=retain[n])
  retained.append(dict(number=n,id=ident,correct=r['kunci'],answer=r['abcd'[correct]],reason=retain[n],original_content_sha256=hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()))
 else:
  a=draft[n];options=a['wrong'].copy();options.insert(correct,a['answer']);assert len(set(options))==4 and bool(names)==('[GAMBAR:1]'in a['prompt'])
  e=dict(id=ident,number=n,action='revise',competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=bool(names),reason='Natural water and weather scenarios, clear phase changes and observation limits, units, conservation, budget and safe model reasoning.')
 nr.update(soal=e['new_prompt'],bahasan=e['new_explanation'])
 for col,t in zip('abcd',e['new_options']):nr[col]=t
 entries.append(e);newrows.append(nr);slots.append(dict(number=n,difficulty=r['kesulitan'],action=e['action'],image=bool(names)))
assert len({e['new_prompt']for e in entries})==100 and {m['number']for m in media}=={65}
save(S/'ORDERING.json',dict(source_row_order_retained=True,slots=slots))
save(S/'REVIEW-RETAINED.json',dict(status='editorially_reviewed_no_mutation',count=len(retained),records=retained))
save(S/'MEDIA-RETAINED.json',dict(status='original_image_read_and_native_pixels_matched',count=len(media),records=media,visual='Original repeated loss graphic: P 3,4,5 and Q 2,4,6 unit; three trials left-to-right, visually read and native/source pixels match.'))
for f in F.iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-366-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='366',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in F.iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(H/'sains4-07.txt'),retained_notes_sha256=sha(H/'sains4-07-retain.txt'),retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),ordering_sha256=sha(S/'ORDERING.json'),questions=100,retained_media_sha256=sha(S/'MEDIA-RETAINED.json'),entries=entries)
aliases=prepare_aliases(S,plan,newrows)
assert len(aliases)==4 and sorted(len(a['hits'])for a in aliases)==[21,56,56,56]
assert {a['folder']for a in aliases}=={'docs/kurikulum/pengayaan-sd/kelas-05-sd/bank-soal/pengayaan-sains-olimpiade-ipa/08-bumi-cuaca-dan-mitigasi','docs/kurikulum/pengayaan-smp/kelas-07-smp/bank-soal/sains-olimpiade-ipa/07-cuaca-air-dan-lingkungan-sekitar','docs/kurikulum/pengayaan-smp/kelas-08-smp/bank-soal/sains-olimpiade-ipa/07-bumi-cuaca-dan-dampak-manusia','docs/kurikulum/kelas-09-smp/bank-soal/ipa/06-tanah-iklim-dan-keberlanjutan'}
save(S/'PLAN.json',plan)
with(S/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(S/'PLAN.json'),questions_read=100,questions_reauthored=53,questions_retained=47,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),findings='Read all100 original prompts, options, keys and explanations. 47 confirmed/53 revised. Correct fragmented P ada and spacing, #51 old month vs five days, #68 awkward bounds, #89 missing vs zero, #93 confounders; #65 graphic now determines both mean and range. Clear water phases and weather vs climate, observation, water quality vs amount, bounded budget, loss, timing, routes, coverage, and comparison. Fictional safe models, no actual disaster safety or drinking-water claims, no hazardous apparatus. 56 shared foundation IDs SD5/SMP7/8; subset21 SMP9 IPA,189 aliases. One diagram retained.',
images={'source_image_references':1,'kept_numbers':[65],'detached_numbers':[],'new_numbers':[],'retained_media_sha256':sha(S/'MEDIA-RETAINED.json'),'visual_review':'Original loss table P3,4,5 Q2,4,6 visually read and native/source pixels match.','files_deleted':0},
research={'curriculum_path':'docs/kurikulum/pengayaan-sd/kelas-04-sd/pengayaan-sains-olimpiade-ipa.md','source':'Local Fase B enrichment semester2 unit3 and RESEARCH; USGS water cycle and availability, NOAA weather/climate and cloud composition. No claim current weather, actual hydrology outcomes, quality of an actual water source or safety of a location.','support_sources':['https://www.usgs.gov/water-science-school/water-cycle','https://www.usgs.gov/water-science-school/science/infiltration-and-water-cycle','https://www.noaa.gov/explainers/what-s-difference-between-climate-and-weather','https://www.noaa.gov/jetstream/clouds']},
difficulty_alignment={'status':'reviewed','draft_tiers':'30 water and weather basics,30 applied measurement and evidence,40 bounded budgets, intervals, scale, coverage and uncertainty','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 unique IDs with 189 aliases across four packets.','Editorial difficulty, not empirical Olympiad calibration.'])
save(S/'REVIEW.json',review)
print(json.dumps({'stage':'366','questions':100,'revised':53,'retained':47,'plan_sha256':sha(S/'PLAN.json')}))

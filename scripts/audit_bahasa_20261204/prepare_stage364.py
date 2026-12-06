from pathlib import Path
from shared_sources import prepare_aliases
from collections import Counter
import csv,json,re,hashlib,shutil
from PIL import Image,ImageChops
H=Path(__file__).resolve().parent;ROOT=H.parents[1];BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204';S=H/'stage-364';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/pengayaan-sd/kelas-04-sd/bank-soal/pengayaan-sains-olimpiade-ipa/04-rantai-makanan-dan-keseimbangan';F=ROOT/folder
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv');assert packet['exact_published_matches']==100 and not packet['unmatched_numbers'] and len(set(packet['ids']))==100
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
current={int(q['id']):q for q in json.loads((BACK/'after-363.json').read_text())['questions']}
assert all(qs[i]==current[i] for i in packet['ids'])
path=F/'impor.csv';assert sha(path)==packet['csv_sha256']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);rows=list(reader);headers=reader.fieldnames
draft={}
for l in(H/'sains4-04.txt').read_text().splitlines():
 n,skill,prompt,answer,wrong,why=l.split('|');n=int(n);wrongs=wrong.split('~');assert n not in draft and len(wrongs)==3 and len(set([answer,*wrongs]))==4
 draft[n]=dict(skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why)
retain={}
for l in(H/'sains4-04-retain.txt').read_text().splitlines():
 n,note=l.split('|');n=int(n);assert n not in retain and len(note)>30;retain[n]=note
assert len(draft)==58 and len(retain)==42 and not(draft.keys()&retain.keys()) and draft.keys()|retain.keys()==set(range(1,101))
sharednum=set(range(1,61))
entries=[];newrows=[];slots=[];media=[];retained=[]
for n,(r,ident)in enumerate(zip(rows,packet['ids']),1):
 q=qs[ident];assert q['status']=='published'and q['rights_status']=='owned'
 sc={('sd_4','pengayaan-sains-olimpiade-ipa')}
 if n in {1,3,4,5,6,7,9,10,12,13,14,15,16,17,18,20,21,23,24,25,27,28,29,30,31,33,34,36,37,39,41,43,44,45,46,47,49,50,51,52,53,54,55,56,57,58,59,60}:sc|={('sd_5','pengayaan-sains-olimpiade-ipa'),('sd_6','pengayaan-sains-olimpiade-ipa'),('smp_7','ipa')}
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
  e=dict(id=ident,number=n,action='retain',competency='Food chains and webs, producers, consumers and decomposers, matter and energy, model boundaries and ecological evidence',old=q,new_prompt=q['prompt'],new_options=[o['option_text']for o in q['options']],new_explanation=q['explanation'],correct=correct,keep_image=bool(names),reason=retain[n])
  retained.append(dict(number=n,id=ident,correct=r['kunci'],answer=r['abcd'[correct]],reason=retain[n],original_content_sha256=hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()))
 else:
  a=draft[n];options=a['wrong'].copy();options.insert(correct,a['answer']);assert len(set(options))==4 and bool(names)==('[GAMBAR:1]'in a['prompt'])
  e=dict(id=ident,number=n,action='revise',competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=bool(names),reason='Natural ecological interpretation, food-web legends, abstract diagram reasoning, density, evidence and model limitations. No real organism manipulations.')
 nr.update(soal=e['new_prompt'],bahasan=e['new_explanation'])
 for col,t in zip('abcd',e['new_options']):nr[col]=t
 entries.append(e);newrows.append(nr);slots.append(dict(number=n,difficulty=r['kesulitan'],action=e['action'],image=bool(names)))
assert len({e['new_prompt']for e in entries})==100 and {m['number']for m in media}=={31}
save(S/'ORDERING.json',dict(source_row_order_retained=True,slots=slots))
save(S/'REVIEW-RETAINED.json',dict(status='editorially_reviewed_no_mutation',count=len(retained),records=retained))
save(S/'MEDIA-RETAINED.json',dict(status='original_image_read_and_native_pixels_matched',count=len(media),records=media,visual='Original graph P→A, P→B, Q→B, A→C, B→C, legend food-to-eater, visually reviewed and native/source pixels match. Original prompt omitted Q→B; revised question follows all five arrows.'))
for f in F.iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-364-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='364',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in F.iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(H/'sains4-04.txt'),retained_notes_sha256=sha(H/'sains4-04-retain.txt'),retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),ordering_sha256=sha(S/'ORDERING.json'),questions=100,retained_media_sha256=sha(S/'MEDIA-RETAINED.json'),entries=entries)
aliases=prepare_aliases(S,plan,newrows)
assert len(aliases)==3 and all(len(a['hits'])==48 for a in aliases)
assert {a['folder']for a in aliases}=={'docs/kurikulum/pengayaan-sd/kelas-05-sd/bank-soal/pengayaan-sains-olimpiade-ipa/03-ekosistem-populasi-dan-perubahan-habitat','docs/kurikulum/pengayaan-sd/kelas-06-sd/bank-soal/pengayaan-sains-olimpiade-ipa/03-ekosistem-adaptasi-dan-perubahan-iklim','docs/kurikulum/kelas-07-smp/bank-soal/ipa/04-ekologi-dan-interaksi-organisme'}
save(S/'PLAN.json',plan)
with(S/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(S/'PLAN.json'),questions_read=100,questions_reauthored=58,questions_retained=42,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),findings='Read all100 original prompts, options, keys and explanations. 42 confirmed and retained,58 revised. Correct repeated malformed P ada wording, #31 diagram has fifth Q→B arrow omitted in original prompt, #62 previously depended on prior question, #87 energy categories made nonoverlapping and fictional, #96 clarify eight records vs six distinct relationships. Strengthen hard routes, coverage, density, proportions, evidence and bounds. Food web legend and limited model explicit; no harmful bio procedures, real ecological alteration or demographic predictions. 48 shared foundational IDs SD5/6 and SMP7 IPA,144 aliases. Original graphic kept.',
images={'source_image_references':1,'kept_numbers':[31],'detached_numbers':[],'new_numbers':[],'retained_media_sha256':sha(S/'MEDIA-RETAINED.json'),'visual_review':'Graph P→A,P→B,Q→B,A→C,B→C; visually read and native/source pixels match.','files_deleted':0},
research={'curriculum_path':'docs/kurikulum/pengayaan-sd/kelas-04-sd/pengayaan-sains-olimpiade-ipa.md','source':'Local Fase B enrichment semester1 unit4 and RESEARCH; NOAA aquatic food webs, NGSS matter cycles, NatGeo energy transfer. Conceptual ecological models only; no manipulation of living organisms, real habitat interventions or claims about specific future populations.','support_sources':['https://www.noaa.gov/education/resource-collections/marine-life/aquatic-food-webs','https://www.nextgenscience.org/pe/5-ls2-1-ecosystems-interactions-energy-and-dynamics','https://education.nationalgeographic.org/resource/energy-transfer-ecosystems/']},
difficulty_alignment={'status':'reviewed','draft_tiers':'30 ecosystem basics,30 applied diagram and evidence,40 bounded reachability, counts, coverage, density, model limitations','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 unique IDs with 144 aliases across three packets.','Editorial difficulty, not empirical Olympiad calibration.'])
save(S/'REVIEW.json',review)
print(json.dumps({'stage':'364','questions':100,'revised':58,'retained':42,'plan_sha256':sha(S/'PLAN.json')}))

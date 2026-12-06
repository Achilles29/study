from pathlib import Path
from shared_sources import prepare_aliases
from collections import Counter
import csv,json,re,hashlib,shutil
from PIL import Image,ImageChops
H=Path(__file__).resolve().parent;ROOT=H.parents[1];BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204';S=H/'stage-359';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/pengayaan-sd/kelas-04-sd/bank-soal/informatika-dan-literasi-digital/06-keamanan-akun-dan-rekayasa-sosial';F=ROOT/folder
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv');assert packet['exact_published_matches']==100 and not packet['unmatched_numbers'] and len(set(packet['ids']))==100
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
current={int(q['id']):q for q in json.loads((BACK/'after-358.json').read_text())['questions']}
assert all(qs[i]==current[i] for i in packet['ids'])
path=F/'impor.csv';assert sha(path)==packet['csv_sha256']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);rows=list(reader);headers=reader.fieldnames
draft={}
for l in(H/'digital4-06.txt').read_text().splitlines():
 n,skill,prompt,answer,wrong,why=l.split('|');n=int(n);wrongs=wrong.split('~');assert n not in draft and len(wrongs)==3 and len(set([answer,*wrongs]))==4
 draft[n]=dict(skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why)
retain={}
for l in(H/'digital4-06-retain.txt').read_text().splitlines():
 n,note=l.split('|');n=int(n);assert n not in retain and len(note)>30;retain[n]=note
assert len(draft)==38 and len(retain)==62 and not(draft.keys()&retain.keys()) and draft.keys()|retain.keys()==set(range(1,101))
sharednum=set(range(1,61))
entries=[];newrows=[];slots=[];media=[];retained=[]
for n,(r,ident)in enumerate(zip(rows,packet['ids']),1):
 q=qs[ident];assert q['status']=='published'and q['rights_status']=='owned'
 sc={('sd_4','informatika-dan-literasi-digital')}
 if n<=60 and n not in {42,54,60}:sc|={('sd_5','informatika-dan-literasi-digital'),('sd_6','informatika-dan-literasi-digital'),('smp_7','tik'),('smp_8','tik')}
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
  e=dict(id=ident,number=n,action='retain',competency='Defensive account safety, privacy, trusted adult reporting, verification, permissions, and reasoning',old=q,new_prompt=q['prompt'],new_options=[o['option_text']for o in q['options']],new_explanation=q['explanation'],correct=correct,keep_image=bool(names),reason=retain[n])
  retained.append(dict(number=n,id=ident,correct=r['kunci'],answer=r['abcd'[correct]],reason=retain[n],original_content_sha256=hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()))
 else:
  a=draft[n];options=a['wrong'].copy();options.insert(correct,a['answer']);assert len(set(options))==4 and bool(names)==('[GAMBAR:1]'in a['prompt'])
  e=dict(id=ident,number=n,action='revise',competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=bool(names),reason='Concrete defensive child safety, protect secrets, verification through established officials, minimum data, limited permissions and safe reporting; no operational offense.')
 nr.update(soal=e['new_prompt'],bahasan=e['new_explanation'])
 for col,t in zip('abcd',e['new_options']):nr[col]=t
 entries.append(e);newrows.append(nr);slots.append(dict(number=n,difficulty=r['kesulitan'],action=e['action'],image=bool(names)))
assert len({e['new_prompt']for e in entries})==100 and {m['number']for m in media}=={1}
save(S/'ORDERING.json',dict(source_row_order_retained=True,slots=slots))
save(S/'REVIEW-RETAINED.json',dict(status='editorially_reviewed_no_mutation',count=len(retained),records=retained))
save(S/'MEDIA-RETAINED.json',dict(status='original_image_read_and_native_pixels_matched',count=len(media),records=media,visual='Original mock gift message: no real address/account or link, asks for password; visually read for defensive recognition; pixels match.'))
for f in F.iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-359-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='359',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in F.iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(H/'digital4-06.txt'),retained_notes_sha256=sha(H/'digital4-06-retain.txt'),retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),ordering_sha256=sha(S/'ORDERING.json'),questions=100,retained_media_sha256=sha(S/'MEDIA-RETAINED.json'),entries=entries)
aliases=prepare_aliases(S,plan,newrows)
assert len(aliases)==4 and all(len(a['hits'])==57 for a in aliases)
assert {a['folder']for a in aliases}=={'docs/kurikulum/pengayaan-sd/kelas-05-sd/bank-soal/informatika-dan-literasi-digital/06-keamanan-siber-pradasar','docs/kurikulum/pengayaan-sd/kelas-06-sd/bank-soal/informatika-dan-literasi-digital/05-keamanan-dan-respons-insiden','docs/kurikulum/kelas-07-smp/bank-soal/informatika/07-keamanan-privasi-dan-jejak-digital','docs/kurikulum/kelas-08-smp/bank-soal/informatika/07-dampak-sosial-dan-etika-digital'}
save(S/'PLAN.json',plan)
with(S/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(S/'PLAN.json'),questions_read=100,questions_reauthored=38,questions_retained=62,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),findings='Read all100 original prompts, options, keys and explanations. 62 confirmed and retained,38 revised. Correct awkward or malformed #42/54/60/66/77/94, clarify prerequisites #75; #71 uses no timed code details. Defensive child safety only: protect secrets, trusted adult support, official recovery and independent verification, minimal disclosure, permission scope, bounds of evidence, safe abstract ordering/selection. No actual accounts, exploit, offensive workflow or instructions to try a suspicious link. Image #1 is a marked fictional password request, retained only for recognition of unsafe request. 57 shared foundation IDs SD5/6 and SMP7/8,228 aliases.',
images={'source_image_references':1,'kept_numbers':[1],'detached_numbers':[],'new_numbers':[],'retained_media_sha256':sha(S/'MEDIA-RETAINED.json'),'visual_review':'Mock message visually read, no actual URL/account; native/source pixels match.','files_deleted':0},
research={'curriculum_path':'docs/kurikulum/pengayaan-sd/kelas-04-sd/informatika-dan-literasi-digital.md','source':'Local Fase B enrichment semester2 unit6 and RESEARCH; official CISA general defense, FTC independent verification, Kemdikdasmen account security and digital literacy. No legal claims or offensive technical material.','support_sources':['https://www.cisa.gov/sites/default/files/2024-09/Secure-Our-World-4-Easy-Ways-Stay-Safe-Online-Tip-Sheet.pdf#page=1','https://consumer.ftc.gov/articles/how-recognize-avoid-phishing-scams','https://pusatinformasi.rumahpendidikan.kemendikdasmen.go.id/hc/id/articles/52510349017369-Panduan-Menjaga-Keamanan-Akun-belajar-id','https://repositori.kemendikdasmen.go.id/4787/1/flyer_literasi-digital.pdf#page=2']},
difficulty_alignment={'status':'reviewed','draft_tiers':'30 safety basics,30 applied reporting and verification,40 independent evidence, privacy and bounded permission and prerequisite reasoning','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 unique IDs with 228 aliases across four packets.','Editorial difficulty, not empirical Olympiad calibration.'])
save(S/'REVIEW.json',review)
print(json.dumps({'stage':'359','questions':100,'revised':38,'retained':62,'plan_sha256':sha(S/'PLAN.json')}))

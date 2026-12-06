"""Seal the individually authored/re-read Pancasila1 material05 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-29';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/pendidikan-pancasila/05-aturan-dan-tanggung-jawab'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
receipt=json.loads((ROOT/folder/'import-receipt.json').read_text());assert receipt['sha256_csv']==sha(path)
receipt_ids=list(map(int,receipt['question_ids']));assert len(receipt_ids)==len(set(receipt_ids))==100
for i,ident in enumerate(packet['ids']):assert ident is None or ident==receipt_ids[i]
packet['ids']=receipt_ids
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
authored=[]
for line in(HERE/'p1-05.txt').read_text().splitlines():
 if not line or line.startswith('#'):continue
 v=line.split('|');assert len(v)==6
 n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert len(wrongs)==3
 authored.append(dict(number=n,skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why))
assert [a['number']for a in authored]==list(range(1,101))
assert len({a['prompt']for a in authored})==100
entries=[];newrows=[]
for a,r,ident in zip(authored,rows,packet['ids']):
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
 keep_image=False;assert not names and not q['image_json'] and '[GAMBAR:' not in a['prompt']
 e=dict(id=ident,number=a['number'],competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=keep_image,reason='Rancang ulang soal monoton; variasikan kompetensi dan konteks, benahi pengecoh serta kunci, hilangkan konteks/gambar tidak cocok.')
 entries.append(e)
 nr=r.copy();nr.update(soal=a['prompt'],bahasan=a['explanation'],gambar=r['gambar']if keep_image else'')
 for c,text in zip('abcd',options):nr[c]=text
 newrows.append(nr)
assert Counter(r['kesulitan']for r in rows)==Counter(r['kesulitan']for r in newrows)
for f in (ROOT/folder).iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-29-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='29',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'p1-05.txt'),questions=100,entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_review_extent='All100 old prompts, choices, keys and explanations read; no original media. Old easy-to-hard mostly repeated direct rules, turn-taking, cleanup and implausible distractors. Old67 equal distribution wording vs sequential access needed clarification; old71 borrowed private property needs owner permission (not arbitrary replacement); useful old50/86/91 evidence-vs-accusation retained. New questions distinguish rule from preference, purpose from procedure, explicit conditions and timing, multiple requirements, roles, permission, property rights, school/home differences, safety exceptions, change with approval, evidence, reasonable restoration/consequences and accessibility. Multi-constraint scenarios state deadlines, sequence and limited resources; no harmful blind obedience or unsupported blame.',selected_post_reading_corrections={'8':'Purpose is hand hygiene, not clinical prevention claim.','10':'Specify evening and different family circumstances.','13':'Ordinary nonurgent absence; ask permission.','20':'Explicit end-of-break bell.','24':'Direct wording about required permission.','26':'Respect safe reasonable household rules; ask if uncertain.','29':'One attempt for each participant.','30':'Distinguish responsibility from personal choice, safe reachable switch or adult.','33':'Deadline end of Tuesday, not presumed lateness.','35':'Rule applies after use, not while washing.','36':'Distinguish purpose and procedure.','42':'Consent to changed time; original applies if no new agreement.','47':'Permission is separate from care.','50':'Report observed facts, not culprit or intent.','53':'Ask storage habit that directly helps finding items.','58':'Urgent help exception distinguished from nonurgent preference.','59':'Both permission and return time matter.','61':'Explicit afternoon sequence.','62':'Book turn ends before departure, other task can run concurrently.','65':'Adult response to fallen child, avoid taking over.','67':'Equal access through agreed turns, not claim equal physical number.','68':'All includes teacher, no locking.','70':'Reachable storage or adult assistance preserves purpose.','71':'Use available shared ruler; do not override owner permission.','73':'Permission for educational television not blanket permission for entertainment.','74':'Existing fair round vs later agreement.','75':'Perform safe task now, ask teacher to reconcile wet artwork.','83':'Explicit all three location criteria, not infer from side of room.','86':'Observed event only, no inferred ownership/intent.','90':'Agreed exception preserves another participant slot.','93':'Related restoration and reminder, not punitive exclusion.','97':'Refuse unsafe action and ask trusted adult.','98':'Time-specific observations may both be true.','100':'Three requirements, one missed in each distractor.'},images={'source_image_references':0,'kept_numbers':[],'visual_review':'Source no images; each stated rule, text poster, schedule, report or dialogue is fully provided in text. No unseen visual/audio references.'},research={'curriculum_path':'docs/kurikulum/kelas-01-sd/pendidikan-pancasila.md','official_guide':'https://repositori.kemendikdasmen.go.id/33626/1/2.%20Final%20Panduan%20Mata%20Pelajaran%20Pendidikan%20Pancasila_12_09_2025_Revisi%203.pdf','guide_read':'2025 Fase A PDF lines676–769: family rules, purpose, benefits and consequences, rights and obligations, daily schedules, posters, roleplay and reflective assessment; prior ATP lines3211–3255 example grade1 recognition and identification, grade2 fuller application. Familiar home and class scenarios are local design within phase A.','current_cp_confirmation':'https://www.kemendikdasmen.go.id/siaran-pers/15636-capaian-pembelajaran-baru-telah-terbit-yang-berubah-hanya-mata-pelajaran-agama-dan-budi-pekerti','limits':'Class1 concrete understanding and simple contextual decisions, no legal punishments or unquestioning compliance. Safety and health handled by adults, not technical procedures. Written responses do not measure actual behavior; observation and practice remain necessary. Difficulty editorial, not empirical competition calibration.'},limits=['100 existing questions reviewed and rewritten; rest of bank remains pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved. No original or new media.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'29','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))

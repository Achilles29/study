"""Seal the individually authored/re-read Pancasila1 material02 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-26';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/pendidikan-pancasila/02-lagu-indonesia-raya'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
receipt=json.loads((ROOT/folder/'import-receipt.json').read_text());assert receipt['sha256_csv']==sha(path)
receipt_ids=list(map(int,receipt['question_ids']));assert len(receipt_ids)==len(set(receipt_ids))==100
for i,ident in enumerate(packet['ids']):assert ident is None or ident==receipt_ids[i]
packet['ids']=receipt_ids
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
authored=[]
for line in(HERE/'p1-02.txt').read_text().splitlines():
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
 keep_image=a['number']==2;assert bool('[GAMBAR:1]'in a['prompt'])==keep_image
 assert not keep_image or q['image_json']
 e=dict(id=ident,number=a['number'],competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=keep_image,reason='Rancang ulang soal monoton; variasikan kompetensi dan konteks, benahi pengecoh serta kunci, hilangkan konteks/gambar tidak cocok.')
 entries.append(e)
 nr=r.copy();nr.update(soal=a['prompt'],bahasan=a['explanation'],gambar=r['gambar']if keep_image else'')
 for c,text in zip('abcd',options):nr[c]=text
 newrows.append(nr)
assert Counter(r['kesulitan']for r in rows)==Counter(r['kesulitan']for r in newrows)
for f in (ROOT/folder).iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-26-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='26',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'p1-02.txt'),questions=100,entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_review_extent='All100 original prompts, choices, keys, explanations and two illustrations read. Repeated direct anthem-title recognition and anti-disruption choices even at hard difficulty. Old35 made nonurgent pencil movement during anthem appear appropriate; old78 lacked explicit context for different postures; old37/65 described Garuda Pancasila only as state emblem without recognizing that it is also the title of a different national-themed song. New items distinguish anthem from other songs, composer from performer, historical context, instruments and presentation, identity, proper use, respectful participation with accommodations, choosing sources, evidence limits, schedules, responsibilities, fair cooperation, safety and correction. No item asks learners to identify unheard audio: printed prompts supply explicit context, and image2 uses a hypothetical presentation.',selected_post_reading_corrections={'2':'Retain visual speaker card; explicit hypothetical instrumental rendition, not claim sound available.','7':'Detach repeated image; ask about appropriate learning source, not object alone.','19':'Composer remains the composer when someone else performs.','22':'Separate the date of Sumpah Pemuda from current commemoration.','32':'Instrumental rendition also deserves respect.','35':'Nonurgent eraser can wait until the anthem ends.','37':'Distinguish Garuda Pancasila as a national-themed song, not official anthem.','42':'Match named commemoration and date, rather than imply history can only be taught there.','48':'Explicit injury and teacher accommodation; not infer lack of respect from physical ability.','52':'A picture without sound does not prove what song was played.','54':'Urgent health concerns are handled by teacher; nonurgent paper waits.','55':'Distinguish title and presentation metadata.','63':'Filename and illustration alone do not prove contents.','69':'Avoid taking over an adult response to a health concern.','71':'Differentiate educational use from commercial advertisement.','75':'Compare first public presentation to later performance, not first singing vs instrumental.','79':'No exclusion for not memorizing.','85':'Accidental file-selection error not evidence of insulting intent.','89':'Separate factual correction and behaviour feedback.','98':'Do not equate memorization with respect.','100':'Distinguish historical creator/presentation and current learning.'},images={'source_image_references':2,'kept_numbers':[2],'detached_numbers':[7],'visual_review':'Both original images opened and source/native pixelwise identity tested. Near-identical illustrated cards have title Lagu Indonesia Raya, subtitle Lagu kebangsaan Indonesia, stylized speaker and three people, differing clothing colours. Image2 used explicitly as an illustration with hypothetical playback; image7 redundant reference detached. No actual audio inferred; no original file deleted.','files_deleted':0},research={'curriculum_path':'docs/kurikulum/kelas-01-sd/pendidikan-pancasila.md','official_guide':'https://repositori.kemendikdasmen.go.id/33626/1/2.%20Final%20Panduan%20Mata%20Pelajaran%20Pendidikan%20Pancasila_12_09_2025_Revisi%203.pdf','guide_read':'Previously read Fase A lines240–244,1666–1700,1769–1800; grade1 example recognizes anthem. Local grouping is Project Pintar design.','current_cp_confirmation':'https://www.kemendikdasmen.go.id/siaran-pers/15636-capaian-pembelajaran-baru-telah-terbit-yang-berubah-hanya-mata-pelajaran-agama-dan-budi-pekerti','law':'https://www.peraturan.go.id/files/UU%2024%20Tahun%202009.pdf','law_read':'Articles58–64, PDF lines888–977: composer, anthem, contexts incl education, instrumental/with or without accompaniment, respect, commercial advertisements, avoid humiliating alteration. No penalties or detailed legal ceremonial memorization.','historical_sources':['https://repositori.kemendikdasmen.go.id/16722/','https://bpmpriau.kemendikdasmen.go.id/2017/10/27/sejarah-singkat-sumpah-pemuda/'],'historical_read':'Museum Sumpah Pemuda official repository abstract line26 and BPMP article lines189–206: Congress II, 28 Oct1928, violin, before 1945. Facts paraphrased, no copied comic/lyrics/music.','limits':'Age-appropriate recognition, context, respect and reasoning; not legal knowledge assessment, music-performance assessment, or empirical competition calibration. Written questions do not measure actual listening or singing skills; practice remains needed.'},limits=['100 existing questions reviewed and rewritten; rest of bank remains pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved; one media reference retained and one detached without deleting images.','No lyrics, audio or new images copied or added.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'26','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))

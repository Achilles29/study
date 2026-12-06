"""Seal mixed editorial dispositions with verified audio and retained images."""
from pathlib import Path
from collections import Counter
import csv,json,re,hashlib,shutil
from PIL import Image,ImageChops
H=Path(__file__).resolve().parent;ROOT=H.parents[1];BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204';S=H/'stage-164';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-02-sd/bank-soal/seni-tari/04-motif-tari-daerah';F=ROOT/folder
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv');assert packet['exact_published_matches']==100 and not packet['unmatched_numbers'] and len(set(packet['ids']))==100
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=F/'impor.csv';assert sha(path)==packet['csv_sha256']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);rows=list(reader);headers=reader.fieldnames
draft={}
for l in(H/'tari2-04.txt').read_text().splitlines():
 v=l.split('|');assert len(v)==6;n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert n not in draft and len(wrongs)==3 and len(set([answer,*wrongs]))==4
 draft[n]=dict(skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why)
retain={}
for l in(H/'tari2-04-retain.txt').read_text().splitlines():
 n,note=l.split('|');n=int(n);assert n not in retain and len(note)>30;retain[n]=note
assert len(draft)==36 and len(retain)==64 and not(draft.keys()&retain.keys())and draft.keys()|retain.keys()==set(range(1,101))
manifest=json.loads((S/'MEDIA-SOURCE.json').read_text());native=json.loads((S/'MEDIA-NATIVE.json').read_text());design=json.loads((S/'MEDIA-DESIGN.json').read_text())
assert manifest['stage']=='164'and manifest['folder']==folder and native['manifest_sha256']==sha(S/'MEDIA-SOURCE.json')
assert set(manifest['files'])==set(native['files'])=={x['file']for x in design['cards'].values()}
assert set(map(int,design['cards']))=={9,23,33,44,57,68,74,94,100}
for name,h in manifest['files'].items():
 src=F/'gambar'/name;im=native['files'][name];private=Path('/www/study-private/lesson-images')/im['storage_key'];assert sha(src)==h and sha(private)==im['sha256'] and im['original_name']==name
 x=Image.open(src).convert('RGB');y=Image.open(private).convert('RGB');assert x.size==y.size and ImageChops.difference(x,y).getbbox() is None
entries=[];newrows=[];slots=[];retained=[];media=[]
for n,(r,ident)in enumerate(zip(rows,packet['ids']),1):
 q=qs[ident];assert q['status']=='published'and q['rights_status']=='owned' and len(q['scopes'])==1 and q['scopes'][0]['grade']=='sd_2' and q['scopes'][0]['subject']=='seni-tari'
 names=r['gambar'].split('|')if r['gambar']else[]
 canonical=lambda t:re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'[GAMBAR:'+str(int(m[1])if m[1].strip().isdigit()else names.index(m[1].strip())+1)+']',t.strip())
 assert q['prompt']==canonical(r['soal'])and q['explanation']==r['bahasan'].strip() and bool(names)==bool(q['image_json'])
 assert [o['option_text']for o in q['options']]==[canonical(r[c])for c in'abcd']
 correct='ABCD'.index(r['kunci']);assert int(q['options'][correct]['is_correct'])==1 and r['kesulitan']==('mudah' if n<=30 else 'sedang' if n<=60 else 'sulit')
 if names:
  assert len(names)==1
  im=json.loads(q['image_json']);src=F/'gambar'/names[0];private=Path('/www/study-private/lesson-images')/im['storage_key'];assert im['original_name']==names[0] and sha(private)==im['sha256']
  x=Image.open(src).convert('RGB');y=Image.open(private).convert('RGB');assert x.size==y.size and ImageChops.difference(x,y).getbbox() is None
  media.append(dict(number=n,id=ident,source=names[0],source_sha256=sha(src),native_sha256=sha(private),pixels_match=True))
 nr=r.copy()
 if n in retain:
  assert not names
  e=dict(id=ident,number=n,action='retain',competency='Motif tari daerah: sumber budaya, pengamatan, motif rekaan, urutan, tempo, apresiasi dan bukti',old=q,new_prompt=q['prompt'],new_options=[o['option_text']for o in q['options']],new_explanation=q['explanation'],correct=correct,keep_image=bool(names),reason=retain[n])
  retained.append(dict(number=n,id=ident,correct=r['kunci'],answer=r['abcd'[correct]],reason=retain[n],original_content_sha256=hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()))
  nr.update(soal=e['new_prompt'],bahasan=e['new_explanation'])
  for c,txt in zip('abcd',e['new_options']):nr[c]=txt
 else:
  a=draft[n];options=a['wrong'].copy();options.insert(correct,a['answer']);assert len(set(options))==4
  e=dict(id=ident,number=n,action='revise',competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=bool(names),reason='Redaksi alami, pengenalan tari daerah, asal/sumber, pola motif rekaan, bukti dan penghargaan budaya.')
  new_card=design['cards'].get(str(n));assert not (names and new_card) and bool(names or new_card)==('[GAMBAR:1]' in a['prompt']) and (not new_card or new_card['answer']==a['answer'])
  if new_card:
   name=new_card['file'];e['new_image']=native['files'][name];e['new_image_source_sha256']=manifest['files'][name]
  nr.update(soal=a['prompt'],bahasan=a['explanation'],gambar=new_card['file'] if new_card else r['gambar'])
  for c,txt in zip('abcd',options):nr[c]=txt
 entries.append(e);newrows.append(nr);slots.append(dict(number=n,difficulty=r['kesulitan'],action=e['action'],image=bool(nr['gambar'])))
assert len({e['new_prompt']for e in entries})==100 and {m['number']for m in media}=={5,10,12,18,25,27,31,36,40,48,61,64,71,82}
save(S/'ORDERING.json',dict(source_row_order_retained=True,slots=slots))
save(S/'REVIEW-RETAINED.json',dict(status='editorially_reviewed_no_mutation',count=len(retained),records=retained))
save(S/'MEDIA-RETAINED.json',dict(status='original_image_read_and_native_pixels_matched',count=len(media),records=media,visual='Original culture cards P Piring Sumatera Barat, M Merak Jawa Barat bird inspiration, G Gantar Kalimantan Timur Dayak Benuaq/Tunjung. Fictional class motif A Buka/Tutup/Ayun, B Buka/Ayun/Tutup, C Ayun/Tutup/Buka; NOT traditional choreography. Fourteen refs retained.'))
for f in F.iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-164-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='164',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in F.iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(H/'tari2-04.txt'),retained_notes_sha256=sha(H/'tari2-04-retain.txt'),retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),ordering_sha256=sha(S/'ORDERING.json'),questions=100,retained_media_sha256=sha(S/'MEDIA-RETAINED.json'),media_source_sha256=sha(S/'MEDIA-SOURCE.json'),media_native_sha256=sha(S/'MEDIA-NATIVE.json'),media_design_sha256=sha(S/'MEDIA-DESIGN.json'),entries=entries)
save(S/'PLAN.json',plan)
with(S/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)









review=dict(status='reviewed_with_limits',plan_sha256=sha(S/'PLAN.json'),questions_read=100,questions_reauthored=36,questions_retained=64,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),
findings='Every original item with four choices, keys, explanation and both original PNGs examined. Revised36, retained64. Verify Piring/Sumatera Barat/Minangkabau/plate as recognition only, Merak/Jawa Barat/bird inspiration, Gantar/Kalimantan Timur/Dayak Benuaq and Tunjung. No unsupported origin, creation date, universal meanings or named choreography. #6/#20/#54 remove unsafe prop/posture alternatives; #68 shared paper markers, not physical prop manipulation; #79 same observed timeline explicit; #94 fictional clip times not traditional duration; #100 inconsistent table case. Local motif symbols are fictional, never pakem. No gender or culture ranking.',
images={'source_image_references':14,'kept_numbers':[5,10,12,18,25,27,31,36,40,48,61,64,71,82],'new_numbers':[9,23,33,44,57,68,74,94,100],'new_source_count':9,'retained_media_sha256':sha(S/'MEDIA-RETAINED.json'),'media_source_sha256':sha(S/'MEDIA-SOURCE.json'),'media_native_sha256':sha(S/'MEDIA-NATIVE.json'),'media_design_sha256':sha(S/'MEDIA-DESIGN.json'),'visual_review':'Two original PNGs and nine new diagrams visually examined on three contact sheets. #44/#100 intentionally incorrect draft labels marked as needing review, #74 correct initial pairs, #94 fictional durations. Source/native pixels matched; no real performer images or source art copied.','files_deleted':0},
research={'curriculum_path':'docs/kurikulum/kelas-02-sd/seni-tari.md','source':'https://kurikulum.kemendikdasmen.go.id/file/1753929861_manage_file.pdf','guide_read':'Official Fase A pp12–13 and21–23 read from /tmp/audit-seni-tari2025.txt; https://repositori.kemendikdasmen.go.id/33632/1/21.%20Final%20Panduan%20Mata%20Pelajaran%20Seni%20Tari_12_09_2025_Revisi%203.pdf. Grade2 revised2024 pp47,149 https://static.sc.cloudapp.web.id/content/pdf/bukuteks/kurikulum21/Seni_Tari_BG_KLS_II_Rev.pdf local, motif/transisi and appreciation. Official travel https://www.indonesia.travel/id/id/travel-ideas/culture/tari-piring lines135–136,147 (Piring Minangkabau, Sumatera Barat, property and variation only; no techniques, martial art, ritual); https://www.indonesia.travel/us/en/travel-ideas/culture/tari-merak lines132–133 (West Java, peacock inspiration); https://repositori.kemendikdasmen.go.id/17579/ abstract lines17,25–27 Hanatri2019 Gantar Benuaq/Tunjung, East Kalimantan, not full book. KWRI list opened, specific find failed; not relying on it for additional claims. No source text/art copied.'},
difficulty_alignment={'status':'reviewed','draft_tiers':'30 recognition, respect, simple motifs and cultural distinctions;30 source comparison, pattern and evidence;40 finite grouping, symbolic motif transformations, evidence coverage, cultural attribution and constraints','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 existing questions audited,36 revised and64 retained without version change. No new IDs.','Fourteen original refs, nine new diagrams; no originals removed.','Cultural recognition is limited to verified safe facts; paper motif codes are not named traditional choreography. Practical appreciation with teacher remains necessary.','Difficulty editorial, not empirical Olympiad calibration.'])
save(S/'REVIEW.json',review)
print(json.dumps({'stage':'164','questions':100,'revised':36,'retained':64,'plan_sha256':sha(S/'PLAN.json')},ensure_ascii=False))

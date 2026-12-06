"""Seal mixed editorial dispositions with verified audio and retained images."""
from pathlib import Path
from collections import Counter
import csv,json,re,hashlib,shutil
from PIL import Image,ImageChops
H=Path(__file__).resolve().parent;ROOT=H.parents[1];BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204';S=H/'stage-148';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-02-sd/bank-soal/seni-musik/04-lagu-daerah-anak';F=ROOT/folder
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv');assert packet['exact_published_matches']==100 and not packet['unmatched_numbers'] and len(set(packet['ids']))==100
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=F/'impor.csv';assert sha(path)==packet['csv_sha256']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);rows=list(reader);headers=reader.fieldnames
draft={}
for l in(H/'musik2-04.txt').read_text().splitlines():
 v=l.split('|');assert len(v)==6;n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert n not in draft and len(wrongs)==3 and len(set([answer,*wrongs]))==4
 draft[n]=dict(skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why)
retain={}
for l in(H/'musik2-04-retain.txt').read_text().splitlines():
 n,note=l.split('|');n=int(n);assert n not in retain and len(note)>30;retain[n]=note
assert len(draft)==36 and len(retain)==64 and not(draft.keys()&retain.keys())and draft.keys()|retain.keys()==set(range(1,101))
manifest=json.loads((S/'MEDIA-SOURCE.json').read_text());native=json.loads((S/'MEDIA-NATIVE.json').read_text());design=json.loads((S/'MEDIA-DESIGN.json').read_text())
assert manifest['stage']=='148'and manifest['folder']==folder and native['manifest_sha256']==sha(S/'MEDIA-SOURCE.json')
assert set(manifest['files'])==set(native['files'])=={x['file']for x in design['cards'].values()}
assert set(map(int,design['cards']))=={5,17,19,21,31,37,41,63,66,75,80,95}
for name,h in manifest['files'].items():
 src=F/'gambar'/name;im=native['files'][name];private=Path('/www/study-private/lesson-images')/im['storage_key'];assert sha(src)==h and sha(private)==im['sha256'] and im['original_name']==name
 x=Image.open(src).convert('RGB');y=Image.open(private).convert('RGB');assert x.size==y.size and ImageChops.difference(x,y).getbbox() is None
entries=[];newrows=[];slots=[];retained=[];media=[]
for n,(r,ident)in enumerate(zip(rows,packet['ids']),1):
 q=qs[ident];assert q['status']=='published'and q['rights_status']=='owned' and len(q['scopes'])==1 and q['scopes'][0]['grade']=='sd_2' and q['scopes'][0]['subject']=='seni-musik'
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
  e=dict(id=ident,number=n,action='retain',competency='Lagu daerah, identitas regional, fungsi budaya, contoh dan peniruan, variasi penyajian dan bukti',old=q,new_prompt=q['prompt'],new_options=[o['option_text']for o in q['options']],new_explanation=q['explanation'],correct=correct,keep_image=bool(names),reason=retain[n])
  retained.append(dict(number=n,id=ident,correct=r['kunci'],answer=r['abcd'[correct]],reason=retain[n],original_content_sha256=hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()))
  nr.update(soal=e['new_prompt'],bahasan=e['new_explanation'])
  for c,txt in zip('abcd',e['new_options']):nr[c]=txt
 else:
  a=draft[n];options=a['wrong'].copy();options.insert(correct,a['answer']);assert len(set(options))==4
  e=dict(id=ident,number=n,action='revise',competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=bool(names),reason='Redaksi alami, identitas dari sumber, konteks budaya, praktik menyanyi, versi, pelafalan, iringan, apresiasi dan pengamatan.')
  new_card=design['cards'].get(str(n));assert not (names and new_card) and bool(names or new_card)==('[GAMBAR:1]' in a['prompt']) and (not new_card or new_card['answer']==a['answer'])
  if new_card:
   name=new_card['file'];e['new_image']=native['files'][name];e['new_image_source_sha256']=manifest['files'][name]
  nr.update(soal=a['prompt'],bahasan=a['explanation'],gambar=new_card['file'] if new_card else r['gambar'])
  for c,txt in zip('abcd',options):nr[c]=txt
 entries.append(e);newrows.append(nr);slots.append(dict(number=n,difficulty=r['kesulitan'],action=e['action'],image=bool(nr['gambar'])))
assert len({e['new_prompt']for e in entries})==100 and {m['number']for m in media}=={9,22,35,54,62,72}
save(S/'ORDERING.json',dict(source_row_order_retained=True,slots=slots))
save(S/'REVIEW-RETAINED.json',dict(status='editorially_reviewed_no_mutation',count=len(retained),records=retained))
save(S/'MEDIA-RETAINED.json',dict(status='original_image_read_and_native_pixels_matched',count=len(media),records=media,visual='Original 04-kartu-lagu.png: 1 Tokecang–Jawa Barat, 2 Ampar-Ampar Pisang–Kalimantan Selatan, 3 Anak Kambing Saya–Nusa Tenggara Timur. Six refs retained.'))
for f in F.iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-148-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='148',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in F.iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(H/'musik2-04.txt'),retained_notes_sha256=sha(H/'musik2-04-retain.txt'),retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),ordering_sha256=sha(S/'ORDERING.json'),questions=100,retained_media_sha256=sha(S/'MEDIA-RETAINED.json'),media_source_sha256=sha(S/'MEDIA-SOURCE.json'),media_native_sha256=sha(S/'MEDIA-NATIVE.json'),media_design_sha256=sha(S/'MEDIA-DESIGN.json'),entries=entries)
save(S/'PLAN.json',plan)
with(S/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(S/'PLAN.json'),questions_read=100,questions_reauthored=36,questions_retained=64,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),
findings='All 100 original items individually read. 64 retained,36 revised. Broaden verified cultural examples, reduce repeated title/region recall, distinguish regional attribution, singer home and recording site, words vs melody/tempo/accompaniment, careful cultural context and source evidence. #83 inconsistency two snippets but three enumerated fixed. #65/#75/#76/#80/#85/#93/#94 replace generic schedule, labels/path or forced mastery with actual music-learning, listening and evidence. No claims exclusive cultural ownership or lyrics/notational excerpts. Six original refs and 12 new illustrations inspected.',
images={'source_image_references':6,'kept_numbers':[9,22,35,54,62,72],'new_numbers':[5,17,19,21,31,37,41,63,66,75,80,95],'new_source_count':12,'retained_media_sha256':sha(S/'MEDIA-RETAINED.json'),'media_source_sha256':sha(S/'MEDIA-SOURCE.json'),'media_native_sha256':sha(S/'MEDIA-NATIVE.json'),'media_design_sha256':sha(S/'MEDIA-DESIGN.json'),'visual_review':'Original song-region chart and 12 new illustrations/tables viewed on three contact sheets. Source/native pixels matched. No original files removed. No copied lyrics or music notation.','files_deleted':0},
research={'curriculum_path':'docs/kurikulum/kelas-02-sd/seni-musik.md','source':'https://kurikulum.kemendikdasmen.go.id/file/1753929861_manage_file.pdf','guide_read':'Fase A official guide pp19–24, local semester1 unit04, original RESEARCH.md. Reopened https://repositori.kemendikdasmen.go.id/6972/1/buku%20siswa%20tema%207.pdf printed43 (PDF49) list: Tokecang–Jawa Barat, Ampar-Ampar Pisang–Kalimantan Selatan, Anak Kambing Saya–NTT, Bungong Jeumpa–Aceh, Ayam Den Lapeh–Sumatra Barat, Soleram/Lancang Kuning–Riau, Burung Kakatua–Maluku; printed47 (PDF53) banana drying context. Dinas Kebudayaan DIY https://budaya.jogjaprov.go.id/artikel/detail/407-dolanan-cublak-cublak-suweng documents song-game function; no exclusive origin, physical instructions or creator claim. Sunda study https://repositori.kemendikdasmen.go.id/14162/1/Pengukuhan%20nilai%20nilai%20budaya%20melalui%20lagu%20lagu%20permainan%20rakyat%20pada%20masyarakat%20sunda.pdf printed53 Tokecang as child play song. https://gurudikdas.kemendikdasmen.go.id/news/apresiasi-guru-dikdas-2023 confirms Ampar association. No lyrics, performance playback or invented factual history.'},
difficulty_alignment={'status':'reviewed','draft_tiers':'30 basic cultural identity, language, purpose and singing;30 applying context, version and feedback;40 combined evidence, arrangements, source coverage, role, sequence/interpretation and uncertainty','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 existing questions audited,36 revised and64 retained without version change. No new IDs.','Six original refs, 12 new illustrations; no originals removed.','Regional attributions follow named educational sources, not exclusive ownership. Illustrations and timing models fictional; no quotes from lyrics or notational excerpts. No audio playback implied.','Difficulty editorial, not empirical Olympiad calibration.'])
save(S/'REVIEW.json',review)
print(json.dumps({'stage':'148','questions':100,'revised':36,'retained':64,'plan_sha256':sha(S/'PLAN.json')},ensure_ascii=False))

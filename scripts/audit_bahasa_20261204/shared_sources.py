"""Digest-bound synchronization of existing source rows that reference the same bank ID.

A reused ID is reviewed once; copies in grade/program exports are reconciled
without changing category, grade, difficulty, key slot, or non-target rows.
"""
from pathlib import Path
import json,csv,hashlib,re,shutil,os
H=Path(__file__).resolve().parent; ROOT=H.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204')
OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
FIELDS=('soal','a','b','c','d','kunci','bahasan','gambar')
def read_csv(p):
 with p.open(encoding='utf-8-sig',newline='') as f:
  x=csv.DictReader(f);return x.fieldnames,list(x)
def write_csv(p,headers,rows):
 with p.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(rows)
def canonical(t,names):
 return re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'[GAMBAR:'+str(int(m[1]) if m[1].strip().isdigit() else names.index(m[1].strip())+1)+']',t.strip())
def image_items(image_json):
 # The main image is followed by additional images in native marker order.
 im=json.loads(image_json);items=[im,*im.get('additional_images',[])]
 assert all(isinstance(item,dict) and item.get('storage_key') and item.get('original_name') and item.get('sha256') for item in items)
 return items
def matches(row,q):
 names=row['gambar'].split('|') if row['gambar'] else []
 assert canonical(row['soal'],names)==q['prompt']
 assert row['bahasan'].strip()==q['explanation']
 assert [canonical(row[c],names)for c in'abcd']==[o['option_text']for o in q['options']]
 assert 'ABCD'.index(row['kunci'])==next(i for i,o in enumerate(q['options'])if int(o['is_correct']))
 assert bool(names)==bool(q['image_json'])
 # Alias may originally refer to source-local name; after update, native name is required.
 return True
def known_source_hash(packet):
 folder=ROOT/Path(packet['csv']).parent
 actual=sha(folder/'impor.csv')
 if actual==packet['csv_sha256']:return actual
 # Only audit receipts for this campaign may account for a changed file.
 for p in sorted(folder.glob('REVISION-LANGUAGE-20261204-*.json')):
  if json.loads(p.read_text()).get('current_csv_sha256')==actual:return actual
 for p in sorted(folder.glob('SHARED-LANGUAGE-20261204-*.json')):
  if json.loads(p.read_text()).get('current_csv_sha256')==actual:return actual
 raise AssertionError(('Unexpected source modification',str(folder),actual))
def prepare_aliases(S,plan,rows):
 stage=plan['stage']; primary=plan['folder']+'/impor.csv'
 target={e['id']:e for e in plan['entries']};rmap={e['id']:rows[e['number']-1]for e in plan['entries']}
 aliases=[]
 for packet in json.loads((OUT/'ANTRIAN-PAKET.json').read_text()):
  if packet['csv']==primary:continue
  # Historical revisions are immutable archives, not current alternate exports.
  if not re.fullmatch(r'docs/kurikulum/(?:kelas-\d{2}-(?:sd|smp|sma)|pengayaan-(?:sd|smp|sma)/kelas-\d{2}-(?:sd|smp|sma))/bank-soal/[a-z0-9-]+/\d{2}-[a-z0-9-]+(?:/revisi-\d+)?/impor\.csv',packet['csv']):continue
  ids=[int(x) if x is not None else None for x in packet['ids']]
  hits=[(i+1,iid)for i,iid in enumerate(ids)if iid in target]
  if not hits:continue
  assert packet['rows']==len(ids) and packet['exact_published_matches']==sum(x is not None for x in ids)
  folder=ROOT/Path(packet['csv']).parent
  before=known_source_hash(packet);headers,oldrows=read_csv(folder/'impor.csv');assert len(oldrows)==len(ids)
  historical={}
  if packet['unmatched_numbers']:
   # Manually verified superseded SMP8 archives: old root rows retain IDs
   # that no longer have an SMP8 scope after the Dec 1 replacement.
   # No mapping is inferred for any other partial packet.
   verified_history={
    'docs/kurikulum/kelas-08-smp/bank-soal/ipa/07-unsur-senyawa-campuran-dan-pemisahan/impor.csv':list(range(104550,104570)),
    'docs/kurikulum/kelas-08-smp/bank-soal/ipa/04-usaha-energi-serta-pesawat-sederhana/impor.csv':list(range(101619,101624))+list(range(101634,101639))+list(range(101648,101658)),
    'docs/kurikulum/kelas-08-smp/bank-soal/ipa/02-sistem-pencernaan-dan-nutrisi/impor.csv':list(range(114288,114308)),
   }
   assert packet['csv'] in verified_history,('Partial alias mapping requires manual review',packet['csv'])
   assert packet['unmatched_numbers']==list(range(61,81)) and [i+1 for i,x in enumerate(ids)if x is None]==list(range(61,81))
   receipt=json.loads((folder/'import-receipt.json').read_text());provenance=json.loads((folder/'ASAL-BUTIR.json').read_text())
   original_ids=list(map(int,receipt['question_ids']));assert len(original_ids)==len(ids)==len(provenance)
   baseline={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
   for number in packet['unmatched_numbers']:
    ident=original_ids[number-1];assert ident==verified_history[packet['csv']][number-61]
    q=baseline[ident]
    if packet['csv'].endswith('/02-sistem-pencernaan-dan-nutrisi/impor.csv'):
     # Superseded native authored rows are archived, not active aliases; their
     # original provenance has no question_id, so validate the exact receipt,
     # original authoring ordinal/grade/material and baseline fingerprint.
     origin=provenance[number-1]
     assert origin['number']==number and origin['kind']=='baru' and origin['grade']=='smp_8' and origin['subject']=='ipa' and origin['material']==2
     assert q['status']=='archived' and receipt['fingerprints'][number-1]==q['fingerprint']
     assert {(x['grade'],x['subject'])for x in q['scopes']}=={('smp_8','ipa')}
    else:
     assert ident==int(provenance[number-1]['question_id'])
     assert ('smp_8','ipa')not in {(x['grade'],x['subject'])for x in q['scopes']}
    assert matches(oldrows[number-1],q) and ids[number-1] is None
    historical[str(number)]=ident
  else:
   assert all(x is not None for x in ids)
  updated=[r.copy()for r in oldrows]
  for number,iid in hits:
   e=target[iid];row=oldrows[number-1];assert matches(row,e['old'])
   for key in FIELDS:updated[number-1][key]=rmap[iid][key]
   # Must not repurpose a reused question into a different level or key.
   assert row['kunci']==rmap[iid]['kunci'] and row['kesulitan']==rmap[iid]['kesulitan']
  srcfiles={p.name:sha(p)for p in folder.iterdir()if p.is_file()}
  bdir=BACK/f'stage-{stage}-alias-files'/folder.relative_to(ROOT);bdir.mkdir(parents=True,exist_ok=True)
  for name,digest in srcfiles.items():
   dest=bdir/name
   if dest.exists():assert sha(dest)==digest
   else:shutil.copyfile(folder/name,dest);dest.chmod(0o600)
  out=S/'ALIASES'/f'{len(aliases):03}';out.mkdir(parents=True,exist_ok=True)
  write_csv(out/'impor.csv',headers,updated)
  alias=dict(folder=str(folder.relative_to(ROOT)),source_csv_sha256=before,source_files=srcfiles,staged_csv=str((out/'impor.csv').relative_to(S)),staged_csv_sha256=sha(out/'impor.csv'),rows=len(ids),row_ids=ids,hits=[dict(number=n,id=i)for n,i in hits])
  if historical:alias['historical_unmapped_rows']=historical
  aliases.append(alias)
 plan['alias_sources']=aliases
 return aliases
def validate_aliases(S,P,now):
 prepared=[]
 entries={e['id']:e for e in P['entries']}
 root=ROOT/P['folder']
 for a in P.get('alias_sources',[]):
  folder=ROOT/a['folder'];src=folder/'impor.csv'
  assert sha(src)==a['source_csv_sha256']
  for n,h in a['source_files'].items():assert sha(folder/n)==h,('Concurrent shared-source edit',str(folder/n))
  staged=S/a['staged_csv'];assert sha(staged)==a['staged_csv_sha256']
  heads,old=read_csv(src);heads2,rows=read_csv(staged);assert heads==heads2 and len(rows)==len(old)==a['rows']
  hit={r['number']:r['id']for r in a['hits']};copies={}
  for n,(oldrow,row,ident) in enumerate(zip(old,rows,a['row_ids']),1):
   if n not in hit:
    assert row==oldrow,('Unrelated alias row changed',a['folder'],n)
    continue
   assert ident==hit[n] and ident in entries
   q=now[ident];assert matches(row,q)
   assert all(row[k]==oldrow[k]for k in row if k not in FIELDS)
   if row['gambar']:
    names=row['gambar'].split('|');items=image_items(q['image_json'])
    assert names==[im['original_name'] for im in items]
    for name,im in zip(names,items):
     source=root/'gambar'/name;dest=folder/'gambar'/name
     assert source.is_file()
     if dest.exists():assert sha(dest)==sha(source),('Conflicting media name',str(dest))
     else:copies[dest]=source
  prepared.append((a,folder,rows,copies))
 return prepared
def write_aliases(S,P,J,prepared):
 stage=P['stage'];done={e['id']:e for e in J['entries']}
 results=[]
 for a,folder,rows,copies in prepared:
  for dest,source in copies.items():
   dest.parent.mkdir(parents=True,exist_ok=True);assert not dest.exists();shutil.copyfile(source,dest)
  name=f'SHARED-LANGUAGE-20261204-{stage}.json';hit={x['number']:x['id']for x in a['hits']}
  # Publish only changes to existing shared rows, no new IDs or new classifications.
  (folder/'impor.csv').write_bytes((S/a['staged_csv']).read_bytes())
  assert sha(folder/'impor.csv')==a['staged_csv_sha256'];(folder/'impor.csv.sha256').write_text(a['staged_csv_sha256']+'  impor.csv\n')
  record=dict(status='shared_rows_reconciled_not_counted_twice',stage=stage,primary_folder=P['folder'],folder=a['folder'],plan_sha256=J['plan_sha256'],prior_csv_sha256=a['source_csv_sha256'],current_csv_sha256=a['staged_csv_sha256'],shared_rows=len(hit),unrelated_rows_unchanged=len(rows)-len(hit),records=[dict(number=n,id=i,version=done[i]['new_version'],fingerprint=done[i]['fingerprint'])for n,i in hit.items()],files_deleted=0)
  historical=a.get('historical_unmapped_rows',{})
  if historical:
   record['historical_unmapped_rows_preserved']=historical
   record['historical_note']='Superseded archive rows; intact old export identities no longer active for SMP8, not counted as reviewed or active alias hits.'
  # Export retains all rows; note exactly which are covered by language audit.
  prior=sorted(folder.glob('SHARED-LANGUAGE-20261204-*.json'))
  covered={r['id'] for p in prior for r in json.loads(p.read_text())['records']}|set(hit.values())
  save(folder/name,record)
  for n in ['review.json','import-receipt.json','audit.json']:
   p=folder/n
   if not p.exists():continue
   obj=json.loads(p.read_text())
   obj.setdefault('initial_sha256_csv',obj.get('sha256_csv'))
   obj['sha256_csv']=record['current_csv_sha256']
   if n=='import-receipt.json' and 'fingerprints' in obj:
    receipt_ids=[x if x is not None else historical[str(n)] for n,x in enumerate(a['row_ids'],1)]
    assert list(map(int,obj['question_ids']))==receipt_ids
    for idx,i in hit.items():obj['fingerprints'][idx-1]=done[i]['fingerprint']
    if historical:obj['historical_unmapped_rows_preserved']=historical
   if n=='audit.json':
    obj.setdefault('original_image_references',obj.get('gambar',[]));obj['gambar']=[row['gambar'] for row in rows if row['gambar']]
   if n in ['review.json','import-receipt.json']:
    obj.setdefault('initial_sha256_images',obj.get('sha256_images',{}))
    obj['sha256_images']={i:sha(folder/'gambar'/i)for row in rows for i in row['gambar'].split('|')if i}
   obj['latest_shared_language_revision']=name
   obj['language_audit_shared_ids']=sorted(covered)
   obj['language_audit_shared_count']=len(covered)
   obj['language_audit_shared_scope']='Existing shared IDs only; other rows pending unless separately audited.'
   save(p,obj)
  p=folder/'ASAL-BUTIR.json'
  if p.exists():
   obj=json.loads(p.read_text())
   assert isinstance(obj,list)and len(obj)==len(rows)
   for idx,i in hit.items():
    item=obj[idx-1];assert int(item['question_id'])==i
    item['published_revision']={'record':name,'version':done[i]['new_version'],'initial_authoring_historical':True}
   save(p,obj)
  topic=folder.parent.name if re.fullmatch(r'revisi-\d+',folder.name) else folder.name
  title=topic.split('-',1)[1].replace('-',' ').capitalize()
  text=['# '+title+' — naskah sinkron','',f'{len(covered)} dari {len(rows)} baris materi ini sudah tercakup audit melalui paket sumber lain. ID yang sama tidak dihitung dua kali. Status lainnya mengikuti laporan audit.', '']
  if historical:text+=['**Arsip sebelum revisi 1 Desember 2026:** baris 61–80 dipertahankan sebagai riwayat; ID-nya bukan cakupan aktif kelas 8 pada materi ini. Gunakan [versi revisi aktif](revisi-20261201/SOAL-DAN-PEMBAHASAN.md). Baris historis tersebut tidak dihitung sebagai cakupan audit paket ini.','']
  for i,(ident,row)in enumerate(zip(a['row_ids'],rows),1):
   def media(t):
    names=row['gambar'].split('|') if row['gambar'] else []
    return re.sub(r'\[GAMBAR:\s*([^\]]+)\]', lambda m:'\n\n![Ilustrasi soal](gambar/'+(names[int(m[1])-1]if m[1].strip().isdigit() else m[1].strip())+')\n\n',t)
   display_ident=str(ident) if ident is not None else f"{historical[str(i)]} (arsip, bukan cakupan aktif kelas 8)"
   text += [f"## {i}. {row['kesulitan'].capitalize()} — ID {display_ident}",'',media(row['soal']),'']
   text += [f"- **{c.upper()}.** {media(row[c])}"for c in'abcd']
   text += ['',f"**Kunci: {row['kunci']}.** {row['bahasan']}",'']
  (folder/'SOAL-DAN-PEMBAHASAN.md').write_text('\n'.join(text))
  p=folder/'README.md';t=p.read_text();marker=f'<!-- shared-language-20261204-{stage} -->';assert marker not in t
  t+=f'\n\n{marker}\n\n## Sinkronisasi ID bersama — tahap {stage}\n\n1. {len(hit)} baris direkonsiliasi dengan revisi ID yang sama dalam paket sumber; {len(rows)-len(hit)} baris lain tidak berubah pada tahap ini. Kumulatif {len(covered)} ID materi ini telah tercakup audit melalui paket sumber.\n2. Tidak menambah soal atau mengubah cakupan kelas, tingkat kesulitan, maupun posisi kunci. [Bukti per ID]({name}); [naskah sinkron](SOAL-DAN-PEMBAHASAN.md).\n'
  if historical:t+='3. Baris 61–80 pada ekspor lama dipertahankan utuh (ID historis '+', '.join(map(str,historical.values()))+'); gunakan [ekspor revisi 1 Desember](revisi-20261201/impor.csv) untuk cakupan aktif kelas 8. Baris historis itu bukan hit audit bersama.\n'
  p.write_text(t)
  results.append(record)
 save(S/'REKONSILIASI-BERSAMA.json',dict(status='shared_rows_verified',stage=stage,packets=results,shared_rows=sum(x['shared_rows']for x in results),unique_ids_newly_counted=0))
 return results

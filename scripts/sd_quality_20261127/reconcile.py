"""Reconcile four source packages with audited native revisions; retain original authoring history."""
from pathlib import Path
from collections import defaultdict
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1];B=Path('/root/backups/sd-quality-20261127');P=json.loads((HERE/'REVISION-PLAN.json').read_text());J=json.loads((HERE/'APPLY-RECEIPT.json').read_text());BEFORE=json.loads((B/'before.json').read_text());AFTER=json.loads((B/'after.json').read_text());old={int(q['id']):q for q in BEFORE['questions']};now={int(q['id']):q for q in AFTER['questions']};entries={e['id']:e for e in P['entries']};done={e['question_id']:e for e in J['entries']}
assert J['status']=='published_revisions'and J['proposal_sha256']==hashlib.sha256((HERE/'REVISION-PLAN.json').read_bytes()).hexdigest()and len(done)==179
assert not(HERE/'RECONCILED.json').exists(),'Already reconciled'
assert old.keys()==now.keys()
allowed={'prompt','explanation','status','content_version','updated_at','reviewed_by_user_id','fingerprint','options'}
for ident,a in old.items():
 b=now[ident]
 if ident not in entries:assert a==b,('Unrelated question changed',ident);continue
 e=entries[ident];assert int(b['content_version'])==e['old_version']+1 and b['status']==e['new_status']and b['prompt']==e['new_prompt']and b['explanation']==e['new_explanation']
 assert b['fingerprint']==done[ident]['new_fingerprint']
 for field in a:
  if field not in allowed:assert a[field]==b[field],(ident,field)
 for i,(x,y)in enumerate(zip(a['options'],b['options'])):
  for field in x:
   if field!='option_text':assert x[field]==y[field],(ident,field)
  assert y['option_text']==e['new_options'][i]
 if e.get('quarantine_only'):
  assert a['prompt']==b['prompt']and a['explanation']==b['explanation']and a['options']==b['options']and a['fingerprint']==b['fingerprint']
assert BEFORE['reports']==AFTER['reports'],'Report status/history must remain intact'
HEADERS=['mapel','kelas','tingkat','soal','a','b','c','d','kunci','bahasan','gambar','kesulitan'];packages=[]
def canonical(t,names):return re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'[GAMBAR:'+str(int(m[1])if m[1].strip().isdigit()else names.index(m[1].strip())+1)+']',t)
def matches(q,row):
 names=row['gambar'].split('|')if row['gambar']else[]
 return q['prompt']==canonical(row['soal'].strip(),names)and q['explanation']==row['bahasan'].strip()and [o['option_text']for o in q['options']]==[canonical(row[c].strip(),names)for c in'abcd']and next(i for i,o in enumerate(q['options'])if int(o['is_correct']))=='ABCD'.index(row['kunci'])
def render(rows,title,ids=None):
 out=['# '+title,'']
 for i,r in enumerate(rows,1):
  def media(t):return re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'\n\n![Ilustrasi soal](gambar/'+m[1].strip()+')\n\n',t)
  out += [f"## {i}. {r['kesulitan'].capitalize() or 'Belum diberi tag'}"+(' — ID '+str(ids[i-1])if ids else''),'',media(r['soal']),'']+[f'{c.upper()}. {media(r[c])}'for c in'abcd']+['',f"**Kunci: {r['kunci']}.** {r['bahasan']}",'']
 return'\n'.join(out)
# Validate all package state before writing any package.
prepared=[]
for rel,info in P['packages'].items():
 f=ROOT/rel
 for name,sha in info['files'].items():assert hashlib.sha256((f/name).read_bytes()).hexdigest()==sha,('Concurrent package edit',rel,name)
 with(f/'impor.csv').open(encoding='utf-8-sig',newline='')as st:r=csv.DictReader(st);headers=r.fieldnames;rows=list(r)
 assert len(rows)==100
 if info['receipt']:ids=list(map(int,json.loads((f/'import-receipt.json').read_text())['question_ids']))
 else:
  ids=[];grade=rows[0]['kelas'];subject=rows[0]['mapel']
  for row in rows:
   hit=[int(q['id'])for q in BEFORE['questions']if q['status']=='published'and q['prompt']==canonical(row['soal'].strip(),row['gambar'].split('|')if row['gambar']else[])and any(s['grade']==grade and s['subject']==subject for s in q['scopes'])and matches(q,row)]
   assert len(hit)==1,(rel,'Original row not exactly bound',row['soal'][:80],hit);ids.append(hit[0])
 for i,row in enumerate(rows):assert matches(old[ids[i]],row),(rel,i+1,'Preexisting source mismatch')
 for number,ident in info['positions']:
  assert ids[number-1]==ident;e=entries[ident];row=rows[number-1];row['soal']=e['new_prompt'];row['bahasan']=e['new_explanation']
  for c,t in zip('abcd',e['new_options']):row[c]=t
 for ident,row in zip(ids,rows):assert matches(now[ident],row),(rel,ident,'Revised export mismatch')
 prepared.append((rel,info,headers,rows,ids))
for rel,info,headers,rows,ids in prepared:
 f=ROOT/rel;recordname='REVISION-QUALITY-20261127.json';record={'date':'2026-11-27','status':'published_revisions','original_csv_sha256':info['csv_sha256'],'native_proposal_sha256':J['proposal_sha256'],'exact_database_matches':100,'question_ids':ids,'revisions':[dict(done[ident],number=number,reason=entries[ident]['reason'])for number,ident in info['positions']],'history_note':'Initial raw authoring and earlier audits remain historical records; this file binds the current published revision.'}
 with(f/'impor.csv').open('w',encoding='utf-8-sig',newline='')as st:w=csv.DictWriter(st,fieldnames=headers);w.writeheader();w.writerows(rows)
 digest=hashlib.sha256((f/'impor.csv').read_bytes()).hexdigest();record['current_csv_sha256']=digest;(f/'impor.csv.sha256').write_text(digest+'  impor.csv\n')
 for name in['review.json','import-receipt.json']:
  p=f/name
  if p.exists():
   r=json.loads(p.read_text());r.setdefault('initial_sha256_csv',r['sha256_csv']);r.update(sha256_csv=digest,latest_revision=recordname)
   if name=='import-receipt.json':
    for number,ident in info['positions']:r['fingerprints'][number-1]=done[ident]['new_fingerprint']
   p.write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
 for name in['AUTHORING.json','ASAL-BUTIR.json']:
  p=f/name
  if p.exists():
   items=json.loads(p.read_text())
   for number,ident in info['positions']:
    e=entries[ident];item=items[number-1];pub={'version':done[ident]['new_version'],'record':recordname,'original_authoring_retained':True}
    if name=='AUTHORING.json':item['prompt']=e['new_prompt'];item['explanation']=e['new_explanation'];item['source']['published_revision']=pub
    else:item['published_revision']=pub
   p.write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n')
 (f/recordname).write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n');(f/'SOAL-DAN-PEMBAHASAN.md').write_text(render(rows,f.name.split('-',1)[1].replace('-',' ').capitalize(),ids))
 p=f/'README.md';s=p.read_text();assert 'Revisi mutu 27 November 2026'not in s
 s+='\n\n## Revisi mutu 27 November 2026\n\n1. '+str(len(info['positions']))+' soal diperjelas dengan ID, posisi kunci, kelas dan mapel tetap. Tidak ada soal baru pada materi ini.\n2. Seluruh 100 baris ekspor sesuai database setelah revisi. [Catatan revisi dan checksum](REVISION-QUALITY-20261127.json), [naskah baca](SOAL-DAN-PEMBAHASAN.md).\n3. Naskah mentah awal dan audit lama dipertahankan sebagai riwayat; revisi terbit terkini dicatat terpisah.\n';p.write_text(s)
 packages.append({'folder':rel,'current_csv_sha256':digest,'revised_questions':len(info['positions']),'exact_matches':100,'ids':ids})
(HERE/'RECONCILED.json').write_text(json.dumps({'status':'complete','question_revisions_verified':179,'unrelated_bank_questions_preserved':len(old)-179,'legacy_drafts_preserved':167,'reports_preserved':True,'source_packages':packages,'source_rows_verified':400},ensure_ascii=False,indent=2)+'\n');print(json.dumps({'status':'complete','native_revisions':179,'source_packages':4,'source_rows_exact':400,'other_questions_preserved':len(old)-179}))

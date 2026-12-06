"""Verify the native changes and reconcile only the digest-bound source packet."""
from pathlib import Path
from shared_sources import validate_aliases,write_aliases,read_csv,matches
from collections import Counter
import json,csv,re,hashlib,sys,os
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1];BACK=Path('/root/backups/audit-bahasa-20261204')
stage=sys.argv[1];assert re.fullmatch(r'(?:0[1-9]|[1-9][0-9]{1,2})',stage)
S=HERE/f'stage-{stage}';P=json.loads((S/'PLAN.json').read_text());J=json.loads((S/'RECEIPT.json').read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
assert not(S/'RECONCILED.json').exists(),'Reconciliation already complete'
assert J['status']=='published_revisions'and J['plan_sha256']==sha(S/'PLAN.json')
before=json.loads((BACK/('bank.json'if stage=='01'else f'after-{int(stage)-1:02}.json')).read_text())
after=json.loads((BACK/f'after-{stage}.json').read_text());old={int(q['id']):q for q in before['questions']};now={int(q['id']):q for q in after['questions']}
entries={e['id']:e for e in P['entries']};done={e['id']:e for e in J['entries']}
assert old.keys()==now.keys();assert entries.keys()==done.keys()
allowed={'prompt','explanation','content_version','updated_at','reviewed_by_user_id','fingerprint','options','image_json'}
for ident,a in old.items():
 b=now[ident]
 if ident not in entries:assert a==b,('Unrelated bank question changed',ident);continue
 e=entries[ident];assert a==e['old']
 assert b['prompt']==e['new_prompt']and b['explanation']==e['new_explanation']and b['fingerprint']==done[ident]['fingerprint']
 action=e.get('action','revise');assert action in {'revise','retain'} and done[ident].get('action','revise')==action
 assert int(b['content_version'])==int(a['content_version'])+(action=='revise')
 if action=='retain':assert a==b,('Retained question drift',ident)
 assert (json.loads(b['image_json']) if b['image_json'] else None)==(e.get('new_image') or (json.loads(a['image_json']) if e['keep_image'] and a['image_json'] else None))
 for k in a:
  if k not in allowed:assert a[k]==b[k],(ident,k)
 for i,(x,y)in enumerate(zip(a['options'],b['options'])):
  for k in x:
   if k!='option_text':assert x[k]==y[k],(ident,k)
  assert y['option_text']==e['new_options'][i]
folder=ROOT/P['folder'];assert 0<len(entries)<P['source_row_count']==len(P['source_row_ids'])
assert len(set(P['source_row_ids']))==P['source_row_count']
for name,digest in P['source_files'].items():assert sha(folder/name)==digest,('Concurrent source edit',name)
heads,source=read_csv(folder/'impor.csv');heads2,rows=read_csv(S/'impor.csv')
assert heads==heads2==P['headers'] and len(rows)==len(source)==P['source_row_count']==100
proof=json.loads((S/'PRIOR-REVIEWED.json').read_text())
assert sha(S/'PRIOR-REVIEWED.json')==P['prior_proof_sha256'] and proof['records']==P['prior_reviewed'] and proof['count']==len(P['prior_reviewed'])
prior={e['number']:e for e in P['prior_reviewed']};target={e['number']:e for e in P['entries']}
assert set(prior)|set(target)==set(range(1,101)) and not(set(prior)&set(target))
for n,(r,row,ident)in enumerate(zip(source,rows,P['source_row_ids']),1):
 assert matches(row,now[ident])
 if n in prior:
  e=prior[n];p=HERE/f"stage-{e['stage']}"/'PLAN.json';assert sha(p)==e['plan_sha256']
  assert e['id']==ident and old[ident]==now[ident] and row==r
  assert int(now[ident]['content_version'])==int(e['version']) and now[ident]['fingerprint']==e['fingerprint']
  assert sha(folder/f"SHARED-LANGUAGE-20261204-{e['stage']}.json")==e['shared_receipt_sha256']
 else:
  e=target[n];assert e['id']==ident and matches(r,old[ident])
  assert all(row[k]==r[k]for k in row if k not in ('soal','a','b','c','d','bahasan','gambar'))
  if row['gambar']:assert row['gambar']==r['gambar'] and e['keep_image'] and not e.get('new_image')
assert Counter(x['kesulitan']for x in rows)=={'mudah':30,'sedang':30,'sulit':40}
revised=sum(e.get('action','revise')=='revise'for e in entries.values());retained=len(entries)-revised
assert J['questions']==P['questions']==len(entries) and J['questions_revised']==revised and J['questions_retained']==retained
aliases=validate_aliases(S,P,now)
name=f'REVISION-LANGUAGE-20261204-{stage}.json'
record=dict(status='published_revisions',date='2026-12-06',stage=stage,plan_sha256=J['plan_sha256'],source_csv_sha256=P['source_csv_sha256'],current_csv_sha256=sha(S/'impor.csv'),questions_reviewed=len(entries),questions_reauthored=revised,questions_retained=retained,question_ids=list(entries),readback_exact_matches=len(entries),packet_rows_exact=len(rows),previously_reviewed_rows_preserved=len(prior),prior_proof_sha256=P['prior_proof_sha256'],revisions=J['entries'],ids_options_keys_scopes_status_preserved=True,original_images_retained_on_disk=True,review_file=str((S/'REVIEW.json').relative_to(ROOT)),limits=json.loads((S/'REVIEW.json').read_text())['limits'])
# Verify all receipt mappings and metadata before writing the current source.
receipt=folder/'import-receipt.json';ir=json.loads(receipt.read_text());assert list(map(int,ir['question_ids']))==P['source_row_ids']
if 'fingerprints'in ir:
 assert len(ir['fingerprints'])==100
 for n,ident in enumerate(P['source_row_ids'],1):assert ir['fingerprints'][n-1]==old[ident]['fingerprint']
provenance=folder/'ASAL-BUTIR.json';pro=json.loads(provenance.read_text());assert len(pro)==100
for n,(item,ident) in enumerate(zip(pro,P['source_row_ids']),1):
 # Shared provenance can store the original source ordinal, not this export ordinal.
 if 'question_id' in item:
  assert int(item['question_id'])==ident
  if n in prior:assert int(prior[n]['id'])==ident
 else:
  assert int(item['number'])==n and n in target and item.get('kind')=='baru' and int(ir['question_ids'][n-1])==ident
  assert item.get('manually_authored') is True or (isinstance(item.get('design'),str) and bool(item.get('verification')))
# Persist the exact 100-row export, with only the new twenty editorial changes.
(folder/'impor.csv').write_bytes((S/'impor.csv').read_bytes())
(folder/'impor.csv.sha256').write_text(record['current_csv_sha256']+'  impor.csv\n')
out=['# '+folder.name.split('-',1)[1].replace('-',' ').capitalize()+' — versi terkurasi','',f'Seluruh {len(rows)} baris terkurasi: {len(prior)} ID telah diperiksa melalui paket sumber sebelumnya dan {len(entries)} ID unik pada tahap ini. ID sebelumnya tidak dihitung ulang.','']
for n,(r,ident)in enumerate(zip(rows,P['source_row_ids']),1):
 def media(t):
  names=r['gambar'].split('|')if r['gambar']else[]
  return re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'\n\n![Ilustrasi soal](gambar/'+(names[int(m[1])-1]if m[1].strip().isdigit()else m[1].strip())+')\n\n',t)
 out += [f"## {n}. {r['kesulitan'].capitalize()} — ID {ident}",'',media(r['soal']),'']
 out += [f"- **{c.upper()}.** {media(r[c])}"for c in'abcd']
 out += ['',f"**Kunci: {r['kunci']}.** {r['bahasan']}",'']
(folder/'SOAL-DAN-PEMBAHASAN.md').write_text('\n'.join(out))
for fname in ['review.json','import-receipt.json','audit.json']:
 p=folder/fname
 if not p.exists():continue
 d=json.loads(p.read_text());d.setdefault('initial_sha256_csv',d.get('sha256_csv'));d['sha256_csv']=record['current_csv_sha256'];d['latest_revision']=name;d['language_audit_total_covered']=len(rows)
 if fname=='import-receipt.json'and'fingerprints'in d:
  for n,e in target.items():d['fingerprints'][n-1]=done[e['id']]['fingerprint']
 save(p,d)
for n,e in target.items():pro[n-1]['published_revision']={'record':name,'version':done[e['id']]['new_version'],'initial_authoring_historical':True}
save(provenance,pro);save(folder/name,record)
p=folder/'README.md';t=p.read_text();marker=f'<!-- language-review-20261204-{stage} -->';assert marker not in t
t+=f'\n\n{marker}\n\n## Penyelesaian audit materi — tahap {stage}\n\n1. {len(entries)} ID yang belum dikurasi ditelaah; {revised} direvisi, {retained} dipertahankan. {len(prior)} ID sebelumnya tetap identik dan tidak dihitung ulang. Seluruh 100 baris terverifikasi dalam ekspor terkini (30 mudah, 30 sedang, 40 sulit).\n2. [Jurnal revisi]({name}) dan [naskah lengkap](SOAL-DAN-PEMBAHASAN.md). ID, opsi, posisi kunci, kelas, mapel, status dan tingkat kesulitan tetap. Penilaian sulit masih editorial, bukan kalibrasi lomba.\n'
p.write_text(t)
alias_result=write_aliases(S,P,J,aliases)
result=dict(status='reconciled',stage=stage,questions=len(entries),questions_revised=revised,questions_retained=retained,unrelated_unique_questions_preserved=len(now)-len(entries),source_rows_exact=len(entries),packet_rows_exact=len(rows),previously_reviewed_rows_preserved=len(prior),prior_proof_sha256=P['prior_proof_sha256'],source_csv_sha256=record['current_csv_sha256'],new_questions=0,limits=record['limits'])
if alias_result:result.update(shared_source_packets=len(alias_result),shared_source_rows=sum(x['shared_rows']for x in alias_result))
save(S/'RECONCILED.json',result)
public=ROOT/'docs/kurikulum/audit-bahasa-20261204'/f'tahap-{stage}';public.mkdir(exist_ok=True)
for dest,src in [('HASIL.json',S/'RECONCILED.json'),('KURASI.json',S/'REVIEW.json'),('BUKTI-REVISI.json',S/'RECEIPT.json'),('PRIOR-REVIEWED.json',S/'PRIOR-REVIEWED.json')]:save(public/dest,json.loads(src.read_text()))
print(json.dumps(result,ensure_ascii=False))

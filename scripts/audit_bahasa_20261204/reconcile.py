"""Verify the native changes and reconcile only the digest-bound source packet."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,sys
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1];BACK=Path('/root/backups/audit-bahasa-20261204')
stage=sys.argv[1];assert re.fullmatch(r'\d{2}',stage)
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
 assert int(b['content_version'])==int(a['content_version'])+1
 assert b['image_json']==(a['image_json']if e['keep_image']else None)
 for k in a:
  if k not in allowed:assert a[k]==b[k],(ident,k)
 for i,(x,y)in enumerate(zip(a['options'],b['options'])):
  for k in x:
   if k!='option_text':assert x[k]==y[k],(ident,k)
  assert y['option_text']==e['new_options'][i]
folder=ROOT/P['folder']
for name,digest in P['source_files'].items():assert sha(folder/name)==digest,('Concurrent source edit',name)
with(S/'impor.csv').open(encoding='utf-8-sig',newline='')as f:rows=list(csv.DictReader(f))
assert len(rows)==len(entries)==100
for e,row in zip(P['entries'],rows):
 q=now[e['id']];assert row['soal']==q['prompt']and row['bahasan']==q['explanation']
 assert [row[c]for c in'abcd']==[o['option_text']for o in q['options']]
 assert 'ABCD'.index(row['kunci'])==next(i for i,o in enumerate(q['options'])if int(o['is_correct']))
 assert bool(row['gambar'])==bool(q['image_json'])
recordname=f'REVISION-LANGUAGE-20261204-{stage}.json'
record=dict(status='published_revisions',date='2026-12-04',stage=stage,plan_sha256=J['plan_sha256'],source_csv_sha256=P['source_csv_sha256'],current_csv_sha256=sha(S/'impor.csv'),questions_reauthored=len(entries),question_ids=list(entries),readback_exact_matches=len(entries),revisions=J['entries'],ids_options_keys_scopes_status_preserved=True,original_images_retained_on_disk=True,review_file=str((S/'REVIEW.json').relative_to(ROOT)),limits=json.loads((S/'REVIEW.json').read_text())['limits'])
# All readbacks and source digests verified before the first source-file mutation.
(folder/'impor.csv').write_bytes((S/'impor.csv').read_bytes())
(folder/'impor.csv.sha256').write_text(record['current_csv_sha256']+'  impor.csv\n')
out=['# '+P['folder'].split('/')[-1].split('-',1)[1].replace('-',' ').capitalize()+' — revisi bahasa 4 Desember 2026','', 'Pilihan ganda ini melatih pemahaman dan penalaran atas teks. Keterampilan menulis atau menceritakan kembali secara mandiri tetap memerlukan tugas praktik.','']
for e,row in zip(P['entries'],rows):
 def media(t):
  names=row['gambar'].split('|')if row['gambar']else[]
  return re.sub(r'\[GAMBAR:(\d+)\]',lambda m:'\n\n![Kartu pengalaman](gambar/'+names[int(m[1])-1]+')\n\n',t)
 level={'susah':'Sulit','sulit':'Sulit','sedang':'Sedang','mudah':'Mudah'}[row['kesulitan']]
 out += [f"## {e['number']}. {level} — ID {e['id']}",'',media(row['soal']),'']
 out += [f"- **{c.upper()}.** {media(row[c])}"for c in'abcd']
 out += ['',f"**Kunci: {row['kunci']}.** {row['bahasan']}",'']
(folder/'SOAL-DAN-PEMBAHASAN.md').write_text('\n'.join(out))
for name in ['review.json','import-receipt.json']:
 p=folder/name
 if not p.exists():continue
 d=json.loads(p.read_text());d.setdefault('initial_sha256_csv',d.get('sha256_csv'));d['sha256_csv']=record['current_csv_sha256'];d['latest_revision']=recordname
 if name=='import-receipt.json'and'fingerprints'in d:
  assert list(map(int,d['question_ids']))==list(entries)
  d['fingerprints']=[done[i]['fingerprint']for i in entries]
 save(p,d)
p=folder/'audit.json'
if p.exists():
 d=json.loads(p.read_text());d.setdefault('original_image_references',d.get('gambar',[]));d['gambar']=[r['gambar']for r in rows if r['gambar']];d['latest_revision']=recordname;d['sha256_csv']=record['current_csv_sha256'];save(p,d)
save(folder/recordname,record)
for name in ['AUTHORING.json','ASAL-BUTIR.json']:
 p=folder/name
 if p.exists():
  d=json.loads(p.read_text())
  if isinstance(d,list):
   for item,e in zip(d,P['entries']):item['published_revision']={'record':recordname,'version':done[e['id']]['new_version'],'initial_authoring_historical':True}
   save(p,d)
p=folder/'README.md';t=p.read_text();marker=f'<!-- language-review-20261204-{stage} -->';assert marker not in t
media_note=(str(sum(bool(e['old']['image_json'])and not e['keep_image']for e in P['entries']))+' rujukan gambar yang tidak membantu dilepas; berkas gambar asli tetap disimpan.')if any(bool(e['old']['image_json'])and not e['keep_image']for e in P['entries'])else'Tidak ada perubahan media.'
t+='\n\n'+marker+'\n\n## Revisi bahasa 4 Desember 2026\n\n1. Seluruh 100 soal materi ini dirancang ulang untuk mengganti pola monoton; opsi dan pembahasan ikut diperbaiki. Komposisi tetap 30 mudah, 30 sedang, 40 sulit.\n2. ID soal/opsi, posisi kunci, kelas/mapel, status aktif, dan tag kesulitan tetap. '+media_note+'\n3. [Jurnal revisi](%s), [soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [laporan audit berjalan](../../../audit-bahasa-20261204/README.md).\n4. Jurnal lama adalah riwayat, bukan bukti bahwa versi ini sudah diaudit pada tanggal lama. Tantangan sulit merupakan penalaran editorial sesuai usia, belum kalibrasi lomba.\n'%recordname
# Link from packet (class/bank/subject/material) to docs/kurikulum requires four ascents.
t=t.replace('../../../audit-bahasa-20261204/README.md','../../../../audit-bahasa-20261204/README.md')
p.write_text(t)
result=dict(status='reconciled',stage=stage,questions=len(entries),unrelated_unique_questions_preserved=len(old)-len(entries),source_rows_exact=len(rows),source_csv_sha256=record['current_csv_sha256'],new_questions=0,limits=record['limits'])
save(S/'RECONCILED.json',result)
public=ROOT/'docs/kurikulum/audit-bahasa-20261204'/f'tahap-{stage}';public.mkdir(exist_ok=True)
for name,source in [('HASIL.json',S/'RECONCILED.json'),('KURASI.json',S/'REVIEW.json'),('BUKTI-REVISI.json',S/'RECEIPT.json')]:save(public/name,json.loads(source.read_text()))
print(json.dumps(result,ensure_ascii=False))

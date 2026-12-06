"""Resolve only grade 1 Social/Coding rows where the explicit image marker is valid but CSV gambar is blank. No DB or source writes."""
from pathlib import Path
import json,csv,re,hashlib
from collections import defaultdict
from PIL import Image,ImageChops
H=Path(__file__).resolve().parent;R=H.parents[1];A=R/'docs/kurikulum/audit-bahasa-20261204';B=Path('/root/backups/audit-bahasa-20261204/bank.json');Q=A/'ANTRIAN-PAKET.json'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
packets=json.loads(Q.read_text());bank=json.loads(B.read_text())['questions'];idx=defaultdict(list)
for q in bank:
 if q['status']=='published'and len(q['scopes'])==1 and q['scopes'][0]['grade']=='sd_1':
  idx[(q['scopes'][0]['subject'],q['prompt'])].append(q)
all_assigned={i for p in packets for i in p['ids']if i is not None}
resolved=[];fixed=[]
for p in packets:
 if 'kelas-01-sd' not in p['csv'] or not any(k in p['csv']for k in ('pengayaan-sosial-olimpiade-ips','koding-dan-kecerdasan-artifisial-pradasar')):continue
 path=R/p['csv'];assert sha(path)==p['csv_sha256'];rows=list(csv.DictReader(path.open(encoding='utf-8-sig')))
 pp=dict(p,ids=list(p['ids']),resolved_numbers=[])
 for n in p['unmatched_numbers']:
  row=rows[n-1];assert not row['gambar']
  names=re.findall(r'\[GAMBAR:\s*([^\]]+)\]',row['soal']);assert len(names)==1
  name=names[0];canonical=re.sub(r'\[GAMBAR:\s*[^\]]+\]','[GAMBAR:1]',row['soal'].strip())
  candidates=[q for q in idx[(row['mapel'],canonical)] if q['scopes'][0]['difficulty']==row['tingkat'] and q['explanation']==row['bahasan'].strip() and [o['option_text']for o in q['options']]==[row[c].strip()for c in'abcd'] and 'ABCD'[next(i for i,o in enumerate(q['options'])if int(o['is_correct']))]==row['kunci'] and q['image_json']]
  assert len(candidates)==1,(p['csv'],n,len(candidates))
  q=candidates[0];ident=int(q['id']);assert ident not in all_assigned;all_assigned.add(ident)
  im=json.loads(q['image_json']);assert im['original_name']==name
  src=path.parent/'gambar'/name;native=Path('/www/study-private/lesson-images')/im['storage_key'];assert sha(native)==im['sha256']
  a=Image.open(src).convert('RGB');b=Image.open(native).convert('RGB');assert a.size==b.size and ImageChops.difference(a,b).getbbox() is None
  pp['ids'][n-1]=ident;pp['resolved_numbers'].append(n)
  resolved.append(dict(csv=p['csv'],number=n,id=ident,source_image=name,source_sha256=sha(src),native_sha256=sha(native),source_csv_sha256=sha(path),unique_match_count=1,scope=q['scopes'][0],prompt_options_explanation_key_exact_after_marker_normalization=True,pixel_exact=True))
 assert len(pp['ids'])==len(set(pp['ids']))==100 and None not in pp['ids']
 pp['resolved_published_matches']=100;fixed.append(pp)
assert len(fixed)==16 and len(resolved)==13
(A/'RESOLUSI-MARKER-SD1-SOSIAL-KODING.json').write_text(json.dumps(dict(status='resolved_mapping_only',baseline_sha256=sha(B),queue_sha256=sha(Q),packets=fixed,resolved=resolved,limits=['Mapping evidence, not editorial review. No source or DB writes.']),ensure_ascii=False,indent=2)+'\n')
print(len(fixed),'packets; supplemental',len(resolved),'missing image column rows resolved exact')

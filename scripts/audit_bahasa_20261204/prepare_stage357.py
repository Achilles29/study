from pathlib import Path
from shared_sources import read_csv,write_csv,matches,known_source_hash,prepare_aliases
import json,hashlib,shutil
from PIL import Image,ImageChops
from collections import Counter
H=Path(__file__).resolve().parent;ROOT=H.parents[1];OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204';BACK=Path('/root/backups/audit-bahasa-20261204');S=H/'stage-357';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/pengayaan-sd/kelas-04-sd/bank-soal/logika-dan-berpikir-kritis/04-data-skala-dan-rata-rata-awal';F=ROOT/folder
packets=json.loads((OUT/'ANTRIAN-PAKET.json').read_text());packet=next(p for p in packets if p['csv']==folder+'/impor.csv');assert packet['exact_published_matches']==100 and not packet['unmatched_numbers']and len(set(packet['ids']))==100
headers,rows=read_csv(F/'impor.csv');source_hash=known_source_hash(packet)
assert source_hash==sha(F/'impor.csv')==(F/'impor.csv.sha256').read_text().split()[0]
baseline={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
current={int(q['id']):q for q in json.loads((BACK/'after-356.json').read_text())['questions']}
previous={}
for p in H.glob('stage-*/PLAN.json'):
 if not(p.parent/'RECONCILED.json').is_file():continue
 for e in json.loads(p.read_text())['entries']:
  assert e['id']not in previous;previous[e['id']]=(p,e)
draft={}
for l in(H/'logika4-04-partial.txt').read_text().splitlines():
 n,skill,q,a,w,why=l.split('|');n=int(n);assert n not in draft
 assert len(w.split('~'))==3 and len(set([a,*w.split('~')]))==4
 draft[n]=(skill,q,a,w.split('~'),why)
assert set(draft)==set(range(22,31))|set(range(52,61))|set(range(89,101))
entries=[];prior=[];media=[];newrows=[r.copy()for r in rows]
sharedfile=F/'SHARED-LANGUAGE-20261204-285.json';shared=json.loads(sharedfile.read_text());sharedids={x['number']:x for x in shared['records']};assert len(sharedids)==70
for n,(r,i)in enumerate(zip(rows,packet['ids']),1):
 q=current[i];assert matches(r,q)and q['status']=='published'
 if n not in draft:
  p,e=previous[i];assert p.parent.name=='stage-285'and sharedids[n]['id']==i and shared['plan_sha256']==sha(p)
  assert q['prompt']==e['new_prompt']and q['explanation']==e['new_explanation']and [x['option_text']for x in q['options']]==e['new_options']
  assert int(q['content_version'])==sharedids[n]['version']and q['fingerprint']==sharedids[n]['fingerprint']
  prior.append(dict(number=n,id=i,stage='285',plan_sha256=sha(p),shared_receipt_sha256=sha(sharedfile),version=q['content_version'],fingerprint=q['fingerprint']))
  continue
 assert i not in previous and n not in sharedids and q==baseline[i]and q['rights_status']=='owned'
 sc={('sd_4','logika-dan-berpikir-kritis')}
 if n<=60:sc.add(('sd_5','logika-dan-berpikir-kritis'))
 if n in {26,27,28,29,30,52,54,55,57,60}:sc|={('sd_6','logika-dan-berpikir-kritis'),('smp_7','logika-dan-riset'),('smp_8','logika-dan-riset')}
 assert {(s['grade'],s['subject'])for s in q['scopes']}==sc
 skill,prompt,a,w,why=draft[n];correct='ABCD'.index(r['kunci']);options=w.copy();options.insert(correct,a)
 names=r['gambar'].split('|')if r['gambar']else []
 assert bool(names)==bool(q['image_json'])==('[GAMBAR:1]'in prompt)
 if names:
  assert len(names)==1
  im=json.loads(q['image_json']);src=F/'gambar'/names[0];native=Path('/www/study-private/lesson-images')/im['storage_key']
  assert im['original_name']==names[0] and sha(native)==im['sha256'];x=Image.open(src).convert('RGB');y=Image.open(native).convert('RGB');assert x.size==y.size and ImageChops.difference(x,y).getbbox()is None
  media.append(dict(number=n,id=i,source=names[0],source_sha256=sha(src),native_sha256=sha(native),pixels_match=True,disposition='kept'))
 e=dict(id=i,number=n,action='revise',competency=skill,old=q,new_prompt=prompt,new_options=options,new_explanation=why,correct=correct,keep_image=bool(names),reason='Natural data scope, graphical scales, missing values, fair-share mean and weighted totals, constrained distributions and intersection; ID and tier preserved.')
 entries.append(e);newrows[n-1].update(soal=prompt,bahasan=why,**dict(zip('abcd',options)))
assert len(entries)==30 and len(prior)==70 and Counter(rows[e['number']-1]['kesulitan']for e in entries)=={'mudah':9,'sedang':9,'sulit':12}
assert len({r['soal']for r in newrows})==100
for p in F.iterdir():
 if not p.is_file():continue
 dest=BACK/'stage-357-files'/p.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(p)
 else:shutil.copyfile(p,dest);dest.chmod(0o600)
assert {r['number']for r in media}==set()
save(S/'MEDIA-RETAINED.json',dict(status='original_image_read_and_native_pixels_matched',count=len(media),records=media,visual='No media on the new 30; media on prior70 kept without changes.'))
save(S/'PRIOR-REVIEWED.json',dict(status='already_reviewed_preserve_no_new_count',records=prior,count=70))
plan=dict(stage='357',folder=folder,headers=headers,source_csv_sha256=source_hash,source_files={p.name:sha(p)for p in F.iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(H/'logika4-04-partial.txt'),questions=len(entries),source_row_count=100,source_row_ids=packet['ids'],prior_reviewed=prior,prior_proof_sha256=sha(S/'PRIOR-REVIEWED.json'),retained_media_sha256=sha(S/'MEDIA-RETAINED.json'),entries=entries)
aliases=prepare_aliases(S,plan,newrows);assert len(aliases)==4 and sorted(len(x['hits'])for x in aliases)==[10,10,10,18]
assert {a['folder']for a in aliases}=={'docs/kurikulum/pengayaan-sd/kelas-05-sd/bank-soal/logika-dan-berpikir-kritis/04-data-grafik-dan-ukuran-ringkas','docs/kurikulum/pengayaan-sd/kelas-06-sd/bank-soal/logika-dan-berpikir-kritis/04-statistik-sampel-dan-ketidakpastian','docs/kurikulum/pengayaan-smp/kelas-07-smp/bank-soal/logika-dan-riset/05-tabel-hasil-dan-pola','docs/kurikulum/pengayaan-smp/kelas-08-smp/bank-soal/logika-dan-riset/02-pengambilan-sampel'}
save(S/'PLAN.json',plan);write_csv(S/'impor.csv',headers,newrows)
save(S/'REVIEW.json',dict(status='reviewed_with_limits',plan_sha256=sha(S/'PLAN.json'),questions_read=30,questions_reauthored=30,questions_retained=0,original_questions_read=30,editorial_passes=2,content_and_editorial_readings=True,previously_reviewed_rows_preserved=70,findings='Read30 original prompts, options, keys and explanations; revised nine easy,nine moderate,twelve difficult. Scope, units, missing vs zero, pictogram scale, truncated axes, fair-share mean, range, updated and weighted totals, constrained distribution, prediction status and set intersection. Prior70 stage285 exactly preserved. No new media. Foundational graph and sample-summary questions shared in SD5 (18) and SD6/SMP7/SMP8 (10 each), 48 shared rows reconciled.',
images={'retained_numbers':[],'retained_media_sha256':sha(S/'MEDIA-RETAINED.json'),'source_image_references':0,'new':0},
research={'curriculum_path':'docs/kurikulum/pengayaan-sd/kelas-04-sd/logika-dan-berpikir-kritis.md','source':'Local Fase B enrichment semester1 unit4 and RESEARCH; ABS central tendency and statistical presentation, NRICH Bird Watch on mean limits, fictional data only. No national mandatory topic claim.','support_sources':['https://www.abs.gov.au/statistics/understanding-statistics/statistical-terms-and-concepts/measures-central-tendency','https://www.abs.gov.au/ausstats/abs%40.nsf/lookup/1500.0chapter92010','https://nrich.maths.org/problems/bird-watch']},
limits=['30 newly reviewed unique IDs; previously reviewed 70 preserved exactly.','Editorial difficulty, not empirically calibrated competition items.','No empirical contest calibration; arithmetic independently enumerated.']))
print('30 entries,70 already reviewed',sha(S/'PLAN.json'))

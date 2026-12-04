"""Select relevant published prerequisites without changing any shared source."""
from pathlib import Path
from collections import Counter
import json,re
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
assert not any((HERE.parents[1]/'docs/kurikulum/kelas-06-sd/bank-soal').rglob('import-receipt.json')), 'Published grade6 packages are frozen; use a recorded revision.'
BACKUP=Path('/root/backups/sd6-stage1-20261123')
snapshots={g:{(int(q['id']),q['subject']):q for q in json.loads((BACKUP/f'before-grade{g}.json').read_text())['questions']}for g in[4,5]}
manifest={}
def add(sub,n,grade,srcsub,topic,skills=None,take=None):
 route='pengayaan-sd/'if srcsub.startswith('pengayaan-')else''
 p=ROOT/f'docs/kurikulum/{route}kelas-0{grade}-sd/bank-soal'/srcsub/topic
 ids=json.loads((p/'import-receipt.json').read_text())['question_ids']
 authored={q.get('prompt',q.get('existing',{}).get('prompt','')):q.get('source',{}).get('skill','')for q in json.loads((p/'AUTHORING.json').read_text())}if(p/'AUTHORING.json').exists()else{}
 pool=[]
 for number,ident in enumerate(ids,1):
  q=snapshots[grade][int(ident),srcsub]
  if q['question_difficulty']=='hard':continue
  if skills and authored.get(q['prompt'])not in skills:continue
  if re.search(r'\bP ada\b|\bdi atasi\b',q['prompt']+' '+q['explanation']):continue
  pool.append({'existing':q,'difficulty':{'easy':'mudah','medium':'sedang'}[q['question_difficulty']],'source':{'kind':'shared_reviewed_foundation','folder':str(p.relative_to(ROOT)),'number':number,'question_id':int(ident),'fingerprint':q['fingerprint'],'content_version':int(q['content_version']),'source_subject':srcsub,'target_subject':sub,'target_grade':'sd_6','target_material':n}})
 if take:pool=[q for level in['mudah','sedang']for q in[q for q in pool if q['difficulty']==level][:take]]
 manifest.setdefault(sub,{}).setdefault(str(n),[]).extend(pool)
def folders(subject):return{int(p.name[:2]):p.name for p in(ROOT/'docs/kurikulum/kelas-05-sd/bank-soal'/subject).glob('[0-9]*')}
mf=folders('matematika')
for src in[2,3]:add('matematika',1,5,'matematika',mf[src],take=15)
for src in[4,5]:add('matematika',2,5,'matematika',mf[src],take=15)
add('matematika',4,4,'matematika','05-pola-dan-kalimat-matematika')
add('matematika',5,5,'matematika',mf[6],skills={'luas persegi panjang','keliling persegi','luas segitiga','sisi dari luas','bingkai di dalam','bangun berbentuk L','keliling dengan celah','ubin','konversi luas'})
add('matematika',6,5,'matematika',mf[7],skills={'kubus satuan','kubus berlapis','tinggi tumpukan','mengisi kotak','satu lapisan hilang','dimensi dari tampak'})
add('matematika',7,5,'matematika',mf[7],skills={'kerangka balok','luas enam sisi','tampak atas','mengurai bangun','menghitung kolom','jaring-jaring dan sisi berhadapan'})
add('matematika',8,5,'matematika',mf[8])
lf=folders('bahasa-indonesia')
for target,src in{1:1,3:3,4:5,5:2,6:6,7:4,8:8}.items():add('bahasa-indonesia',target,5,'bahasa-indonesia',lf[src])
sf=folders('ipas')
for target,src in{1:1,3:3,6:7,8:8}.items():add('ipas',target,5,'ipas',sf[src])
add('ipas',2,5,'ipas',sf[2],take=15)
add('ipas',4,5,'pengayaan-sains-olimpiade-ipa','07-listrik-magnet-dan-energi',take=15)
add('ipas',7,5,'pengayaan-sosial-olimpiade-ips','05-keragaman-migrasi-dan-perjumpaan-budaya')
allq=[q['existing']for vs in manifest.values()for items in vs.values()for q in items]
assert len(allq)==len({int(q['id'])for q in allq})==len({q['prompt']for q in allq}), 'Overlapping foundations: inspect'
(HERE/'FOUNDATIONS.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
for subject in['matematika','bahasa-indonesia','ipas']:
 for n in range(1,9):
  a=manifest.get(subject,{}).get(str(n),[]);print(subject,n,len(a),dict(Counter(q['difficulty']for q in a)))
print('Shared:',len(allq))

"""Structural/source checks after the explicitly recorded editorial review."""
from core import *
from collections import Counter
import re,sys

def curate(s,n):
 p=destination(s,n);assert not(p/'import-receipt.json').exists(),'Published material is frozen'
 note=json.loads((HERE/'EDITORIAL.json').read_text())[s][str(n)]
 src=draft_path(s,n);assert note['source_sha256']==digest(src)
 items=read_draft(s,n);a=json.loads((p/'AUTHORING.json').read_text());assert a==items
 rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));review=json.loads((p/'review.json').read_text())
 assert len(rows)==100 and Counter(r['kesulitan']for r in rows)=={'mudah':30,'sedang':30,'sulit':40}
 assert Counter(r['kunci']for r in rows)==dict.fromkeys('ABCD',25)
 assert digest(p/'impor.csv')==review['sha256_csv']
 for q,r in zip(items,rows):
  assert r['mapel']==('ppkn'if s=='pendidikan-pancasila'else s)and r['kelas']=='smp_9'
  assert r['soal']==q['prompt']and r['bahasan']==q['explanation']and r[r['kunci'].lower()]==q['answer']
  assert set(r[k]for k in'abcd')==set([q['answer'],*q['wrong']])
  assert len({re.sub(r'\s+',' ',r[k]).strip().casefold()for k in'abcd'})==4
  assert len(r['soal'])<5000 and len(r['bahasan'])>=25
  refs=re.findall(r'\[GAMBAR:\s*([^\]]+)\]',r['soal']+' '.join(r[k]for k in'abcd'))
  assert set(refs)==set(filter(None,r['gambar'].split('|')))
  for name in refs:assert digest(p/'gambar'/name)==review['sha256_images'][name]
 assert len({re.sub(r'\s+',' ',r['soal']).strip().casefold()for r in rows})==100
 numeric=json.loads((HERE/'NUMERIC-VERIFICATION.json').read_text());assert numeric['status']=='passed'
 extra=HERE/'ADDITIONAL-NUMERIC-VERIFICATION.json'
 if extra.exists():
  added=json.loads(extra.read_text());assert added['status']=='passed';numeric['records']+=added['records']
 record=dict(status='passed',subject=s,material=n,questions=100,source_sha256=digest(src),sha256_csv=review['sha256_csv'],editorial=note['notes'],selected_numeric_checks=sum(x['subject']==s and x['material']==n for x in numeric['records']),limits=review['limits'])
 save(p/'KURASI.json',record);review.update(status='siap_impor',semantic_review_completed=True,editorial_record='KURASI.json');save(p/'review.json',review)
 print(s,n,'curated100')
if __name__=='__main__':curate(sys.argv[1],int(sys.argv[2]))

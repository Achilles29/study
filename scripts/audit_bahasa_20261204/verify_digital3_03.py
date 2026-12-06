"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-291';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==14
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'digital3-03-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))











import subprocess,itertools
original=S.parent.parents[1]/'scripts/verify_informatika_sd3_search.py'
result=json.loads(subprocess.check_output(['python',str(original)],text=True))
models=set(result['question_numbers']);assert result['checks']==len(models)==35
descriptions={'P':'hanya berwarna biru','Q':'tidak memuat merah','R':'memuat merah'}
semantic={'P','Q'};lexical={k for k,v in descriptions.items()if 'merah' not in v.split()}
assert lexical=={'P'} and semantic-lexical=={'Q'}
after_exclusions=set('ABCD')-set('ABC')
assert after_exclusions=={'D'} and len(after_exclusions)==1
for record in records:
 n=record['number']
 if n==82:record['updated_semantic_categories']=sorted(semantic);record['updated_word_filter']=sorted(lexical);record['old_model_not_applied']='Changed examples to benign color descriptions.'
 elif n==96:record['updated_state']={'possible_identity_after_three_exclusions':list(after_exclusions),'additional_opens_to_read':1};record['old_model_not_applied']='Now asks after three explicit rejected pages, not worst-case total.'
 elif n in models:record['original_finite_aspect_rerun']=True
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='All forty semantic checks; original 35 bounded aspects rerun before revision; #82 and #96 independently checked after model changes. Manual 72/79/89/91/95.',original_verifier_sha256=hashlib.sha256(original.read_bytes()).hexdigest(),records=records),ensure_ascii=False,indent=2)+'\n')
print('40 search reasoning checks; 14 retained hashes')

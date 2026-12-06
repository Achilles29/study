"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-293';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==3
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'digital3-05-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))













import subprocess,itertools
original=S.parent.parents[1]/'docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/informatika-dan-literasi-digital/05-jaringan-dan-berbagi-secara-aman/verify_models.py'
# Exclude superseded individual reconstruction model; only rerun the other original model aspects.
src=original.read_text().splitlines()
safe_lines=[line for line in src if not line.startswith('check(96,') and not line.startswith('solutions=[(a,b,c)')]
assert len(safe_lines)==len(src)-2
result=json.loads(subprocess.check_output(['python','-c','\n'.join(safe_lines)],text=True))
models={item['question'] for item in result['bounded_model_checks']}
assert result['passed']==len(models)==34 and 96 not in models
# #61: enumerate simultaneous forward movements in the fictional classroom board.
paths=[['A','H','J','S'],['B','H','J','C']]
front={(0,0)};rounds=0
while (3,3) not in front:
 rounds+=1;nxt=set()
 for pos in front:
  for moves in itertools.product([0,1],repeat=2):
   if any(i+m>3 for i,m in zip(pos,moves)):continue
   taken=[frozenset(paths[k][pos[k]:pos[k]+2]) for k in range(2) if moves[k]]
   if len(set(taken))!=len(taken):continue
   nxt.add(tuple(i+m for i,m in zip(pos,moves)))
 front=nxt
assert rounds==4
# #96: report scopes only; no values or person-level data.
scopes={k:set(v) for k,v in [('P','ABC'),('Q','DEFG'),('R','ADE'),('S','BCFG'),('T','ABF'),('U','CDEG')]}
valid=[(x,y)for x,y in itertools.combinations(scopes,2) if len(scopes[x])>=3 and len(scopes[y])>=3 and not scopes[x]&scopes[y] and scopes[x]|scopes[y]==set('ABCDEFG')]
assert valid==[('P','Q'),('R','S'),('T','U')]
for record in records:
 n=record['number']
 if n==61:record['updated_card_schedule_minimum_rounds']=rounds;record['old_model_not_applied']='New two-message scheduling model.'
 elif n==96:record['updated_privacy_scope_pairs']=valid;record['old_model_not_applied']='Replaced old individual reconstruction with privacy-protective aggregate scope selection; superseded model not executed.'
 elif n in models:record['original_finite_aspect_rerun']=True
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='All forty semantic checks; 34 bounded original model aspects rerun excluding superseded #96. #61 and #96 independently verified for new models.',original_verifier_sha256=hashlib.sha256(original.read_bytes()).hexdigest(),records=records),ensure_ascii=False,indent=2)+'\n')
print('40 safe sharing/network model reasoning checks; 3 retained hashes')

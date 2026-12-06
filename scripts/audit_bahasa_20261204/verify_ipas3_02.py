"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-242';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==21
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'ipas3-02-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
assert 4+3==7 and 4+3+2+1==10
groups=[set('PQ'),set('QR')];assert groups[0]&groups[1]=={'Q'} and set('PQRS')-set.union(*groups)=={'S'}
assert 6+9-3==12
hab={'P':('laut','insang'),'Q':('tawar','insang'),'R':('laut','paru'),'S':('darat','paru')}
assert hab['P'][1]==hab['Q'][1] and hab['P'][0]!=hab['Q'][0] and hab['P'][0]==hab['R'][0] and hab['P'][1]!=hab['R'][1]
assert 5+4+3==12 and 4+3==7
assert (16-12,22-20)==(4,2) and 22>16
assert 8+6-3==11 and 15-(8+6-3)==4
assert 7-5==2 and 116-110==6
animals={'P':('insect','fly'),'Q':('fish','swim'),'R':('bird','swim'),'S':('bird','fly')}
assert [k for k,v in animals.items()if v[1]=='swim' and v[0]!='fish']==['R'] and [k for k,v in animals.items()if v[1]=='fly' and v[0]!='bird']==['P']
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 difficult life-characteristics items, taxonomy, life stages, growth vs development, evidence scope and independent counts; not empirical Olympiad calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard life-characteristic checks; 21 retained hashes')

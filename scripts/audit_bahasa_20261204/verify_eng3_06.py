"""Manual independent semantic key reference for difficult abstract direction language items."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-230';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==16
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'eng3-06-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 difficult items; cardinal and body-relative directions, toy-board positions, marker order, turn composition, abstract constraints, displacement, duration and exact visual labels. Manual reasoned checks, not empirical Olympiad calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard direction checks; 16 retained hashes')
# Extra finite verification on the nine letter tiles depicted; no real-world data.
from itertools import product
from collections import deque
N='ABCDEFGHI'
xy={a:(i%3,2-i//3)for i,a in enumerate(N)}
G={(a,b)for a,b in product(N,repeat=2)if sum(abs(u-v)for u,v in zip(xy[a],xy[b]))==1}
def valid(seq,edges):return all((a,b)in edges for a,b in zip(seq,seq[1:]))
def minsteps(a,b,edges):
 Q=deque([(a,0)]);seen={a}
 while Q:
  u,n=Q.popleft()
  if u==b:return n
  for v in N:
   if (u,v)in edges and v not in seen:seen.add(v);Q.append((v,n+1))
 return None
noe={(a,b)for a,b in G if 'E'not in (a,b)}
nda=G-{('A','D'),('D','A')}
oneway=G-{('H','G')}
assert valid('GDABC',noe)and 'B'in 'GDABC'
assert minsteps('G','A',nda)==4
assert valid('IHGDA',noe)and 'H'in 'IHGDA'
assert minsteps('A','I',noe)==4 and valid('ABCFI',noe)
assert minsteps('H','G',oneway)==3 and valid('HEDG',oneway)
assert valid('GDABC',noe) and minsteps('G','C',noe)==4
assert minsteps('D','F',G)==2 and minsteps('D','F',noe)==4
assert valid('HIFC',noe)
def simulate(h,cmds):
 x=y=0
 directions=[(0,1),(1,0),(0,-1),(-1,0)]
 for t,n in cmds:
  h=(h+t)%4;dx,dy=directions[h];x+=dx*n;y+=dy*n
 return (x,y,h)
assert simulate(1,[(-1,2),(1,1),(1,2)])==(1,0,2)
assert simulate(0,[(1,1),(1,2),(1,1)])==(0,-2,3)
assert simulate(0,[(0,1),(1,1),(-1,1)])==(1,2,0)
assert simulate(0,[(1,2),(2,1)])==(1,0,3)
assert simulate(3,[(-1,1),(-1,1)])==(1,-1,1)
assert simulate(0,[(-1,0),(2,0),(1,0)])==(0,0,2)
# Same checksum-bound proof, supplementary calculation assertions above.
print('Toy-board finite counts and six arrow-position calculations passed')
proof=S/'UJI-PENALARAN.json';v=json.loads(proof.read_text());v['supplemental_toy_board_assertions']=dict(status='passed',graph_checks=8,orientation_checks=6,scope='Nine letter tiles only, no map or real place.');proof.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')

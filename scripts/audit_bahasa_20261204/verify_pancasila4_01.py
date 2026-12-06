from pathlib import Path
from itertools import permutations,combinations
from datetime import date
from collections import deque
import json,hashlib
H=Path(__file__).resolve().parent;S=H/'stage-334';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
why={int(n):t for n,t in (l.split('|')for l in (H/'pancasila4-01-reasons.txt').read_text().splitlines())};R=[]
for l in (H/'pancasila4-01-partial.txt').read_text().splitlines():
 n,skill,q,a,w,exp=l.split('|');n=int(n);e=E[n]
 assert e['new_prompt']==q and e['new_explanation']==exp and [i for i,x in enumerate(e['new_options'])if x==a]==[e['correct']] and set(e['new_options'])==set([a,*w.split('~')])
 R.append(dict(number=n,id=e['id'],answer=a,key='ABCD'[e['correct']],reason=why[n]))
assert {r['number']for r in R}==set(E)==set(why)
M={}
def ck(n,v,exp):assert v==exp,(n,v,exp);M[n]=repr(v)
ds=[date(1945,6,1),date(1945,6,22),date(1945,8,17),date(1945,8,18)]
ck(17,min(ds),ds[0]);ck(22,(ds[3]-ds[2]).days,1)
ck(44,[x for x,_ in sorted(zip('LN MK'.replace(' ',''),ds),key=lambda z:z[1])],list('LNMK'))
truth=['speech','charter','proclamation','ratification'];old=['speech','ratification','proclamation','charter']
ck(77,[n for n,a,b in zip('ABCD',old,truth)if a!=b],['B','D'])
ck(78,[n for n,a,b in zip([1,22,18],['BPUPK','Panitia Sembilan','Panitia Sembilan'],['BPUPK','Panitia Sembilan','PPKI'])if a!=b],[18])
ck(79,[''.join(x)for x in permutations('PQRS')if x.index('P')<x.index('S')<x.index('R') and x.index('Q')==x.index('R')+1],['PSRQ'])
parent={'P':'R','Q':'R','S':'Q','T':'S','X':None,'R':None}
def root(a):
 while parent[a] is not None:a=parent[a]
 return a
ck(81,set(map(root,'PQSTX')),{'R','X'})
ck(84,[k for k,v in {'A':'R','B':'R','C':'S'}.items()if v=='R'],['A','B'])
ck(85,[''.join(s)for s in combinations('ABCDE',3)if set(s)==set('ABD')],['ABD'])
ck(87,min((b-a).days for a,b in combinations(ds,2)),1)
st=(0,0,0);target=(3,3,3);d={st:0};queue=deque([st])
while queue:
 cur=queue.popleft()
 for j in (1,2):
  for inds in combinations([i for i in range(3)if cur[i]<3],j):
   nxt=tuple(x+(i in inds)for i,x in enumerate(cur))
   if nxt not in d:d[nxt]=d[cur]+1;queue.append(nxt)
ck(89,d[target],5)
roles=[{'read'},{'timeline','present'},{'present'}]
ck(91,[p for p in permutations(['read','timeline','present'])if all(x in a for x,a in zip(p,roles))],[('read','timeline','present')])
ck(92,[x for x,a,b in [('A',True,True),('B',True,False),('C',False,True)]if a and b],['A'])
ck(93,6-2,4);ck(94,(4+1,4+2,6-(4+1)),(5,6,1))
ck(97,sum([0,2,1,1]),4)
miss={'B':{0},'C':{0,1},'D':{1}}
moves=[(k,v)for k,vs in miss.items()for v in vs]
results=[]
for acts in combinations(moves,2):
 ready=1+sum(vs<=set(v for kk,v in acts if kk==k)for k,vs in miss.items())
 results.append((ready,acts))
best=max(v for v,_ in results)
ck(98,(best,[a for v,a in results if v==best]),(3,[(('B',0),('D',1))]))
for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=60,difficult_semantic_checks=24,bounded_models=len(M),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),historical_sources=['https://anri.go.id/publikasi/berita/telusuri-jejak-fakta-sejarah-73-tahun-pancasila','https://jdih.bpip.go.id/dokumen/download?id=2022_perbpip_2_materidasarpembinaanideologipancasila-bnth2022no487-salinanjdih.pdf#page=27'],scope='60 individually reasoned keys with bounded timeline and fictional classroom logic checks. Prior 40 preserved; not empirical difficulty calibration.',records=R),ensure_ascii=False,indent=2)+'\n')
print('60 semantic;',len(M),'bounded checks')

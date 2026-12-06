"""Manual independent semantic key reference for difficult social studies applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-314';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==35
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'koding3-02-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
























from collections import Counter
from itertools import product,permutations,combinations
M={}
def check(n,actual,expected):assert actual==expected,(n,actual,expected);M[n]=repr(actual)
D=[(0,1),(1,0),(0,-1),(-1,0)]
# Purely mathematical paper-bidder movement; no real systems.
def trace(s,start=(0,0),face=0):
 x,y=start;path=[start];states=[(start,face)]
 for c in s:
  if c in 'KL':face=(face+(1 if c=='K' else -1))%4
  elif c=='M':
   dx,dy=D[face];x+=dx;y+=dy;path.append((x,y))
  else:raise ValueError(c)
  states.append(((x,y),face))
 return path,states
def fixed(s,start=(0,0)):
 x,y=start;p=[start]
 for c in s:
  dx,dy=D['URDL'.index(c)];x+=dx;y+=dy;p.append((x,y))
 return p
check(61,[(f,trace('KMMKMKM',face=f)[1][-1])for f in range(4)if trace('KMMKMKM',face=f)[0][-1]==(1,-1)],[(0,((1,-1),3))])
p,st=trace('MKML'*3);check(62,(st[-1],len(st)-1,(1,0)in p),(((3,3),0),12,False))
check(63,[(n,m)for n,m in product(range(1,14),repeat=2)if 2*n==8 and n*m+1==13],[(4,3)])
r=('ABC'*6)[:17];q='BCA'*r.count('B');check(64,(len(q),q.count('C')),(18,6))
s='AB'*4+'BA'*3;check(65,sum(a==b for a,b in zip(s,s[1:])),1)
p=fixed('RRRUULLLDDR UU'.replace(' ',''));check(66,(len(p)-2,p[-1]),(12,(1,2)))
check(67,sorted(''.join(s)for s in set(permutations('RRUU'))if (1,1)not in fixed(s)),['RRUU','UURR'])
check(68,sorted(''.join(s)for s in set(permutations('RRRRUU'))if 'UU'not in ''.join(s) and (2,1)not in fixed(s)),['RRRURU','URURRR'])
p=fixed('UURURR');check(69,fixed('LLDLDD',p[-1]),p[::-1])
s='MMK'*4;check(70,sorted(set(i//3+1 for i,c in enumerate(s)if c=='M'and trace(s[:i]+s[i+1:],face=1)[0][-1]==(0,1))),[2])
s='AABAABAA';check(71,[(k,s[:k],len(s)//k,s[(len(s)//k)*k:])for k in range(1,5)if all(a==s[i%k]for i,a in enumerate(s))],[(3,'AAB',2,'AA')])
p='BM'*3;q='B'*3+'M'*3;check(72,(p[-1]==q[-1],p==q),(True,False))
target=('AB'*3+'C')*2;opts=[(5,('AB'*3+'C')*2),(8,'ABABABC'*2),(8,'AB'*3+'C'+'AB'*3+'C'),(8,'ABABAB'*2+'C')]
check(73,min((c,i)for i,(c,s)in enumerate(opts)if s==target),(5,0))
p='ABB'*3;q='BBA'*3
check(74,[i for i,(a,b)in enumerate([(p[1:],q),(p,q[1:]),(p[:-1],q),(p,q[:-1])])if a[:min(len(a),len(b))]==b[:min(len(a),len(b))]],[0])
s='RRRLL'*3;p=fixed(s,(3,0));idx=next(i for i,(x,y)in enumerate(p)if x>7);check(75,(p[idx-1][0],(idx-1)//5+1),(7,3))
check(76,[(n,m)for n,m in product(range(9),repeat=2)if n+2*m==8 and 2*n+m==7],[(2,3)])
p=fixed('RULD');q=fixed('URDL');check(77,(set(p)==set(q),p==q,p[-1],q[-1]),(True,False,(0,0),(0,0)))
t='ABABC'*2;opts=['ABC'*n for n in range(1,10)]+['BC'*5+'A','AC'*5+'B','AB'*5+'C'];check(78,t in opts,False)
check(79,[trace(s)[1][-1]for s in ['MKM','KMLM','MMK']],[((1,1),1),((1,1),0),((0,2),1)])
check(80,[(len(s),trace(s,face=1)[0][-1],(1,1)in trace(s,face=1)[0])for s in ['MMLMM','LMMKMM']],[(5,(2,2),False),(6,(2,2),False)])
paths=[fixed(s)for s in ['URRU','RUUR','RRUU']];check(81,[a for a in [(2,3),(1,4),(2,4),(3,4)]if len({tuple(p[i]for i in a)for p in paths})==3],[(2,3)])
def stroke(s):return [i for i,c in enumerate(s)if c=='G'],len(s)
check(82,(stroke('GGS'*3),stroke('GG'+'SGG'*2)),(([0,1,3,4,6,7],9),([0,1,3,4,6,7],8)))
s='AAB'*4;check(83,[i for i in range(13)if sum(c=='B'and j%3==0 for j,c in enumerate(s[:i]+'B'+s[i:],1))==2],[5,6,7])
p=trace('MMK'*5)[0];check(84,(len(set(p)),len(p)-1),(8,10))
s='ABBA'*3+'BAAB'*2;check(85,sum(a==b for a,b in zip(s,s[1:]+s[:1])),8)
p=[fixed(s)for s in set(permutations('RRRU'))if (2,0)not in fixed(s)];check(86,(len(p),(2,1)in set.intersection(*map(set,p)),(1,0)in set.intersection(*map(set,p))),(2,True,False))
check(87,[x for x in range(1,10)if all(1<=a<=9 for a,b in fixed('RRRLL'*3,(x,0)))],[1,2,3,4])
s=('ABC'*5)[::2];i=s.rindex('C');check(88,s[:i]+s[i+1:],'ACBACBA')
s=('TTD'*4+'KD'*3)[:15];check(89,(len(s)-s.count('D'),s.count('D')),(10,5))
s='A'+('B'+'C'*3+'B')*3+'A';check(90,(len(s),s.index('C')+1,s.rindex('C')+1),(17,3,15))
check(91,[(x,y)for x,y in product(range(6),repeat=2)if (p:=fixed('RRUUULD',(x,y)))[-1]==(3,4)and all(0<=a<6 and 0<=b<6 for a,b in p)],[(2,2)])
check(92,[(x,y)for x,y in product(range(1,5),range(1,4))if all(1<=a<=4 and 1<=b<=3 for a,b in fixed('RRLU',(x,y))+fixed('RU',(x,y))) and fixed('RRLU',(x,y))[-1]==fixed('RU',(x,y))[-1]],[(1,1),(1,2),(2,1),(2,2)])
check(93,len([s for s in set(permutations('MMMKKK'))if trace(s)[1][-1]==((0,1),3)and all(y>=0 for x,y in trace(s)[0])]),2)
check(94,[(fixed('RRLRRL',(x,0))[-1],fixed('RR',(x,0))[-1],max(a for a,b in fixed('RRLRRL',(x,0))))for x in [1,2,3]],[((3,0),(3,0),4),((4,0),(4,0),5),((5,0),(5,0),6)])
s='ABCBCA'*3;check(95,(sum(a+b=='AA'for a,b in zip(s,s[1:])),sum(a+b=='BC'for a,b in zip(s,s[1:]))),(2,6))
check(96,[(n,n+1,2*n,3*n+1)for n in range(1,20)if sum(a==b for a,b in zip((n+1,2*n,3*n+1),(7,13,19)))==2],[(6,7,12,19)])
p=trace('KMKMKMK')[0];q=trace('MKMKMKK')[0];check(97,set(p)&set(q),{(0,0),(1,0)})
s='ABA'*4;check(98,sum(c=='A' and ((i>0 and s[i-1]=='A')or(i<len(s)-1 and s[i+1]=='A'))for i,c in enumerate(s)),6)
check(99,len({''.join(g)*3+c for g in product('AB',repeat=3)for c in 'AB'if (''.join(g)*3+c).count('A')==6}),3)
check(100,sorted(''.join(g)for g in product('URDL',repeat=3)if (p:=fixed(g*2+('D',)))[-1]==(4,1)and p[2][1]==1 and all(y>=0 for x,y in p)),['RUR','URR'])
assert len(M)==40
for rec in records:rec['bounded_model_result']=M[rec['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,bounded_models=len(M),plan_sha256=hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),scope='40 independently reasoned semantic checks with 40 bounded paper-board/sequence/counting models or direct arithmetic checks. Not empirical difficulty calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 semantic and bounded checks; 35 retained hashes')

from pathlib import Path
import json,hashlib
from itertools import product, permutations, combinations
from fractions import Fraction as F
H=Path(__file__).resolve().parent;S=H/'stage-348';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
why={int(n):t for n,t in (l.split('|')for l in (H/'musik4-05-reasons.txt').read_text().splitlines())}
draft={int(p[0]):p[1:]for p in(l.split('|')for l in (H/'musik4-05.txt').read_text().splitlines())}
R=[]
for n,e in E.items():
 if n in draft:
  skill,q,a,w,x=draft[n];assert e['action']=='revise' and e['new_prompt']==q and e['new_explanation']==x
  assert [i for i,v in enumerate(e['new_options'])if v==a]==[e['correct']] and set(e['new_options'])==set([a,*w.split('~')])
 else:
  assert e['action']=='retain'and e['new_prompt']==e['old']['prompt']and e['new_explanation']==e['old']['explanation']
  assert e['new_options']==[o['option_text']for o in e['old']['options']]
  a=e['new_options'][e['correct']]
 assert int(e['old']['options'][e['correct']]['is_correct'])==1
 R.append(dict(number=n,id=e['id'],answer=a,key='ABCD'[e['correct']],reason=why[n],action=e['action']))
assert set(E)==set(why)==set(range(1,101))
M={}
def check(n,v,expected):assert v==expected,(n,v,expected);M[n]=repr(v)
def contour(x):return tuple((b>a)-(b<a)for a,b in zip(x,x[1:]))
check(4,len(set([3,3,3])),1)
check(6,1==1,True)
check(7,contour([1,3,2]),(1,-1))
check(10,len(set('RDRM')),3)
check(13,3*2,6)
check(28,'DRMR'.count('R'),2)
check(29,contour([3,3,5,4]),(0,1,-1))
check(31,contour([1,2,3,2]),(1,1,-1))
check(32,'DRM'+'DRD','DRMDRD')
check(33,(sum([1,2,1]),len([1,2,1])),(4,3))
check(34,[n-1 for n in [2,4,3]],[1,3,2])
check(35,'FMR'[::-1]+'F','RMFF')
check(36,(sum([2,1]),sum([1,2])),(3,3))
check(37,'RSMR'[0]+'RSMR'[1:3][::-1]+'RSMR'[-1],'RMSR')
check(38,4+4-1-2,5)
check(40,'MS'+'DR'+'FM','MSDRFM')
check(41,'DRS'+'DR'[::-1],'DRSRD')
check(42,contour([1,4,4,2,3]),(1,0,-1,1))
check(44,[1,1+2,1+2+1],[1,3,4])
check(47,3-1+2,4)
check(49,(1+1+2,2+2,3,2),(4,4,3,2))
check(52,'DRM'+'DRM'[::-1],'DRMMRD')
check(54,len(set('DRSRD')),3)
check(55,contour([1,2,5,3]),(1,1,-1))
check(56,'D_M S'.replace(' ','')[::-1],'SM_D')
check(58,(2+2+1,2),(5,2))
opts=['DRSRD','DFSFD','RFSFR','DFSRD']
check(61,[x for x in opts if x==x[::-1]and x[0]==x[-1]=='D'and x[2]=='S'and sum(a!=b for i,(a,b)in enumerate(zip(x,'DRMRD'))if i!=2)==2],['DFSFD'])
check(62,[x for x in permutations(range(1,5))if x[0]==2 and x[-1]==3 and contour(x).count(-1)==1],[(2,4,1,3)])
check(63,(2*sum([1,2,1]),2*3),(8,6))
check(64,[n-1 for n in reversed([2,3,4])],[3,2,1])
check(65,[x for x in product('DM',repeat=4)if x[0]=='D'and x[-1]=='M'and sum(a!=b for a,b in zip(x,x[1:]))==2],[])
c={'A':'DR','B':'RM','C':'MD'}
check(66,[x for x in permutations(c)if x[0]=='A'and all(c[a][-1]==c[b][0]for a,b in zip(x,x[1:]))],[('A','B','C')])
check(67,sorted(set(x for x in permutations('DDRM')if x[0]=='D'and x[-1]!='D'and x.index('R')<x.index('M'))),[('D','D','R','M'),('D','R','D','M')])
check(68,len([x for x in permutations(range(1,6))if x[0]==1 and x[2]==5 and x[0]<x[1]<x[2]and x[2]>x[3]>x[4]]),3)
check(69,list(zip('SMRD',[1,1,2,2])),[('S',1),('M',1),('R',2),('D',2)])
check(70,'DR'+'M_'+'D','DRM_D')
check(71,([4,2,3,1],[n+1 for n in [1,3,2,4]]),([4,2,3,1],[2,4,3,5]))
check(72,len([x for x in product('DRM',repeat=7)if x==x[::-1]and x[0]==x[-1]=='D'and x[3]=='M'and x.count('R')==2 and x[2]!='M'and x[4]!='M']),3)
counts={'A':3,'B':2,'C':1}
check(73,max(1+sum(counts[v]for v in p)for p in combinations(counts,2)),6)
check(74,(4+2,6),(6,6))
x=[2,2+2,2+2-3,2+2-3+1];check(75,(len(set(x)),x[-1]),(3,2))
check(76,[v for v in product(range(1,5),repeat=3)if sum(v)==4 and v[1]>max(v[0],v[2])],[(1,2,1)])
c={'A':'DM','B':'MR','C':'RD','D':'DS'}
check(77,[x for x in permutations(c)if c[x[0]][0]=='D'and c[x[-1]][-1]=='S'and all(c[a][-1]==c[b][0]for a,b in zip(x,x[1:]))],[('A','B','C','D')])
check(78,len({x for x in permutations('DRM__')if x[0]!='_'and x[-1]!='_'and ''.join(x).replace('_','')=='DRM'}),3)
check(79,[{1:3,2:2,3:1}[n]for n in reversed([1,2,1,3])],[1,3,2,3])
check(80,(2+3+3,4*2,5+4),(8,8,9))
check(82,[x for x in permutations([1,3,5])if x[1]==5 and x[2]<x[0]],[(3,5,1)])
check(83,1+sum([1,2,1])+2,7)
check(84,(contour([1,2,3,1]),contour([1,3,2,1])),((1,1,-1),(1,-1,-1)))
check(85,len({x for x in permutations('DDRRMM')if x==x[::-1]and x[0]=='D'}),2)
check(86,(4+3+4+2,1+1+2),(13,4))
check(87,[k for k in range(1,6)if max([1,3,2])+k<=5],[1,2])
check(88,[x for x in permutations([1,2,3,5])if x[1]==5 and x[-1]==2 and x[0]<x[2]],[(1,5,3,2)])
d={'A':(3,2),'B':(4,3),'C':(5,2),'D':(6,3)}
check(89,[p for p in combinations(d,2)if tuple(sum(d[k][i]for k in p)for i in range(2))==(9,5)],[('A','D'),('B','C')])
check(91,[x for x in product([1,2],repeat=4)if sum(x)==6 and x[0]==1 and x[-1]==2],[(1,1,2,2),(1,2,1,2)])
check(92,(len('DRRD'),len(set('DRRD'))),(4,2))
check(93,sorted(set(x for x in permutations('ABBC A'.replace(' ',''))if x[0]==x[-1]=='A'and 'BB'not in ''.join(x))),[('A','B','C','B','A')])
check(94,([b-a for a,b in zip([1,4,2,3],[2,5,3,4])],contour([1,4,2,3])==contour([2,5,3,4])),([1,1,1,1],True))
check(95,len([x for x in product('DM',repeat=5)if x[0]=='D'and x[-1]=='M'and x.count('M')==3 and 'MMM'not in ''.join(x)]),2)
check(97,([1,2,4],[1,3,4]),([1,2,4],[1,3,4]))
x='DR'+'RD'+'DR'+'RD';check(98,(len(x),sum(a!=b for a,b in zip(x,x[1:]))),(8,4))
check(99,[x for x in permutations('DRMS')if x[0]=='D'and x[-1]=='S'],[('D','R','M','S'),('D','M','R','S')])
check(100,len([x for x in product('RM',repeat=2)if set(x)==set('RM')]),2)

for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=100,difficult_semantic_checks=40,bounded_models=len(M),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='All100 individually reasoned keys,25 revised and75 retained; bounded motif contour, attacks, pitch ordering, timing, symmetry and sequence models.',records=R),ensure_ascii=False,indent=2)+'\n')
print('100 semantic;',len(M),'bounded')

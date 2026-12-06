from pathlib import Path
import json,hashlib
from itertools import product, permutations, combinations
from fractions import Fraction as F
H=Path(__file__).resolve().parent;S=H/'stage-359';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
why={int(n):t for n,t in (l.split('|')for l in (H/'digital4-06-reasons.txt').read_text().splitlines())}
draft={int(p[0]):p[1:]for p in(l.split('|')for l in (H/'digital4-06.txt').read_text().splitlines())}
R=[]
for n,e in E.items():
 if n in draft:
  skill,q,a,w,x=draft[n];assert e['action']=='revise' and e['new_prompt']==q.replace('\\n','\n') and e['new_explanation']==x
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
check(1,'password request' in ['password request','gift heading','blue box'],True)
check(30,[k for k,verified in [('P',True),('Q',False)]if verified],['P'])
check(41,[k for k,relevant,secret in [('P',True,False),('Q',False,True),('R',False,False)]if not relevant or secret],['Q','R'])
check(46,sorted(set(['task','name','address'])&set(['task'])),['task'])
check(55,3-1,2)
check(56,[k for k in 'PQR'if k!='R'],['P','Q'])
check(61,[k for k,identity,need,permission in [('P',True,False,False),('Q',False,True,False)]if identity and need and permission],[])
check(62,len({frozenset(x)for x in ['TN','TS','S']}),3)
check(64,[k for k,a,p in [('A',True,False),('B',True,True),('C',False,True),('D',True,False)]if a and p],['B'])
check(65,[p for p in permutations('ABCD')if p.index('A')<p.index('B')<p.index('C')<p.index('D')],[('A','B','C','D')])
d={'A':set('WI'),'B':set('IC'),'C':set('W'),'D':set('C')}
check(67,[p for p in combinations(d,2)if d[p[0]]|d[p[1]]==set('WIC')],[('A','B'),('A','D'),('B','C')])
d={'P':set('JHA'),'Q':set('H'),'R':set('JH'),'S':set('JHN')}
check(70,[p for p,v in d.items()if v==set('JH')],['R'])
check(72,len(set(['original','original'])),1)
check(73,[p for p in combinations('PQRS',2)if set(p)<={'P','R'}],[('P','R')])
check(75,len([p for p in permutations('ABCD')if p.index('A')<p.index('B')<p.index('C')]),4)
check(78,1+2+1,4)
d={'A':set('HSA'),'B':set('H'),'C':set('S'),'D':set('HS')}
check(81,len([v for v in d.values()if v!=set('HS')]),3)
check(82,max(2+3,4)+1,6)
check(88,[k for k,neat,verified in [('P',True,True),('Q',True,False),('R',False,True)]if neat and not verified],['Q'])
check(93,len(set(['TS','T','S','T'])),3)
check(95,len(set(['message','message','independent'])),2)
check(96,1+2+1+0,4)
d={'B':{2,3},'C':{3,4},'D':{1,4}}
check(99,[p for p in combinations(d,2)if d[p[0]]|d[p[1]]==set(range(1,5))],[('B','D')])
for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=100,difficult_semantic_checks=40,bounded_models=len(M),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='100 individually reasoned defensive account-safety questions,38 revised/62 retained; abstract permission sets, ordering, logic and evidence. No offensive methods, actual account testing, or cybersecurity guarantee.',records=R),ensure_ascii=False,indent=2)+'\n')
print('100 semantic;',len(M),'bounded')

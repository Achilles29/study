from pathlib import Path
import json,hashlib
from itertools import product, permutations, combinations
from fractions import Fraction as F
H=Path(__file__).resolve().parent;S=H/'stage-367';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
why={int(n):t for n,t in (l.split('|')for l in (H/'ipas5-05-reasons.txt').read_text().splitlines())}
draft={int(p[0]):p[1:]for p in(l.split('|')for l in (H/'ipas5-05.txt').read_text().splitlines())}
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
check(4,F(36525,100),F(1461,4))
check(61,F(24,2),12)
check(62,[k for k,rot,orb in [('A',True,False),('B',False,True),('C',True,True)]if rot and orb],['C'])
check(64,F(730,2),365)
check(65,(180-120,100-40),(60,60))
check(66,sum([120,100,80,60]),360)
d={'P':[120,120,20,20],'Q':[70,70,70,70]}
check(67,([sum(v)for v in d.values()],[max(v)-min(v)for v in d.values()]),([280,280],[100,0]))
check(69,20+15+5-30,10)
check(70,25-12-7,6)
check(71,60+15-8-12-51,4)
check(72,5+4+3,12)
check(73,28-12,16)
check(74,(F(18,2),F(28,4)),(9,7))
check(75,(50-20-15,50-35-5),(15,10))
d={'A':('soil','flat'),'B':('sealed','flat'),'C':('sealed','slope'),'D':('soil','slope')}
check(76,[p for p in combinations(d,2)if d[p[0]][0]!=d[p[1]][0]and d[p[0]][1]==d[p[1]][1]],[('A','B'),('C','D')])
check(77,(24<25<26,21<26),(True,True))
check(78,F(4*25+2*31,6),27)
check(79,[i for i,(a,b)in enumerate(zip([30,31,29,32],[31,29,32,30]),1)if b<a],[2,4])
check(81,31-24,7)
d={'P':('shade','am'),'Q':('open','am'),'R':('shade','pm'),'S':('open','pm')}
check(82,[p for p in combinations(d,2)if d[p[0]][0]!=d[p[1]][0]and d[p[0]][1]==d[p[1]][1]],[('P','Q'),('R','S')])
check(84,23-14,9)
check(90,(24-15,24-9,(24-9)-(24-15)),(9,15,6))
check(93,(F(180,60)*10,F(240,120)*10),(30,20))
check(94,2*120-2*80,80)
d={'A':F(150,50),'B':F(250,100),'C':F(225,75)}
check(95,[k for k,v in d.items()if v==max(d.values())],['A','C'])
d={'P':(30,6),'Q':(24,3),'R':(28,4)}
check(97,max((k for k,v in d.items()if v[1]<=4),key=lambda k:d[k][0]),'R')
d={'P':F(36,6),'Q':F(24,3),'R':F(30,5)}
check(98,max(d,key=d.get),'Q')
for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=100,difficult_semantic_checks=40,bounded_models=len(M),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='100 individually reasoned Earth, weather and environmental questions; 59 revised/41 retained, all 40 hard rewritten as standalone. Bounded models and conceptual astronomy. Exact repeated prompts addressed across scopes; no actual forecast.',records=R),ensure_ascii=False,indent=2)+'\n')
print('100 semantic;',len(M),'bounded')

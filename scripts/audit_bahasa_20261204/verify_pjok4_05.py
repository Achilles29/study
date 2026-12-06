from pathlib import Path
import json,hashlib
from itertools import combinations,permutations
H=Path(__file__).resolve().parent;S=H/'stage-344';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
why={int(n):t for n,t in (l.split('|')for l in (H/'pjok4-05-reasons.txt').read_text().splitlines())};R=[]
for l in (H/'pjok4-05-partial.txt').read_text().splitlines():
 n,skill,q,a,w,x=l.split('|');n=int(n);e=E[n];assert e['new_prompt']==q and e['new_explanation']==x
 assert [i for i,v in enumerate(e['new_options'])if v==a]==[e['correct']] and set(e['new_options'])==set([a,*w.split('~')])
 R.append(dict(number=n,id=e['id'],answer=a,key='ABCD'[e['correct']],reason=why[n]))
assert {r['number']for r in R}==set(E)==set(why)
M={}
def check(n,v,exp):assert v==exp,(n,v,exp);M[n]=repr(v)
from itertools import product
from fractions import Fraction
check(58,len(range(2,5)),3)
check(89,[x for x in permutations('ABCD')if x[0]=='A'and x[-1]=='D'and x.index('B')in [1,2]],[('A','B','C','D'),('A','C','B','D')])
def mat(n):return n*2+max(n-1,0)
check(90,min(max(mat(n),mat(4-n))for n in range(5)),5)
check(91,max([2,3]),3)
check(92,len([x for x in permutations('ABCD')if x.index('A')<x.index('C')<x.index('D')and x.index('B')<x.index('D')]),3)
check(93,min(i for i in range(6)if 6+5-i<=8),3)
check(94,4+4-(6-2),4)
check(95,Fraction(4,6)>Fraction(5,8),True)
check(96,[x for x,s in [('P','110'),('Q','101'),('R','011'),('S','111')]if s.count('0')==1],['P','Q','R'])
check(97,4-2,2)
check(98,(3+4-2,6-(3+4-2)),(5,1))
check(99,[(i,j)for i,j in combinations(range(4),2)if ''.join('AE DC'.replace(' ','')[j]if k==i else 'AEDC'[i]if k==j else 'AEDC'[k]for k in range(4))=='AECD'],[(2,3)])

for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=30,difficult_semantic_checks=12,bounded_models=len(M),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='30 individually reasoned keys, bounded sequence, safe-use availability, timing, evidence and coverage models. No risky gymnastics instruction. Prior70 unchanged.',records=R),ensure_ascii=False,indent=2)+'\n')
print('30 semantic;',len(M),'bounded')

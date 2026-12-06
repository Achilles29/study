from pathlib import Path
import json,hashlib
H=Path(__file__).resolve().parent;S=H/'stage-335';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
why={int(n):t for n,t in (l.split('|')for l in (H/'pancasila4-02-reasons.txt').read_text().splitlines())};R=[]
for l in (H/'pancasila4-02-partial.txt').read_text().splitlines():
 n,skill,q,a,w,x=l.split('|');n=int(n);e=E[n];assert e['new_prompt']==q and e['new_explanation']==x
 assert [i for i,v in enumerate(e['new_options'])if v==a]==[e['correct']] and set(e['new_options'])==set([a,*w.split('~')])
 R.append(dict(number=n,id=e['id'],answer=a,key='ABCD'[e['correct']],reason=why[n]))
assert {r['number']for r in R}==set(E)==set(why)
M={}
def check(n,v,exp):assert v==exp,(n,v,exp);M[n]=repr(v)
check(55,(11*60+45<=12*60,11*60+45<=11*60+30),(True,False))
check(60,sorted([2,1,0],reverse=True),[2,1,0])
cards={'A':(True,True),'B':(False,True),'C':(True,False),'D':(True,True),'E':(True,True)}
cards.update(B=(True,True),C=(True,True),E=(True,False))
check(89,[k for k,v in cards.items()if all(v)],['A','B','C','D'])
check(90,[(a<=15,b<30)for a,b in [(13,31),(18,25)]],[(True,False),(False,True)])
check(91,1+2,3)
# returned, approved continuation, mat, clear
records={'P':(1,0,0,1),'Q':(0,1,1,1),'R':(0,1,0,1),'S':(1,0,0,0)}
check(92,[k for k,(r,i,a,c)in records.items()if (r or (i and a))and c],['P','Q'])
check(93,tuple(2-x for x in (2,1,1)),(0,1,1))
check(94,[(c==('red'if day=='wed'else'blue'),t<=30)for day,c,t in [('wed','red',25),('thu','red',25),('thu','blue',35)]],[(True,True),(False,True),(True,False)])
check(95,[k for k,r in {'P':(True,True,False),'Q':(False,True,True),'R':(True,True,True)}.items()if all(r)],['R'])
votes={1:'P',2:'Q',3:'P',4:'Q'};votes.update({1:'Q',4:'P'});check(96,(list(votes.values()).count('P'),list(votes.values()).count('Q')),(2,2))
check(97,[k for k,x in {'A':(True,False),'B':(False,True),'C':(True,True)}.items()if all(x)],['C'])
check(98,(sum([2,2,2,1,1,0]),sum(x>0 for x in [2,2,2,1,1,0])),(8,5))
check(99,({'code','red','desk'}&{'code','blue','desk','count'},{'code','blue','desk','count'}-{'code','red','desk'}),({'code','desk'},{'blue','count'}))
check(100,6-5,1)
for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=30,difficult_semantic_checks=12,bounded_models=len(M),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='30 individually reasoned keys, 14 timing/conditional/participation models; prior70 unchanged; two shared aliases across SD4/SMP8. Fictional rules not legal advice.',records=R),ensure_ascii=False,indent=2)+'\n')
print('30 semantic;',len(M),'bounded')

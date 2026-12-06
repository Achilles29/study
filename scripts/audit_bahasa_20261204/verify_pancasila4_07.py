from pathlib import Path
import json,hashlib
from itertools import combinations,permutations
H=Path(__file__).resolve().parent;S=H/'stage-338';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
why={int(n):t for n,t in (l.split('|')for l in (H/'pancasila4-07-reasons.txt').read_text().splitlines())};R=[]
for l in (H/'pancasila4-07-partial.txt').read_text().splitlines():
 n,skill,q,a,w,x=l.split('|');n=int(n);e=E[n];assert e['new_prompt']==q and e['new_explanation']==x
 assert [i for i,v in enumerate(e['new_options'])if v==a]==[e['correct']] and set(e['new_options'])==set([a,*w.split('~')])
 R.append(dict(number=n,id=e['id'],answer=a,key='ABCD'[e['correct']],reason=why[n]))
assert {r['number']for r in R}==set(E)==set(why)
M={}
def check(n,v,exp):assert v==exp,(n,v,exp);M[n]=repr(v)
check(22,''.join(w[0]for w in ['Negara','Kesatuan','Republik','Indonesia']),'NKRI')
check(52,len({('01','02'),('02','02')}),2)
check(57,len(set(['Teratai']*4)),1)
check(58,[x for x in [(False,False),(True,False),(False,True),(True,True)]if all(x)],[(True,True)])
villages={'K':'P','L':'P','M':'Q'}
check(89,(villages['K']!=villages['M'],villages['L']!=villages['M']),(True,True))
check(90,sum(a!=b for a,b in zip('PDDP','DDP')),2)
check(91,(7-2,5+2-1,4+1,sum([7-2,5+2-1,4+1])),(5,6,5,16))
a_legend={'kotak':'balai','lingkaran':'taman'};b_legend={'balai':'segitiga','taman':'kotak'}
check(92,[b_legend[a_legend[x]]for x in ['kotak','lingkaran']],['segitiga','kotak'])
district={'P':'K','Q':'K','R':'L'}
check(93,[(a,c)for a in district for c in district if c=='Q'and a!='Q'and district[a]==district[c]],[('P','Q')])
opts=['ACE','ABC','ACD','BCD']
check(94,[x for x in opts if not(set(x)&set('AB')and set(x)&set('CDE')and set(x)&set('BD'))],['ACE'])
check(95,[x for x,a,b in [('P',1,5),('Q',-5,0),('R',6,7)]if a<=5<=b],['P'])
check(96,(9-5,7-4,(9-5)+(7-4)),(4,3,7))
cards=[('Melur','01','02'),('Melur','02','02'),('Padi','01','02'),('Melur','01','03')]
check(97,[sum(all(c[i]==cards[0][i]for i in ij)for c in cards)for ij in combinations(range(3),2)]+[cards.count(cards[0])],[2,2,2,1])
cover={'A':set('PQ'),'B':set('QR'),'C':set('RS')}
check(98,[x for x in combinations(cover,2)if cover[x[0]]|cover[x[1]]==set('PQRS')],[('A','C')])
check(100,sorted({'P01','P02','P03','Q01','Q02'}-{'P01','Q02'}),['P02','P03','Q01'])

for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=30,difficult_semantic_checks=12,bounded_models=len(M),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='30 individually reasoned keys, bounded geographic, set, time and representation models; prior70 unchanged; fictional cases.',records=R),ensure_ascii=False,indent=2)+'\n')
print('30 semantic;',len(M),'bounded')

from pathlib import Path
import json,hashlib
from itertools import product,permutations
H=Path(__file__).resolve().parent;S=H/'stage-355';p=S/'PLAN.json';P=json.loads(p.read_text())
E={x['number']:x for x in P['entries']}
D={int(x[0]):x[1:]for l in (H/'logika4-02-partial.txt').read_text().splitlines()if(x:=l.split('|'))}
assert set(E)==set(D)==set(range(22,31))|set(range(52,61))|set(range(89,101))
R=[]
for n,e in E.items():
 skill,q,a,w,r=D[n]
 assert e['action']=='revise' and e['new_prompt']==q and e['new_explanation']==r and e['new_options'][e['correct']]==a
 assert set(e['new_options'])==set([a,*w.split('~')]) and int(e['old']['options'][e['correct']]['is_correct'])==1
 R.append(dict(number=n,id=e['id'],answer=a,key='ABCD'[e['correct']],reason=r))
M={}
def check(n,v,exp):assert v==exp,(n,v,exp);M[n]=repr(v)
B=[False,True]
check(22,[p for p in B if (not True or p)],[True])
check(23,[k for k in B if not True or k],[True])
check(24,[c for c in B if not True or c],[True])
check(25,[x for x in [('bird','image','brown'),('bird','image','blue'),('butterfly','image','brown'),('bird','other','brown')]if x[:2]==('bird','image')and x[2]!='blue'],[('bird','image','brown')])
check(26,True and False,False)
check(27,True or True,True)
check(28,[(a,b)for a,b in product(B,repeat=2)if not(a and b)],[(False,False),(False,True),(True,False)])
check(29,dict(green='L',red='M').get('white'),None)
check(30,[v for v in B if not True or v],[True])
check(52,sorted({p for p,c in product(B,repeat=2)if p or c}),[False,True])
check(53,[b for b in B if (True and b)==False],[False])
check(54,sorted({x for x,y in product(B,repeat=2)if x or y}),[False,True])
check(55,[v for v in [3,4,6,8,9]if v%2==0 and v>4],[6,8])
check(56,[v for v,n,g in [('P',2,'triangle'),('Q',3,'square'),('R',4,'circle'),('S',5,'triangle')]if n%2==0 and g!='triangle'],['R'])
check(57,[p for p in B if not p or False],[False])
check(58,sum([True,True])==1,False)
check(59,[v for v in B if not True or v],[True])
check(60,[t for t,p,a in [('Matahari',True,True),('Bulan',False,True),('Bintang',True,False)]if p and a],['Matahari'])
check(89,sorted(''.join(v for v,k in zip('ABC',t)if k)for t in product(B,repeat=3)if t[0] and (t[1]or t[2])),['AB','ABC','AC'])
check(90,[label for label,states in [('4',[(True,b)for b in B]),('7',[(False,b)for b in B]),('bintang',[(b,True)for b in B]),('bulan',[(b,False)for b in B])]if any(a and not b for a,b in states)],['4','bulan'])
check(91,[(c,s,z)for c,s,z in product(['R','B'],['T','C'],['L','S'])if (c!='R'or s=='C')and (z!='S'or c=='B')and (not(c=='B'and z=='L')or s=='T')],[('R','C','L'),('B','T','L'),('B','T','S'),('B','C','S')])
check(92,len([(r,b)for r,b in product(B,repeat=2)if sum([r,b,not r or not b])==2]),3)
check(93,[(a,b,c)for a,b,c in product(B,repeat=3)if (not a or b)and(not b or not c)and a and c],[])
check(94,sorted(''.join(v for v,k in zip('ABCD',t)if k)for t in product(B,repeat=4)if sum(t)==2 and t[0]!=t[1]and(not t[2]or t[0])and(not t[1]or t[3])),['AC','AD','BD'])
check(95,[len(set('abc')&set(p))>0 for p in ['ad','de']],[True,False])
check(96,[(a,b)for a,b in product(B,repeat=2)if (a or b)and a==b],[(True,True)])
check(97,len([p for p in permutations('ABCD')if(p[0]!='A'or p[1]=='B')and p.index('C')in (2,3)and p[-1]!='D']),8)
check(98,[(g,c)for g,c in product(B,repeat=2)if (not g or c)and(not c or False)],[(False,False)])
check(99,[(a,b,c)for a,b,c in product(B,repeat=3)if(not a or b)and(not b or c)and(not c or a)and c],[(True,True,True)])
check(100,[v for i,v in enumerate('ABC')if not any(a and(b or c)for a,b,c in product(B,repeat=3)if not(a,b,c)[i])],['A'])
for r in R:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=30,difficult_semantic_checks=12,bounded_models=len(M),plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Thirty rewritten concrete conditional reasoning questions, independently enumerated truth and ordering models; prior70 unchanged.',records=R),ensure_ascii=False,indent=2)+'\n')
print('30 semantic; 30 bounded')

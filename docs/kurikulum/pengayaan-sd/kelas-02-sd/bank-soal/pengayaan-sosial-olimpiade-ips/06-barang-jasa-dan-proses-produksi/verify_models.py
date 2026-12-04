"""Aspek terbatas produksi rekaan. Tidak menggantikan pembacaan semantik."""
from pathlib import Path
from itertools import product,combinations,permutations
from collections import deque
import hashlib,json
P=Path(__file__).parent
assert hashlib.sha256((P/'impor.csv').read_bytes()).hexdigest()=='f214a13e00d2d3a7d8bfbb088ce095acbf3bcd37d64ab99f64529af5e1f8eb7d'
results=[]
def ck(n,value,expected):
 assert value==expected,(n,value,expected)
 results.append({'number':n,'actual':value,'expected':expected,'passed':True})
ck(61,1+min(4,3,2),3)
ck(62,{'ready':3,'short':4-3},{'ready':3,'short':1})
ck(63,[old>=3 and new>=2 and good for old,new,good in [(3,2,True),(3,1,True),(2,3,True),(2,3,False)]],[True,False,False,False])
ck(65,2+max(3,1)+2+1,8)
ck(66,[(done,8-done)for done in range(9)if done==3*(8-done) and ((done!=6)+(8-done!=3)==1)],[(6,2)])
ck(68,[(k,l)for k,l in product(range(4),repeat=2)if k+l==3 and 2*k+l==5 and k+2*l==4],[(2,1)])
ck(69,min(4//2,2),2)
# Only equality of controlled test attributes is checked; causal interpretation manual.
pairs=[(('A',1,5),('A',1,5)),(('A',1,5),('B',1,5)),(('A',1,5),('A',2,5)),(('A',0,5),('A',1,5))]
ck(70,[a==b for a,b in pairs],[True,False,False,False])
ck(71,[(cloth,rope)for cloth,rope in product(range(5),repeat=2)if 3+cloth>=4 and 2+rope>=4 and cloth+rope==3],[(1,2)])
ck(72,[10-7,7-5,5-3,3],[3,2,2,3])
stock=2;daily=[]
for day in range(1,4):
 stock+=2
 if stock<3:daily.append((day,stock,False));break
 stock-=3;daily.append((day,stock,True))
ck(73,daily,[(1,1,True),(2,0,True),(3,2,False)])
ck(74,[2-1,4+1-3],[1,2])
ck(75,5-(9-4-2+1),1)
ck(76,max(p+4*q for p,q in product(range(6),repeat=2)if p+3*q<=5),6)
# Two K, each chooses rope or clip; L must use rope.
ck(77,[list(k)for k in product(['rope','clip'],repeat=2)if k.count('rope')+1<=2 and k.count('clip')<=1],[['rope','clip'],['clip','rope']])
records=[('April','M',4),('April','N',5),('Mei','M',5),('Mei','N',4)]
ck(78,sorted({(month,maker)for month,maker,code in records if code==4}),[('April','M'),('Mei','N')])
ck(79,min(c for c in range(7)if all(remaining+c>=6 for remaining in [3,4])),3)
items=[('old',i)for i in range(4)]+[('new',i)for i in range(3)]
ck(80,sorted({sum(t=='new'for t,i in bunch)for bunch in combinations(items,5)}),[1,2,3])
ck(81,8-3+2-1,6)
bags=[('L','red',i)for i in range(3)]+[('M','red',3),('M','blue',4),('M','blue',5)]
ck(83,sorted({sum(src=='M'for src,color,i in bunch)for bunch in combinations(bags,3)if sum(color=='blue'for src,color,i in bunch)==2}),[2,3])
# BFS over whole sheets / scraps / output, including every possible recycling order.
q=deque([(4,0,0)]);seen=set(q)
while q:
 sheets,scraps,out=q.popleft();nxt=[]
 if sheets:nxt.append((sheets-1,scraps+1,out+2))
 if scraps>=4:nxt.append((sheets+1,scraps-4,out))
 for state in nxt:
  if state not in seen:seen.add(state);q.append(state)
ck(85,max(s[2]for s in seen),10)
ck(87,max(h+j for h,j in product(range(1,8),repeat=2)if 2*h+j<=7 and h+2*j<=5),4)
ck(88,sorted({1+sum(extra)for extra in product([0,1],repeat=3)}),[1,2,3,4])
ck(89,[(arrival,max(2,arrival)+2+1)for arrival in [2,3]],[(2,5),(3,6)])
# Red/blue distribution between two boxes of three; combined output constant,
# separate output can differ. Four red/two blue are conserved.
worlds=[]
for red_first in range(4):
 red_second=4-red_first
 if 0<=red_second<=3:
  worlds.append([red_first,red_second,min(4,2),min(red_first,3-red_first)+min(red_second,3-red_second)])
ck(91,worlds,[[1,3,2,1],[2,2,2,2],[3,1,2,1]])
ck(92,min(4,1+2)+min(1,4-2),4)
# Assignment possibilities: only R meets length/load/tool and exactly one exists.
ck(93,sum(count for length,load,tool,count in [(True,True,False,5),(True,False,True,5),(True,True,True,1)]if length and load and tool),1)
# 94 tracks whether changes invalidate inspection; no calendar inference is modeled.
def can_ship(actions):
 joined=False;passed=False
 for action in actions:
  if action=='join':joined=True;passed=False
  elif action=='inspect':
   if not joined:return False
   passed=True
  elif action=='decorate':passed=False
  elif action=='ship':return passed
 return False
ck(94,[can_ship(p)for p in [('join','inspect','ship'),('join','inspect','decorate','ship'),('join','ship')]],[True,False,False])
skills={'N':{'cut','assemble'},'R':{'assemble','inspect'}}
ck(95,[list(assignment)for assignment in product(['N','R'],repeat=3)if all(job in skills[person]for job,person in zip(['cut','assemble','inspect'],assignment)) and assignment[1]!=assignment[2]],[['N','N','R']])
ck(96,[6-2-1,2+1+3],[3,6])
def can_assign(extra):
 skills=[{'stamp'},{'wrap'},{'stamp','wrap'},extra]
 jobs=['stamp','stamp','wrap','wrap']
 return any(all(job in skill for job,skill in zip(order,skills))for order in set(permutations(jobs)))
ck(97,[can_assign({'stamp'}),can_assign({'wrap'}),can_assign(set())],[True,True,False])
ck(98,[new for new in range(3)if all(4+new>=need for need in [5,6])],[2])
# The explicitly retained color proof plus new successful strap proof.
ck(99,[all([color,new_strap])for color,new_strap in [(True,False),(True,True)]],[False,True])
print(json.dumps({'bounded_aspects':len(results),'results':results},ensure_ascii=False,indent=2))

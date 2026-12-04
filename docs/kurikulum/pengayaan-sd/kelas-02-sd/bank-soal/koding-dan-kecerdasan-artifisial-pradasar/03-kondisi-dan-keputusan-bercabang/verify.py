"""Twelve finite checks of chosen branch/coverage/state cases; no global semantic certification."""
from itertools import product,permutations
from functools import lru_cache
checks=[]
def ok(n,p):
 assert p,n
 checks.append(n)
cards={'P':(True,True),'Q':(True,False),'R':(False,True),'S':(False,False)}
# The offered card Q is the only named offered input distinguishing AND/OR.
offered=[(False,False),(True,True),(True,False)];ok(62,[x for x in offered if (x[0] and x[1])!=(x[0]or x[1])]==[(True,False)])
n=2
if n<3:n+=1
if n>=3:n+=2
ok(67,n==5)
scores={name:int(r)+2*int(c)for name,(r,c)in cards.items()};ok(69,[k for k,v in scores.items()if v==2]==['R'])
def cond(name,r,c):return {'red':r,'circle':c,'both':r and c}[name]
worlds=[a for a in permutations(['red','circle','both'])if [i for i,v in enumerate(a)if cond(v,True,False)]==[0]and[i for i,v in enumerate(a)if cond(v,False,True)]==[1]];ok(73,worlds==[('red','circle','both')])
ok(74,[(h,p)for h,p in product([False,True],repeat=2)if int(h)+int(p)==1]==[(False,True),(True,False)])
def priority(n):
 if n>=3:return 'A'
 if n==3:return 'B'
 return 'C'
ok(76,priority(3)=='A' and all(priority(n)!='B' for n in range(10)))
ok(77,[(r,c)for r,c in cards.values()if (r and c)!=r]==[(True,False)])
expected=[False,True,True,True];states=list(product([False,True],repeat=2));ok(80,[small or red for small,red in states]==expected)
n=2
if n==2:n-=1
if n==1:n+=2
ok(90,n==3)
# Identify one unknown function from AND/OR/XOR using selectable two-bit input.
inputs=list(product([False,True],repeat=2));rules=[lambda a,b:a and b,lambda a,b:a or b,lambda a,b:a!=b]
@lru_cache(None)
def worst(candidates):
 if len(candidates)<=1:return 0
 best=100
 for a,b in inputs:
  groups=[tuple(i for i in candidates if bool(rules[i](a,b))==v)for v in [False,True]]
  if any(not g for g in groups):continue
  best=min(best,1+max(worst(g)for g in groups))
 return best
signatures=[(bool(f(True,False)),bool(f(True,True)))for f in rules];ok(93,worst((0,1,2))==2 and len(set(signatures))==3)
def first(r,c):return 'A' if r else ('B'if c else'C')
def second(r,c):return 'B' if c else ('A'if r else'C')
ok(95,[k for k,(r,c)in cards.items()if first(r,c)!=second(r,c)]==['P'])
def run(order):
 state={'name':False,'date':False}
 for step in order:
  if step=='name'and not state['name']:state['name']=True
  if step=='date'and state['name']:state['date']=True
 return state
ok(99,run(['name','date'])=={'name':True,'date':True} and run(['date','name'])=={'name':True,'date':False})
print(f'{len(checks)} finite aspects passed: '+','.join(map(str,checks)))

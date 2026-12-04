"""Finite checks for selected data/label puzzles; not a semantic review substitute."""
from itertools import product, combinations, permutations
checks=[]
def ok(n,v):
 assert v,n
 checks.append(n)
world=list(product(range(2),repeat=3))
tests=[(1,0,0),(0,0,1)]
signatures=[tuple(x[h]for x in tests)for h in range(3)]
ok(61,len(set(signatures))==3 and 2**1<3)
sets=[{0,1,2},{2,3}];ok(63,len(set.union(*sets))==4)
minimum=min(sum(x!=c for x in [0,0,0,1])+sum(x!=t for x in [0,1,1])for c,t in [(0,1),(1,0)]);ok(66,minimum==2)
p=(0,0,0);q=(1,1,1);r=(0,1,0);new=(0,1,1)
match=lambda a:sum(x==y for x,y in zip(a,new))
ok(69,(match(p),match(q))==(1,2))
ok(70,(match(p),match(q),match(r))==(1,2,2))
ok(72,len(world)==8)
ok(77,{4+sum(x)for x in product((0,1),repeat=3)}=={4,5,6,7})
ok(80,{6+2*x for x in (0,1)}=={6,8})
left=set('PQR');right=set('STU');forms={k:('circle'if k in 'PRS'else'triangle')for k in 'PQRSTU'}
fixes=[(a,b)for a in left for b in right if all(forms[x]=='circle'for x in left-{a}|{b})and all(forms[x]=='triangle'for x in right-{b}|{a})]
ok(81,fixes==[('Q','S')])
cards=[(0,0,0),(1,0,1),(0,1,1),(1,1,0)]
valid=[len(c)for n in range(1,5)for c in combinations(cards,n)if all({x[i]for x in c}=={0,1}for i in range(3))];ok(83,min(valid)==3)
candidates={'P':(1,0),'Q':(0,1),'R':(1,1),'S':(1,0)}
good=[set(c)for c in combinations(candidates,3)if {(0,0)}|{candidates[k]for k in c}==set(product((0,1),repeat=2))];ok(84,good==[set('PQR'),set('QRS')])
models=['LSLL','SSLS','LLSL'];vote=''.join(max('LS',key=lambda z:sum(x[i]==z for x in models))for i in range(4));ok(92,vote=='LSLL'and sum(a==b for a,b in zip(vote,'LSLS'))==3)
ok(93,[(c,t)for c in range(9)for t in range(9)if c+t+2==8 and c==t+2]==[(4,2)])
ok(94,4+3-2==5)
a=['S'if x=='L'else'L'for x in 'LLS'];a[0]='L';ok(95,''.join(a)=='LSL')
good=[x for x in permutations('CTS')if all(a!=b for a,b in zip(x,'CTS'))and x[2]=='C'];ok(98,good==[('T','S','C')])
print(f'{len(checks)} finite aspects passed: '+','.join(map(str,checks)))

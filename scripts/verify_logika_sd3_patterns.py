"""Finite pattern aspects; language and general-case arguments require manual reading."""
import json
records={}
def put(n,*args):records.setdefault(int(n),[]).append(args[0] if len(args)==1 else args)
from itertools import product,combinations,permutations
from collections import deque
put(61,[''.join(s) for s in product('PQ',repeat=6) if sum(3 if x=='P' else 2 for x in s)==15 and sum(1 if x=='P' else 2 for x in s)==9 and s[0]=='P' and 'PP' not in ''.join(s)])
obs=[3,7,11,16,19];put(62,[(a,d,[a+d*i for i in range(5)]) for a,d in product(range(11),range(1,6)) if sum(a+d*i!=x for i,x in enumerate(obs))==1])
vals=[2+3*(i//2) if i%2==0 else 16-2*(i//2) for i in range(8)];put(63,vals,sum(vals))
units=['AAB','AABA','AABB'];put(64,[[(''.join(units[j][(t-1)%len(units[j])] for t in (4,6))) for j in range(3)]])
obs='ABAABBABA';sol=[]
for unit in map(''.join,product('AB',repeat=3)):
 word=(unit*3);dist=sum(a!=b for a,b in zip(obs,word));sol.append((dist,unit,word))
put(65,sorted(sol))
put(66,[(step,[(step*t)%4 for t in (2,3,4)]) for step in (1,2,3) if sum((step*t)%4==v for t,v in [(2,2),(3,1),(4,0)])==2])
w='A';snaps=[w]
for i in range(3):w=w+'B'+w;snaps.append(w)
put(67,w,[(s.count('A'),s.count('B')) for s in snaps],sum(s.count('B') for s in snaps))
reach={(3,0)}
while True:
 new=reach|{(a-1,b+2) for a,b in reach if a}|{(a+1,b-2) for a,b in reach if b>=2}
 if new==reach:break
 reach=new
put(68,sorted(reach),(2,3) in reach)
fns=[lambda x:2*x+3,lambda x:3*x+1,lambda x:x+5]
for n in [1,2,3]:
 codes=[tuple(f(x) for x in [1,3,4][:n]) for f in fns]
 alph=[set(c[i] for c in codes) for i in range(n)]
 balls=[{v for v in product(*alph) if sum(a!=b for a,b in zip(v,c))<=1} for c in codes]
 put('69',n,codes,any(balls[i]&balls[j] for i,j in combinations(range(3),2)))
plans70=[]
for seq in product('AB',repeat=4):
 a=1+2*seq.count('A');b=2+2*seq.count('B');plans70.append((abs(a-b),a,b,''.join(seq)))
mn70=min(p[0]for p in plans70)
put(70,mn70,[(a,b,seq)for d,a,b,seq in plans70 if d==mn70])
word=''.join(('R' if n%2 else 'B')*n for n in range(1,8));put(71,word[:22],word[21],word[:22].count('R'),word[:22].count('B'))
def end72(n):
 seen=set()
 while n!=1 and n not in seen:seen.add(n);n=n//2 if n%2==0 else n+3
 return n==1
put(72,[n for n in range(1,10) if not end72(n)])
w=('ABAC'*5)[:18];out=w.replace('B','');put(73,w,out,len(out),out.count('A'),out.count('C'))
valid=[''.join(s) for s in product('AB',repeat=4) if 'AAA'not in ''.join(s) and 'BBB'not in ''.join(s)];put(74,[s for s in valid if s.count('A')!=2])
valid75=[''.join(s) for s in product('AB',repeat=8) if all(s[i:i+3].count('A')==2 for i in range(6))];put(75,valid75,sorted({s.count('A') for s in valid75}),[(s,s.count('A')) for s in valid75])
put(76,[(n,sum(range(1,n+1)),sum(range(n))) for n in range(1,7) if sum(range(1,n+1))+sum(range(n))==25])
rows=list(permutations((1,2,3)));grids=[]
for cols in product(rows,repeat=3):
 rr=list(zip(*cols))
 if all(sum(r)==6 for r in rr):grids.append(rr)
put(77,len(grids),all(sorted(r)==[1,2,3] for g in grids for r in g))
def banner(n):return [[(c-r)%3==0 for c in range(7)] for r in range(n)]
for n in range(1,7):
 b=banner(n)
 if all(sum(row[c] for row in b)>=2 for c in range(7)):put(78,n,sum(map(sum,b)));break
rects=[(w,h,w*h,2*(w+h)) for w in range(1,5) for h in range(w,5)];put(79,min((a[2],a,b) for a,b in combinations(rects,2) if a[2]==b[2] and a[3]!=b[3]))
words=[''.join(s) for s in product('RB',repeat=8) if s.count('R')==5 and s[0]==s[-1]=='R'];mn=min(s.count('RR') for s in words) # str.count nonoverlap failsRRR pair count! fixbelow
counts=lambda s:sum(a==b=='R' for a,b in zip(s,s[1:]));mn=min(map(counts,words));put(80,mn,[s for s in words if counts(s)==mn])
put(81,sorted({((n+2)*2)-(n*2+2) for n in range(11)}))
for initial in range(4):
 balance=initial;okay=True
 for c in 'RRBBB'*10:
  balance+=1 if c=='B' else -1
  if balance<0:okay=False
 put(82,initial,okay,balance)
w='R'
for _ in range(13):w=''.join('B' if x=='R' else 'R' for x in w)+'R'
put(83,w,len(w),w.count('R'),w.count('B'))
put(84,[(n,('ABAC'*5)[:n].count('A')) for n in range(1,21) if (w:=('ABAC'*5)[:n]).count('B')==4 and w.count('C')==3 and w[-1]=='B'])
for k in [4,5,6]:
 w=[1]
 for pos in range(2,8):w.append(w[-1]+(5 if pos>=k else 2))
 if w[2]==5 and w[5]==17:put(85,k,w)
words=[''.join(s) for s in product('AB',repeat=8) if s.count('A')==4 and s[0]=='A' and sum(a!=b for a,b in zip(s,s[1:]))==3];put(86,len(words),words)
obs='RBRBBBRR';candidates=[(''.join(s),sum(a!=b for a,b in zip(s,obs))) for s in product('RB',repeat=8) if s.count('R')==4 and s==s[::-1]];mn=min(d for s,d in candidates);put(87,mn,[s for s,d in candidates if d==mn])
obs='RRBRBBRBBR';kept=[]
for n in range(1,11):
 for inds in combinations(range(10),n):
  s=''.join(obs[i] for i in inds)
  if s[0]=='R' and s[-1]=='B' and all(a!=b for a,b in zip(s,s[1:])):kept.append(s)
put(88,max(map(len,kept)),10-max(map(len,kept)))
put(89,[(m,a) for m,a in product([1,2,3],range(7)) if m*2+a==7 and m*5+a==13])
sol=[]
for rule in 'PQ':
 for start in range(1,6):
  n=start
  for _ in range(2):n=2*n-1 if rule=='P' else 2*(n-1)
  if n==10:sol.append((rule,start))
put(90,sol)
put(91, min(n for n in range(2,8) if n*(n-1)//2>=9),5*4//2)
put(92,[(a,d,sum(a+d*i for i in range(5)),a+3*d) for a,d in product(range(1,5),range(1,4)) if a+2*d==7])
for n in [5,6]:
 ws=[''.join(s) for s in product('AB',repeat=n) if s[0]=='A' and all(s[i]==s[i+gap] for gap in [3,4] for i in range(n-gap))]
 put(93,n,ws)
put(94,[s for s in product(range(1,7),repeat=7) if sum(s)==25 and all(a+b==7 for a,b in zip(s,s[1:]))])
steps=[s for s in product([1,3],repeat=4) if 2+sum(s)==10];put(95,len(steps),sorted({2+s[0]+s[1] for s in steps}))
w=('AAB'*6);out=w[::2];put(96,out,len(out),out.count('A'),out.count('B'))
values=[2*n+1 if n%2==0 else 2*n-1 for n in range(1,11)];put(97,values,len(set(values)))
p=[2+3*i for i in range(7)];q=[5+2*i for i in range(7)];put(98,[i+1 for i,(a,b) in enumerate(zip(p,q)) if a==b],[i+1 for i,(a,b) in enumerate(zip(p,q)) if a>b][0])
triples=[(a,a+2,a+4) for a in [1,3,5,7]];put(99,min((abs(sum(s)-23),sum(s),s) for s in triples))
masks=[sum(1<<(r*3+c) for c in range(3)) for r in range(3)]+[sum(1<<(r*3+c) for r in range(3)) for c in range(3)];reachable={0}
while True:
 new=reachable|{s^mask for s in reachable for mask in masks}
 if new==reachable:break
 reachable=new
put(100,len(reachable),16 in reachable)

actual={n:vs[0]if len(vs)==1 else vs for n,vs in records.items()}
actual[65]=(actual[65][0][0],[(unit,word)for d,unit,word in actual[65]if d==actual[65][0][0]])
expected={
61:['PQPQPQ','PQPQQP','PQQPQP'],
62:[(3,4,[3,7,11,15,19])],
63:([2,16,5,14,8,12,11,10],78),
64:[['AB','AA','BA']],
65:(1,[('ABA','ABAABAABA')]),
66:[(1,[2,3,0])],
67:('ABABABABABABABA',[(1,0),(2,1),(4,3),(8,7)],11),
68:([(0,6),(1,4),(2,2),(3,0)],False),
69:[(1,[(5,),(4,),(6,)],True),(2,[(5,9),(4,10),(6,8)],True),(3,[(5,9,11),(4,10,13),(6,8,9)],False)],
70:(1,[(5,6,'AABB'),(5,6,'ABAB'),(5,6,'ABBA'),(5,6,'BAAB'),(5,6,'BABA'),(5,6,'BBAA')]),
71:('RBBRRRBBBBRRRRRBBBBBBR','R',10,12),
72:[3,6,9],
73:('ABACABACABACABACAB','AACAACAACAACA',13,9,4),
74:['AABA','ABAA','BABB','BBAB'],
75:(['AABAABAA','ABAABAAB','BAABAABA'],[5,6],[('AABAABAA',6),('ABAABAAB',5),('BAABAABA',5)]),
76:[(5,15,10)],
77:(12,True),
78:(6,14),
79:(4,(1,4,4,10),(2,2,4,8)),
80:(1,['RRBRBRBR','RBRRBRBR','RBRBRRBR','RBRBRBRR']),
81:[2],
82:[(0,False,10),(1,False,11),(2,True,12),(3,True,13)],
83:('BRBRBRBRBRBRBR',14,7,7),
84:[(14,7)],
85:(5,[1,3,5,7,12,17,22]),
86:(9,['AAABABBB','AAABBABB','AAABBBAB','AABAABBB','AABBAABB','AABBBAAB','ABAAABBB','ABBAAABB','ABBBAAAB']),
87:(2,['RRBBBBRR','RBRBBRBR']),
88:(6,4),
89:[(2,3)],
90:[('Q',4)],
91:(5,10),
92:[(1,3,35,10),(3,2,35,9)],
93:[(5,['AAAAA','AABAA']),(6,['AAAAAA'])],
94:[(4,3,4,3,4,3,4)],
95:(6,[4,6,8]),
96:('ABAABAABA',9,6,3),
97:([1,5,5,9,9,13,13,17,17,21],6),
98:([4],5),
99:(2,21,(5,7,9)),
100:(32,False)
}
assert set(actual)==set(range(61,101))
for n in range(61,101):assert actual[n]==expected[n],(n,actual[n],expected[n])
print(json.dumps({'checks':40,'manual_general_case_arguments':[62,69,77,81,82,93,94,97,100],'results':[{'question':n,'finite_case':str(actual[n])}for n in range(61,101)],'limits':'Finite model outputs, not a certificate of prose, distractor quality, difficulty or unbounded claims. General arguments read manually.'},ensure_ascii=False,indent=2))

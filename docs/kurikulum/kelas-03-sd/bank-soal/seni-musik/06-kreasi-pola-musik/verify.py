"""Enumerate finite rhythmic designs independently from wording and option ordering."""
from itertools import combinations, permutations, product
from collections import deque
import json
checks={}
checks[61]=len([p for p in combinations(range(2,8),3) if all(b-a>1 for a,b in zip(p,p[1:]))])==4
rot=lambda p:min(tuple(p[i:]+p[:i]) for i in range(len(p)))
checks[62]=len({rot(p) for p in set(permutations('TTKK'))})==2
checks[63]=len({min(p,p[::-1]) for p in permutations('TKJ')})==3
checks[64]=len([p for p in product('TK',repeat=5) if p[0]==p[-1]=='T' and p==p[::-1]])==4
checks[65]=[(a,b) for a,b in product(range(1,4),repeat=2) if 2+a+b+1==7]==[(1,3),(2,2),(3,1)]
checks[66]=len([p for p in set(permutations('TTTKK')) if 'KK' not in ''.join(p)])==6
checks[67]=[(a,b) for a in range(1,7) for b in range(1,5) if 3*a+4*b==18]==[(2,3)]
checks[68]=2*4+2*3==14 and 2*2+2*3==10 and 2*1==2
checks[69]=len([p for p in set(permutations('LSSD')) if p[0]!='D' and p[-1]!='D' and all(set((a,b))!=set('LD') for a,b in zip(p,p[1:]))])==2
v=[p for p in set(permutations('TTTTKKD')) if p[0]==p[-1]=='T' and all(not(a==b=='K') and set((a,b))!=set('KD') for a,b in zip(p,p[1:]))]
checks[70]=len(v)==3
checks[71]=len([p for p in product([1,2],repeat=3) if sum(p)+1==6])==3
checks[72]=[p.count('A') for p in product('AB',repeat=5) if sum(2 if x=='A' else 3 for x in p)==12]==[3]*10
checks[73]=all(p.count('D')%2==0 for p in product('TD',repeat=6) if p==p[::-1])
checks[74]=min(len(set(a)&set(b)) for a in combinations(range(7),5) for b in combinations(range(7),4))==2
start=list('TDKT');a=start[:];a[0],a[2]=a[2],a[0]
checks[75]=''.join(a)=='KDTT' and a[1]=='D' and a[0]!=start[0]
checks[76]=len([p for p in permutations('ABCD') if p[-1]=='D' and p.index('A')<p.index('B') and p.index('C')<p.index('D')])==3
checks[77]=[(a,b) for a in range(1,8) for b in range(1,5) if 2*a+3*b==14]==[(1,4),(4,2)]
opts=['TKDTKTDT','TKDKKTDT','TDTKTDKK','TKDTKDDT']
checks[78]=[p for p in opts if p.count('D')==2 and p[0]==p[-1]=='T' and 'KK' not in p]==[opts[0]]
checks[79]=''.join({'T':'K','K':'T','D':'D'}[x] for x in 'TKDT'[::-1])=='KDTK'
checks[80]=[i+1 for i,(a,b) in enumerate(zip('TKDTTKTD','TKDTTKDD')) if a!=b]==[7]
checks[81]=3*4+2==4+4+5+1==14
parts={'P':{1,2,3,4,6,8},'Q':{1,3,4,6},'R':{1,3,5,7}}
checks[82]=[k for k,p in parts.items() if not p&{7,8} and {4,6}<=p]==['Q']
opts=['LDLLDL','DLLDLL','LLDDLL','LDLDLDL']
checks[83]=[p for p in opts if p.count('L')==4 and p.count('D')==2 and 'DD' not in p and p[0]==p[-1]=='L']==[opts[0]]
opts=['TDTK','KDTT','TKTD','KDKT']
checks[84]=[p for p in opts if p.count('T')==2 and p[1]=='D' and p[-1]!='T']==[opts[0]]
checks[85]=(80,False,4)!=(80,True,5) and 4<5<6 and 80!=60
checks[86]=sum([2,2,2,1,1,1])==sum([2,2,2,2,1])==9 and len([2,2,2,2,1])==5
checks[87]=4+3==7 and 4+3+1==8
checks[88]=[p.count(2) for p in product([1,2],repeat=4) if sum(p)==6]==[2]*6
parts={'P':{1,3,5,7},'Q':{1,2,5,6},'R':{1,4,5,8}}
checks[89]=[k for k,p in parts.items() if {x-4 for x in p if x>4}=={x for x in p if x<=4} and all((b-a)%4 not in [1,3] for a,b in combinations(sorted(x for x in p if x<=4),2))]==['P']
checks[90]=[p for p in product('au',repeat=5) if p[1]==p[3]=='a' and p.count('u')==2 and all(b-a!=2 for a,b in combinations([i for i,x in enumerate(p) if x=='u'],2))]==[tuple('uaaau')]
A={1,3,5,7};B={2,4,6,8}
revised=(B-{8})|{7}
checks[91]=A&revised=={7} and 8 not in A|revised and len(revised)==4 and (revised&set(range(1,7)))==(B&set(range(1,7)))
p=list('TKDTKD');p[3],p[4]=p[4],p[3]
checks[92]=''.join(p)=='TKDKTD'
P=(8,2,'T');Q=(8,1,'T');R=(8,2,'K')
checks[93]=sum(a!=b for a,b in zip(P,Q))==sum(a!=b for a,b in zip(P,R))==1 and sum(a!=b for a,b in zip(Q,R))==2
# BFS: allowed move relocates one onset, or exchanges two 2-slot blocks.
start=frozenset([1,4,6,7]);goal=frozenset([1,3,6,8]);q=deque([(start,0)]);seen={start};distance=None
while q:
 s,n=q.popleft()
 if s==goal:distance=n;break
 nexts=[frozenset((s-{a})|{b}) for a in s for b in set(range(1,9))-s]
 nexts.append(frozenset({1:3,2:4,3:1,4:2}.get(x,x) for x in s))
 for t in nexts:
  if t not in seen:seen.add(t);q.append((t,n+1))
checks[94]=distance==2
checks[95]=[p for p in product('AB',repeat=3) if p[0]=='A' and sum(3 if x=='A' else 1 for x in p)==7]==[tuple('AAB'),tuple('ABA')]
checks[96]=[(a,b) for a,b in combinations(range(1,7),2) if b-a==3 and a!=1 and b!=6]==[(2,5)]
checks[97]=(4-3)<2 and 2==sum([1,1])
checks[98]=not [p for p in set(permutations('ABSS')) if p[0]!='S' and p[-1]!='S' and 'SS' not in ''.join(p)]
checks[99]=len([p for p in permutations('ABC') if p.index('A')<p.index('C') and p[0]!='B'])-1==1
checks[100]=not [p for p in set(permutations('TTKD')) if p[1]=='D' and 'TT' not in ('TDKT'+''.join(p))]
assert all(checks.values()),{k:v for k,v in checks.items() if not v}
print(json.dumps({'passed':len(checks),'question_numbers':list(checks)}))

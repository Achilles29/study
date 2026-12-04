"""Enumerasi terbatas tingkat ordinal (1 pelan, 2 sedang, 3 keras); bukan desibel."""
from itertools import product,permutations
from collections import deque
checks=0
def ck(n,x,y):
 global checks
 assert x==y,(n,x,y)
 checks+=1
def changes(s):return sum(a!=b for a,b in zip(s,s[1:]))
ck(61,[s for s in [1,2,3]if all(1<=x<=3for x in[s,s+1,s,s-1])],[2])
ck(62,sum([1,0,1,1]),3)
trial={'P':(1,1),'Q':(3,1),'R':(1,3),'S':(3,3)}
ck(63,[pair for pair in ['PQ','PR','PS','QR','QS','RS']if trial[pair[0]][1]==trial[pair[1]][1]and trial[pair[0]][0]!=trial[pair[1]][0]],['PQ','RS'])
ck(64,len([s for s in product([1,2,3],repeat=5)if s[0]==1 and s[-1]==3 and set(s)=={1,2,3}and all(a<=b for a,b in zip(s,s[1:]))]),6)
ck(65,sum(a>b for i,a in enumerate([1,3,2,1])for b in[1,3,2,1][i+1:]),3)
ck(67,[s for s in product([1,3],repeat=6)if s[0]==s[-1]==1 and s[1]==s[4]==3 and changes(s)==2],[(1,3,3,3,3,1)])
# Rank permutations: letters listed from soft to loud.
w=[s for s in permutations('ABCD')if s.index('A')>s.index('B')and s.index('C')>s.index('D')and s.index('C')>s.index('A')]
ck(68,(all(s[-1]=='C'for s in w),{s.index('B')<s.index('D')for s in w}),(True,{False,True}))
possible=[]
for start,cmd in product([1,2],[-1,0,1]):
 path=[start,start+1,start+1+cmd,start+cmd]
 if min(path)>=1 and max(path)<=3 and 3in path and path[-1]==1:possible.append((start,cmd))
ck(69,possible,[(2,-1)])
ck(70,[{'O':3,'T':1}[x]for x in ['T','O','T']],[1,3,1])
ck(71,[(a,b)for a,b in[(3,1),(1,1),(3,3)]if(a==3or b==3)!=(a==b==3)],[(3,1)])
ck(72,(sum(a!=b for a,b in zip([1,3,1,3],[1,1,3,3])),len([s for s in product([1,3],repeat=4)if s[0]==s[1]and s[2]==s[3]and sum(a!=b for a,b in zip(s,[1,3,1,3]))==2])),(2,4))
def erased(s):
 i=s.index(3);return s[:i+1]+(1,)*(len(s)-i-1)
ck(73,[s for s in set(permutations([1,1,2,3]))if erased(s)==(1,3,1,1)and s[-1]!=s[0]],[(1,3,1,2)])
ck(74,[name for name,s in {'P':(2,3,2),'Q':(2,1,2),'R':(1,2,1)}.items()if s==(1,2,1)or(min(s)>=2 and tuple(x-1for x in s)==(1,2,1))],['P','R'])
valid=[]
for i,j in[(0,1),(0,3),(1,2),(1,3)]:
 s=[1,2,3,1];s[i],s[j]=s[j],s[i]
 if not any(a==b==1for a,b in zip(s*2,(s*2)[1:])):valid.append((i+1,j+1))
ck(75,valid,[(1,2)])
ck(76,[s for s in product([1,2,3],repeat=4)if s[0]==2 and s[-1]==1 and all(abs(a-b)==1for a,b in zip(s,s[1:]))],[(2,1,2,1),(2,3,2,1)])
ck(77,min(sum(a!=b for a,b in zip([1,2,3,2],s))for s in product([1,2,3],repeat=4)if s==s[::-1]),2)
ck(79,len([s for s in product([1,3],repeat=6)if s.count(3)==2 and s[0]==s[-1]==1 and all(not(a==b==3)for a,b in zip(s,s[1:]))]),3)
ck(80,([s for s in product([1,3],repeat=6)if s[0]==1 and s.count(1)==3 and changes(s)==1],[s for s in product([1,3],repeat=6)if s[0]==1 and s.count(1)==3 and changes(s)==5]),([(1,1,1,3,3,3)],[(1,3,1,3,1,3)]))
ck(81,{s.count(1)for s in product([1,2,3],repeat=4)if set(s)=={1,2,3}and tuple(3if x==3else 1for x in s)==(1,3,1,1)},{1,2})
ck(82,len([s for s in product([1,2,3],repeat=4)if s[0]==1 and s[-1]==3 and s[1]!=1 and [b-a for a,b in zip(s,s[1:])].count(1)==2 and [b-a for a,b in zip(s,s[1:])].count(0)==1]),2)
ck(83,len([s for s in product(range(1,5),repeat=3)if s[0]>s[1]>s[2]>s[0]]),0)
ck(84,[(adj,len([s for s in product([1,3],repeat=5)if s[0]==s[-1]==1 and s.count(3)==2 and any(a==b==3for a,b in zip(s,s[1:]))==adj]))for adj in[False,True]],[(False,1),(True,2)])
edges=[(0,1),(1,2),(2,0)]
ck(85,[k for k in range(3)if any(all(s[a]!=s[b]for j,(a,b)in enumerate(edges)if j!=k)for s in product([1,3],repeat=3))],[0,1,2])
ck(86,[s for s in product([1,3],repeat=4)if all(a!=b for a,b in zip(s,s[1:]))],[(1,3,1,3),(3,1,3,1)])
ck(87,len([s for s in permutations([1,2,3])if s[0]<s[-1]]),3)
ck(88,len(set(product('PQ',['on','off']))-{('P','off'),('Q','on')}),2)
ck(89,[s for s in product([1,2,3],repeat=4)if s[0]==s[-1]==2 and s[1]>s[0]and s[2]<s[1]and s[-1]>s[2]],[(2,3,1,2)])
# Universal claims: loud implies drum, drum implies flute, some soft with flute.
ck(90,all(f for l,d,f in product([False,True],repeat=3)if(not l or d)and(not d or f)and l),True)
ck(92,len([s for s in product([1,3],repeat=2)if 1in s]),3)
ck(93,[{1:3,3:1}[{1:3,3:1}[x]]for x in[1,3]],[1,3])
ck(94,len([s for s in permutations([1,2,3])if s[0]!=1 and s[1]<s[2]]),2)
ck(95,[s for s in product([1,3],repeat=4)if s[0]==s[2]and s[1]==s[3]and s.count(3)==2],[(1,3,1,3),(3,1,3,1)])
ck(97,[s for s in permutations([1,2,3])if tuple(min(x+1,3)-1for x in s)==(1,2,2)and s[1]>s[2]],[(1,3,2)])
ck(98,len([s for s in product([1,2,3],repeat=4)if s[0]==s[-1]==1 and sorted(b-a for a,b in zip(s,s[1:]))==[-1,0,1]]),3)
ck(99,[sum(x==1for x in s)for s in product([1,3],repeat=5)if s[0]==1 and s[-1]==3 and changes(s)==1 and s.count(1)>s.count(3)],[4,3])
ck(100,(changes([1,3,1,3]),len([s for s in product([1,3],repeat=4)if s[0]==1 and s[-1]==3 and s[1]==3 and s[2]==1 and changes(s)==1])),(3,0))
print(f'{checks} pemeriksaan model terbatas lulus')

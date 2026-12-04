"""Selected finite reasoning checks; not certification of every semantic claim."""
from itertools import product,combinations
checks=[]
def ok(n,v):
 assert v,n
 checks.append(n)
ok(62,5-3==2 and 3>2)
outcomes=[(3+sum(x),2+2-sum(x))for x in product((0,1),repeat=2)];ok(64,[x for x in outcomes if x[1]>x[0]]==[(3,4)])
completions=[(1,1,1,1,0)+x for x in product((0,1),repeat=3)];ok(65,all(not all(x)for x in completions))
pictures={'P':(3,0),'Q':(4,2),'R':(4,1)};winner=min(pictures,key=lambda k:(-pictures[k][0],pictures[k][1]));ok(69,winner=='R')
ok(70,4+2-1==5)
ok(71,[n for n in range(13)if sum((n==4,n>2,n==2))==2]==[4])
ok(74,3+2==5>4)
before=[4,3,2];after=[before[0]-1,before[1]+1,before[2]];ok(75,after==[3,4,2]and sum(before)==sum(after)==9)
ok(80,{2+sum(x)for x in product((0,1),repeat=2)}=={2,3,4})
ok(81,[4,3-1,2]==[4,2,2]and sum((4,3-1,2))==8)
ok(84,[n for n in range(7)if sum((n==4,n<=4,n>=4))==2]==[])
ok(85,all(5+sum(x)>2+2-sum(x)for x in product((0,1),repeat=2)))
ok(88,6*2==12>8)
sources={'P':{'count','time'},'Q':{'color','beauty'},'R':{'preference'}};need={'count','time','color'};good=[x for size in (1,2)for x in combinations(sources,size)if need<=set.union(*(sources[k]for k in x))];ok(94,good==[('P','Q')])
ok(96,min(k for k in range(5)if 3+k>max(4,2))==2)
transcripts={n:('yes',)if n==2 else('no','yes'if n==3 else'no')for n in (2,3,4)};ok(97,len(set(transcripts.values()))==3 and max(map(len,transcripts.values()))==2 and 2**1<3)
counts=[3,2,8-3-2];ok(98,counts==[3,2,3]and [i for i,n in enumerate(counts)if n==max(counts)]==[0,2])
events=[(-1,1),(1,), (2,),(-1,)];ok(99,[e for e in events if 4+sum(e)==4]==[(-1,1)])
print(f'{len(checks)} finite aspects passed: '+','.join(map(str,checks)))

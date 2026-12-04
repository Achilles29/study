"""Twelve targeted finite cases, including minimum single-loop representation."""
checks=[]
def ok(n,v):
 assert v,n
 checks.append(n)
p=3;complete=0;stopped=False
for j in range(10):
 for move in [1,-1,-1]:
  if p+move<1:stopped=True;break
  p+=move
 if stopped:break
 complete+=1
ok(67,complete==2 and p==1)
x=list('RBY')
for _ in range(5):x=x[1:]+x[:1]
ok(69,x==list('YRB'))
def periods(s):return [k for k in range(1,len(s))if len(s)%k==0 and s[:k]*(len(s)//k)==s]
ok(71,min(periods('ABABABAB'))==2)
# Two concrete complete results share the visible prefix, refuting exact count 2.
ok(76,('RB'*2)[:4]==('RB'*3)[:4]=='RBRB' and len('RB'*2)!=len('RB'*3))
ok(79,min(periods('RBRYRBRY'))==4)
x=list('ABC')
for _ in range(2):x=x[-1:]+x[:-1];x[0],x[1]=x[1],x[0]
ok(85,x==list('ABC'))
r=c=h=0;dirs=[(-1,0),(0,1),(1,0),(0,-1)];visited=[(r,c)]
for _ in range(4):dr,dc=dirs[h];r+=dr;c+=dc;visited.append((r,c));h=(h+1)%4
ok(86,(r,c,h)==(0,0,0) and len(set(visited))==4)
p=1;places=[p]
for _ in range(2):
 for mv in [1,1,-1]:p+=mv;places.append(p)
ok(87,places==[1,2,3,2,3,4,3]and len(set(places))==4)
possible=[n for n in range(13)if 2*n<=6 and n<=6];ok(90,max(possible)==3)
s='LS'*3;ok(93,len(s)==6 and s[:3]!=s[3:])
s='AABABC';plans=[(len(s),'plain')]
for begin in range(len(s)):
 for size in range(1,len(s)+1):
  block=s[begin:begin+size]
  if len(block)!=size:continue
  for repetitions in range(2,len(s)+1):
   length=size*repetitions
   if s[begin:begin+length]==block*repetitions:
    plans.append((len(s)-length+size+1,(begin,block,repetitions)))
ok(95,min(x[0]for x in plans)==5 and (5,(1,'AB',2))in plans)
target='ABABABC';plans={'P':'AB'*3+'C','Q':'ABC'*3,'R':'AB'*2+'ABC'};ok(100,[k for k,v in plans.items()if v==target]==['P','R'])
print(f'{len(checks)} finite aspects passed: '+','.join(map(str,checks)))

"""Pemeriksaan terbatas beberapa penalaran; bukan pengganti pembacaan soal."""
from itertools import product,permutations
from collections import deque
checks=0
def ck(n,actual,expected):
 global checks
 assert actual==expected,(n,actual,expected)
 checks+=1
# T=tepuk, K=ketuk, D=diam; slot sama panjang.
ck(62,[s for s in product('TD',repeat=4)if s.count('T')==1 and sum(a!=b for a,b in zip(s,'TTDD'))==1 and sum(a!=b for a,b in zip(s,'TDTD'))==1],[tuple('TDDD')])
ck(63,[''.join(x)for x in permutations('ABC')if (z:=''.join({'A':'TD','B':'K','C':'T'}[i]for i in x)).endswith('T')and z.find('K')==z.find('D')+1],['ABC'])
ck(65,len({s for s in permutations('TTKKD')if s[2]=='D' and set(s[:2])==set('TK')and set(s[3:])==set('TK')and s[0]==s[-1]}),2)
ck(66,{s for s in permutations('TTKD')if s.index('D')==s.index('K')+1 and s.index('T')<s.index('K')and s[-1]=='T'},{tuple('TKDT')})
# BFS adjacent swaps.
def dist(start,target,neighbors):
 q=deque([(start,0)]);seen={start}
 while q:
  s,d=q.popleft()
  if s==target:return d
  for t in neighbors(s):
   if t not in seen:seen.add(t);q.append((t,d+1))
def adjacent(s):
 for i in range(len(s)-1):yield s[:i]+s[i+1]+s[i]+s[i+2:]
def moves(s):
 for i in range(len(s)):
  z=s[:i]+s[i+1:]
  for j in range(len(s)):yield z[:j]+s[i]+z[j:]
ck(67,dist('TKDH','DTKH',adjacent),2)
ck(68,['TKK'[(n-1)%3]for n in [2,4,6]],list('KTK'))
ck(69,sum((a==b)for a,b in zip('TTDDTD','TDTDTD')),4)
ck(70,[s for s in product([1,2],repeat=3)if sum(s)==5 and s[0]<s[1]and s[0]<s[2]],[(1,2,2)])
ck(72,{'TDKK'[i:]+'TDKK'[:i]for i in range(4)},{'TDKK','DKKT','KKTD','KTDK'})
ck(73,min(sum(x!=y for x,y in zip('TDDTTDTD',s))for s in ['TDTDTDTD','DTDTDTDT']),2)
ck(75,dist('KTD','DTK',moves),2)
ck(77,[s for s in product('TD',repeat=6)if s[0]=='T'and s[:2]*3==s and s[:3]*2==s],[tuple('TTTTTT')])
ck(78,any(all((v=='K')==(i%2==1)for i,v in enumerate(p*2))for p in product('KD',repeat=3)),False)
ck(79,len([p for p in product('TD',repeat=3)if sum(x!=y for x,y in zip(p*2,'TDDTTD'))==3]),4)
ck(80,{''.join(s):sum(x[-1]in'TK'and y[0]in'TK'for x,y in zip([{'A':'TD','B':'DK','C':'TDT'}[k]for k in s],[{'A':'TD','B':'DK','C':'TDT'}[k]for k in s][1:]))for s in permutations('ABC')if ''.join(s)in['BCA','ABC','CAB','ACB']},{'ABC':1,'ACB':0,'BCA':2,'CAB':1})
ck(81,[n for n in range(1,7)if n>=4 and n+1<=6],[4,5])
ck(82,len({s for s in permutations('TTKD')if s.index('K')in[1,2]and s.index('D')>s.index('K')}),3)
ck(84,[s for s in product('TD',repeat=4)if s[:2]==tuple('TD')and s[2:].count('T')==1],[tuple('TDTD'),tuple('TDDT')])
ck(85,len({s[:2]for s in ['TTD','TDT','DTT','DDD']}),4)
ck(86,[''.join(s)for n in range(1,5)for s in product('AB',repeat=n)if 'A'in s and s[0]==s[-1]=='B'and sum(2if x=='A'else 3for x in s)==8],['BAB'])
ck(87,('KDTKDTK'.count('T'),'KDTKDTK'.count('D')),(2,2))
ck(89,[s for s in ['TDKDT','TKDDT','TDDKT','DTKDT']if all(any(s[:i]+s[i+1:]==t for i in range(5))for t in ['TDKD','TKDT'])],['TDKDT'])
ck(90,[i for i,s in enumerate(['TDDT','TTDD','DTTD'])if s[1]!=s[2]],[1])
ck(91,[a+2for a,b in product([2,3],repeat=2)if a+b+1==6],[4,5])
ck(92,len([x for x in range(3)if 2-x>=1]),2)
ck(93,[n+2for n in [1,4,7]if n+2<=8],[3,6])
ck(94,[s for s in ['DDTT','TDTD','DTTD','TDDT']if s.count('T')==2 and'TT'not in s*2],['TDTD'])
ck(95,len([s for s in product(['TK','KT'],repeat=3)if s[0]!=s[1]and sum(a[-1]==b[0]for a,b in zip(s,s[1:]))==1]),2)
res=set()
for i,c in enumerate('TKDTKD'):
 if c!='K':continue
 z='TKDTKD'[:i]+'TKDTKD'[i+1:]
 for j in range(6):
  out=z[:j]+c+z[j:]
  if 'KK'in out and'DD'not in out:res.add(out)
ck(96,res,{'TDTKKD','TKKDTD'})
ck(97,[''.join(s)for s in permutations('PQR')if (out:=''.join({'P':'TD','Q':'KDT','R':'DK'}[k]for k in s)).startswith('K')and'DD'not in out],['QRP'])
ck(98,len([s for s in product('TD',repeat=6)if s.count('T')==3 and s[0]==s[-1]=='D'and'TT'not in ''.join(s)]),0)
ck(99,[s for s in product('TD',repeat=3)if s.count('T')*3==6 and s[0]!=s[-1]],[tuple('TTD'),tuple('DTT')])
ck(100,[s for s in product('TDK',repeat=4)if s[0]==s[-1]=='T'and {''.join(s[i:i+2])for i in range(3)}=={'TD','DK','KT'}],[tuple('TDKT')])
print(f'{checks} pemeriksaan model terbatas lulus')

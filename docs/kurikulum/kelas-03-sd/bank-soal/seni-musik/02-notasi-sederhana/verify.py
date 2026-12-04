"""Finite models of symbolic durations, sequence rules and question options."""
import itertools,json,pathlib
rows=[l.split('|') for l in pathlib.Path(__file__).with_name('naskah.txt').read_text().splitlines()]
def events(s):
 out=[]
 for k,t in enumerate(s.strip('[]() ').split(),1):
  if t=='.':
   assert out and out[-1]['pitch']!=0
   out[-1]['duration']+=1
  elif t=='0':out.append({'pitch':0,'start':k,'duration':1})
  else:out.append({'pitch':int(t),'start':k,'duration':1})
 return out
def stats(s):
 es=events(s);return sum(e['duration'] for e in es),sum(e['pitch']!=0 for e in es),sum(e['duration'] for e in es if e['pitch']==0)
def valid_options(n,predicate):
 q=rows[n-1];opts=q[2:6];passed=[o for o in opts if predicate(o)]
 assert passed==[q[2]],(n,passed,q[2]);return True
checks={}
checks[33]=stats('1 . 2 0')==(4,2,1)
checks[39]=events('3 . . 2')[0]['duration']==3
checks[44]=stats('1 2 0 3')[1]>stats('1 . . 2')[1]
checks[46]=stats('4 2 . 0')==(4,2,1)
checks[61]=valid_options(61,lambda s:s.split().count('1')==2 and s.split().count('2')==2 and s.split().count('0')==2 and s.split()[0]=='1' and s.split()[-1]=='0' and '0 0' not in s)
checks[62]=stats('1 . 2 0')[2]*3+2==5
checks[63]=valid_options(63,lambda s:(p:=s.split()).index('1')<p.index('3') and p.index('2')==p.index('1')+1 and p[0]!='4')
checks[64]=stats('3 . 0 2')==(4,2,1)
checks[65]=stats('1 . 2 0 3 . 0 1')==(8,4,2)
checks[66]=valid_options(66,lambda s:(p:=list(map(int,s.split())))[1]==max(p) and p[2]>p[0])
checks[68]=valid_options(68,lambda s:s.split().count('0')==2 and '0 0' not in s and s.split()[-1]=='2')
checks[69]=len([1,2,3,4,5]+[4,3,2,1])==9
checks[70]=stats('1 . 2 2 1 . 2 2')==(8,6,0)
checks[71]=tuple(2*x+y for x,y in zip(stats('3 . 0 2'),(1,0,1)))==(9,4,3)
checks[72]=stats('1 0 2 0')[1]+stats('1 3 2 3')[1]==6
checks[73]=[e['duration'] for e in events('1 . 2 3 . 0 5 .')]==[2,1,2,1,2]
checks[74]=stats('0 3 1 2 3 .')==(6,4,1)
checks[75]=stats('1 2 3 .')==(4,3,0)
checks[76]=events('1 0 2 . 3 0 1')[3]['start']==5 and events('1 0 2 . 3 0 1')[2]['duration']==2
checks[77]=valid_options(77,lambda s:(p:=s.split())==p[::-1] and p[0]=='1' and p[2]=='5' and len(set(p))==3)
checks[78]=[k for k in range(1,5) if ((k in [1,2,4])!=(k in [2,3]))]==[1,3,4]
checks[79]=[0 if a==0 else a+1 for a in reversed([1,2,0,3])]==[4,0,3,2]
checks[80]=tuple(x+y for x,y in zip(stats('4 . . 0'),stats('4 4 4 0')))==(8,4,2)
checks[81]=valid_options(81,lambda s:(p:=s.split())[-1]=='2' and p.index('0') not in (0,3) and set(p[p.index('0')-1:p.index('0')+2:2])=={'1','3'})
checks[83]=4*stats('1 0 2')[2]+1==5
checks[84]=valid_options(84,lambda s:(p:=list(map(int,s.split())))[0]==2 and p[-1]==4 and set(p[1:3])=={1,3} and sum(p[i+1]<p[i] for i in range(3))==1 and p[2]>p[0])
checks[86]=tuple(2*a+b for a,b in zip(stats('1 0 2'),stats('3 . 0')))==(9,5,3)
checks[87]=valid_options(87,lambda s:(p:=s.split())[0]=='0' and p[2]=='0' and p[-1]=='3' and [x for x in p if x!='0']==['1','2','3'])
checks[89]=[x+1 for x in reversed([2,4,3,1])]==[2,4,5,3]
checks[90]=stats('1 . 2 0 2 3 . 0')==(8,4,2)
checks[92]=[0 if x==0 else x-1 for x in reversed([0,2,4,0])]==[0,3,1,0]
checks[93]=stats('1 3 2 .')==(4,3,0)
checks[95]=len(set([1,2,3,5,6])&set([1,3,4,5,6]))==4 and len(set([1,3,5])&set([1,3,5]))==3
checks[96]=[k for k in range(1,7) if (k-1)%2==0 and (k-1)%3==1]==[5]
checks[97]=stats('1 . 3 0')==stats('1 3 . 0')==(4,2,1)
checks[98]=stats('3 . 0 1')==(4,2,1)
checks[100]=valid_options(100,lambda s:(es:=events(s))[0]['pitch']==4 and es[-1]['pitch']==1 and es[0]['duration']==es[-1]['duration']==2 and es[1]['pitch']<es[2]['pitch'] and es[1]['duration']==es[2]['duration']==1)
assert all(checks.values()),checks
print(json.dumps({'passed':len(checks),'question_numbers':list(checks)},ensure_ascii=False))

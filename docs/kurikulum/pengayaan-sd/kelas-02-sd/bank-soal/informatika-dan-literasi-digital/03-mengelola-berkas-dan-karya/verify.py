"""Finite checks of selected explicitly stated file operations, not a review of every sentence."""
from itertools import combinations,product
from collections import deque
checks=[]
def ck(n,ok):
 assert ok,n
 checks.append(n)
folders={'K':False};folders['L']=folders['K'];folders['L']=True;folders['M']=folders.pop('K')
ck(61,folders=={'L':True,'M':False})
# Renaming may only use an unoccupied destination. Preserve both contents.
start=(('A','kapal'),('B','kebun'));goal=(('A','kebun'),('B','kapal'));queue=deque([(start,0)]);seen={start}
while queue:
 s,cost=queue.popleft()
 if s==goal:break
 d=dict(s)
 for old in d:
  for new in set('ABC')-set(d):
   nd=d.copy();nd[new]=nd.pop(old);n=tuple(sorted(nd.items()))
   if n not in seen:seen.add(n);queue.append((n,cost+1))
ck(62,cost==3)
stored=2;working=stored;working=3;B=working;ck(63,(stored,B)==(2,3))
saved='pagi';nita=saved;oki=saved;nita='siang';saved=nita;oki='malam';saved=oki;ck(64,saved=='malam')
contents={'P':set('AB'),'Q':set('BC'),'R':set('AC')};valid=[]
for count in range(1,4):
 for keep in combinations(contents,count):
  if all(set.union(set(),*(contents[k]for k in keep if k!=failed))==set('ABC')for failed in keep):valid.append(keep)
ck(67,valid==[('P','Q','R')])
D={'A':'x','B':'x','C':'y'}
ck(68,[k for k in D if set(v for kk,v in D.items()if kk!=k)==set(D.values())]==['A','B'])
A,B=2,1;B+=1;A-=1;B+=1;ck(69,(A,B)==(1,3))
A='awal';B=A;C=B;B='revisi';ck(74,(A,B,C)==('awal','revisi','awal'))
# All choices in the inverse-operation question.
possible={'copy':(2,3),'move':(1,3),'rename':(2,2),'delete':(2,1)}
ck(77,[name for name,counts in possible.items()if counts[0]==2 and sum(counts)==5]==['copy'])
ck(80,[v for v in'ABC'if sum([v=='A',v=='B',v!='A'])==2]==['B'])
meta={'P':('foto',1),'Q':('foto',2),'R':('cerita',1),'S':('cerita',2)}
ck(82,[k for k,(kind,v)in meta.items()if sum([kind=='foto',v==1])==1]==['Q','R'])
files={}
for name,value in [('peta','X'),('peta','Y'),('peta-baru','Z')]:files[name]=value
ck(84,files=={'peta':'Y','peta-baru':'Z'})
seqs=[s for s in product('CM',repeat=3)if 1+s.count('C')==3]
ck(88,len(seqs)==3 and all(s.count('C')==2 and s.count('M')==1 for s in seqs))
rights={'P':{'open'},'Q':{'open','edit'},'R':{'open','copy'}}
ck(90,[k for k,v in rights.items()if {'copy','edit'}<=v]==[] and 'copy'in rights['R']and'edit'not in rights['R'])
files=[(kind,v)for kind,v in product(['foto','cerita'],range(1,4))]
ck(91,len([(kind,v)for kind,v in files if kind=='foto'or v==3])==4)
source={'cerita':'revisi'};dest={'cerita':'awal'}
if 'cerita'not in dest:dest['cerita']=source.pop('cerita')
ck(94,source=={'cerita':'revisi'}and dest=={'cerita':'awal'})
properties={'A':(True,True),'B':(True,False),'C':(False,True),'D':(False,False)}
ck(98,[k for k,v in properties.items()if any(v)]==['A','B','C']and[k for k,v in properties.items()if all(v)]==['A'])
folders={'P':set('AB'),'Q':set('BC'),'R':set('C')}
ck(100,[ss for ss in combinations(folders,2)if set.union(*(folders[k]for k in ss))==set('ABC')]==[('P','Q'),('P','R')])
print(f'{len(checks)} finite aspects passed: '+','.join(map(str,checks)))

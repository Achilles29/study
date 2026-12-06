from collections import deque
from functools import lru_cache
from itertools import product
models={
'A':(4,4,{'B2','C3'},'A1','D4','A4',100),
'B':(5,4,{'C2','C3'},'A1','E4','E1',50),
'C':(5,4,{'C2','C3','C4'},'A3','E3','A4',100),
'D':(5,5,{'C1','C2','C3','C4'},'A1','E1','B4',25),
}
def xy(p):return ord(p[0])-65,int(p[1:])-1
def label(x,y):return chr(x+65)+str(y+1)
def paths(k,start=None,end=None,opened=(),closed=()):
 w,h,ban,m,t,p,unit=models[k]
 start=start or m;end=end or t;ban=(ban-set(opened))|set(closed)
 coords={label(x,y)for x,y in product(range(w),range(h))}-ban
 if start not in coords or end not in coords:return None,[]
 def adj(v):
  x,y=xy(v)
  return [label(x+dx,y+dy)for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]if label(x+dx,y+dy)in coords]
 dist={start:0};q=deque([start])
 while q:
  v=q.popleft()
  for n in adj(v):
   if n not in dist:dist[n]=dist[v]+1;q.append(n)
 if end not in dist:return None,[]
 @lru_cache(None)
 def allp(v):
  if v==start:return [(start,)]
  return [p+(v,)for n in adj(v)if dist.get(n,-1)==dist[v]-1 for p in allp(n)]
 return dist[end],allp(end)
def turns(p):
 ds=[(xy(b)[0]-xy(a)[0],xy(b)[1]-xy(a)[1])for a,b in zip(p,p[1:])]
 return sum(a!=b for a,b in zip(ds,ds[1:]))
def describe(k,**kw):
 d,p=paths(k,**kw);print(k,kw,d,len(p),min(map(turns,p),default=None),p[:2])
if __name__=='__main__':
 for k in models:
  describe(k)
 # A
 for c in ['D2','B4','A3','C2','B1']:describe('A',closed=(c,))
 describe('A',opened=('B2',),closed=('B1',))
 d,p=paths('A');print('A via pos',len([x for x in p if 'A4'in x]),'via B3',len([x for x in p if 'B3'in x]),'turns',[(x,turns(x))for x in p])
 # B
 d,p=paths('B');print('B via P',len([x for x in p if 'E1'in x]),'via B4',len([x for x in p if 'B4'in x]),'via C1',len([x for x in p if 'C1'in x]))
 describe('B',opened=('C2',))
 for s,e in [('A1','B4'),('B4','E1'),('E1','E4'),('A1','E1'),('E1','B4'),('B4','E4')]:describe('B',start=s,end=e)
 # C
 d,p=paths('C');print('C via B2',len([x for x in p if 'B2'in x]),'via D2',len([x for x in p if 'D2'in x]),'both',len([x for x in p if 'B2'in x and 'D2'in x]))
 for o in ['C2','C3','C4']:describe('C',opened=(o,))
 describe('C',closed=('B1',));describe('C',start='A4',closed=('A2',))
 # D
 d,p=paths('D');print('D via P',len([x for x in p if 'B4'in x]),'via D3',len([x for x in p if 'D3'in x]))
 for o in ['C1','C2','C3','C4']:describe('D',opened=(o,))

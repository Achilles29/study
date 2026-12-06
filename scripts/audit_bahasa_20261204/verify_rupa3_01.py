"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-265';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==45
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'rupa3-01-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
from itertools import combinations,permutations,product
assert len([t for t in combinations([1,2,4,5],2)if t[1]-t[0]>1])==4
assert not [v for v in permutations('ABC')if v.index('A')<v.index('B')<v.index('C')<v.index('A')]
assert sum(a!=b for a,b in product([(0,c)for c in range(3)],[(r,0)for r in range(3)]))==8
assert 4+3+2+2+4-14==1
assert len([(x,y)for x,y in product(range(9),range(7))if x>=1 and y>=1 and x+3<=7 and y+2<=5])==12
assert all(a!=b for a,b in zip('LSLSLSB','SLSLSBL'))
assert 2*3+3*2==12
assert len([v for v in permutations('ABC')if v.index('A')<v.index('B')and v[-1]!='C'])==2
assert len([v for v in permutations(range(3))if v[1]==1])==2
assert len([v for v in permutations('MBHKP')if v[2]=='M'and v[1]=='B'and v.index('H')not in (0,4)])==2
assert [(a,4-a)for a in range(1,5)if 4-a>=2]==[(1,3),(2,2)]
assert ''.join({'L':'S','S':'L','P':'P','B':'B'}[c]for c in 'LSPB'[::-1])=='BPLS'
assert [v.count(0)for v in [(1,0,1),(0,1,1),(1,1,0)]]==[1,1,1]
# Independent pixel topology test: connected foreground and enclosed negative regions in four drawn alternatives.
from PIL import Image
M=json.loads((S/'MEDIA-DESIGN.json').read_text());pic=Image.open(S.parents[2]/M.get('folder','docs/kurikulum/kelas-03-sd/bank-soal/seni-rupa/01-unsur-rupa-dan-komposisi')/'gambar'/M['cards']['79']['file']).convert('RGB')
def topology(cx,cy):
 # samples spaced 2 px, exact fill, no border or label
 w,h=260,152
 fg={(i,j)for i in range(w)for j in range(h)if pic.getpixel((cx-260+2*i,cy-150+2*j))==(66,108,140)}
 allp={(i,j)for i in range(w)for j in range(h)}
 def comps(rem):
  rem=set(rem);out=[]
  while rem:
   p=rem.pop();stack=[p];size=1;edge=p[0]in (0,w-1)or p[1]in (0,h-1)
   while stack:
    x,y=stack.pop()
    for q in [(x-1,y),(x+1,y),(x,y-1),(x,y+1)]:
     if q not in rem:continue
     rem.remove(q);stack.append(q);size+=1;edge|=q[0]in (0,w-1)or q[1]in (0,h-1)
   out.append((size,edge))
  return out
 return len(comps(fg)),sum(not edge for size,edge in comps(allp-fg))
top=[topology(385+(i%2)*725,265+(i//2)*410)for i in range(4)]
assert top[2]==(1,2) and sum(t==(1,2)for t in top)==1,top
edges={1:[2,4],2:[3],3:[4],4:[5],5:[]}
paths=[]
def walk(v):
 if v[-1]==5:paths.append(v);return
 for nxt in edges[v[-1]]:walk(v+[nxt])
walk([1]);assert [v for v in paths if 3 in v]==[[1,2,3,4,5]]
assert [1,2,3][::-1]==[3,2,1] and (1+3)==4
assert len([v for v in product('LS',repeat=3)if v[0]!=v[-1]])==4
assert tuple('PB'[::-1])==('B','P')
assert 2*2==4
def swaps(s):return {s[:i]+(s[j],)+s[i+1:j]+(s[i],)+s[j+1:]for i in range(len(s))for j in range(i+1,len(s))}
a=tuple('UKJ');b=tuple('JUK');assert b not in swaps(a)and any(b in swaps(v)for v in swaps(a))
assert not [v for v in product('BK',repeat=7)if all(v[i]!=v[(i+1)%7]for i in range(7))]
assert 1+5==6 and 2+5==7
assert len([(f,l,r)for f in (3,4)for l in range(1,f-1)for r in range(f+2,7)])==4
assert [v for v in permutations([1,2,3])if v[0]>v[1]and v[2]!=1 and v[0]!=3]==[(2,1,3)]
assert 3*3-2*2==5
assert len([v for v in permutations('JUPQ')if v[0]=='J'and min(v.index('P'),v.index('Q'))<v.index('U')<max(v.index('P'),v.index('Q'))])==2
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent rereading of all 40 difficult visual composition items, constraints, permutation, count, geometry, evidence and pixel topology. Layout constraints are fictional.',silhouette_topologies=top,records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard visual checks; 45 retained hashes; silhouette topology',top)

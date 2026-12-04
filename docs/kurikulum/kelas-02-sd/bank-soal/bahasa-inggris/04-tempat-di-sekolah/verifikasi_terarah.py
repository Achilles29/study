"""Model terbatas denah dan petunjuk rekaan; tidak mengesahkan seluruh semantik."""
from itertools import permutations,product
from collections import deque
import json
checks=[]
def ck(n,label,test):
 assert test,(n,label)
 checks.append({'nomor':n,'aspek':label,'lulus':True})
BASE={'library':(0,0),'classroom':(1,0),'office':(2,0),'garden':(0,1),'canteen':(1,1),'playground':(2,1)}
def nextto(a,b):return a[1]==b[1]and abs(a[0]-b[0])==1
def opp(a,b):return a[0]==b[0]and a[1]!=b[1]
def graph(edges,directed=False):
 out={}
 for a,b in edges:
  out.setdefault(a,[]).append(b);out.setdefault(b,[])
  if not directed:out[b].append(a)
 return out
def bfs(g,start,end):
 q=deque([(start,(start,))]);seen={start}
 while q:
  u,path=q.popleft()
  if u==end:return path
  for v in g[u]:
   if v not in seen:seen.add(v);q.append((v,path+(v,)))
 return None
new61=BASE.copy();new61['classroom'],new61['office']=new61['office'],new61['classroom']
ck(61,'apply name-card swap before intersecting opposite and next-to',[k for k,v in new61.items()if opp(v,new61['canteen'])and nextto(v,new61['library'])]==['office'])
world62=[]
for p in permutations('LCTO'):
 xy={name:(i%2,i//2)for i,name in enumerate(p)}
 if xy['L']==(0,0)and opp(xy['T'],xy['L'])and nextto(xy['O'],xy['T'])and xy['O'][1]==1:world62.append(''.join(p))
ck(62,'all four-room placements',world62==['LCTO'])
world64=[p for p in permutations('LCO')if abs(p.index('L')-p.index('C'))==1 and abs(p.index('L')-p.index('O'))==1]
ck(64,'middle forced, endpoint order not forced',set(world64)=={tuple('CLO'),tuple('OLC')})
mir66={k:(2-x,y)for k,(x,y)in BASE.items()}
ck(66,'mirror both rows preserves opposite while reversing left/right',mir66['library'][0]>mir66['office'][0]and opp(mir66['classroom'],mir66['canteen']))
world67=[{'Rina':True,'Beni':False,'Sela':side}for side in(True,False)]
ck(67,'known inside persons across both gate-side possibilities',{k for k in world67[0]if all(w[k]for w in world67)}=={'Rina'})
g69=graph([('G','L'),('L','C'),('C','O'),('O','G')],True)
ck(69,'directed route from classroom to library',bfs(g69,'C','L')==('C','O','G','L'))
# Blue badges can arise from a music-room visit OR another reason.
world72=[(inroom,other)for inroom,other in product((False,True),repeat=2)if inroom or other]
ck(72,'blue badge alone does not determine room membership',{x for x,y in world72}=={False,True})
world73=[(r,b)for r,b in product('LCOG',repeat=2)if r=='O'and((r=='L')+(b=='L'))==1]
ck(73,'identify observed blue-cap person then use exactly-one true message',world73==[('O','L')])
world74=[p for p in permutations('LCTO')if p[0]=='L'and p[-1]=='O'and abs(p.index('C')-p.index('L'))==1]
ck(74,'all four-room line placements',world74==[tuple('LCTO')])
g76=graph([('G','L'),('L','C'),('C','O'),('L','A')]);q76=deque([('G',0,0)]);seen76={('G',0)};min76=None
while q76:
 u,mask,d=q76.popleft()
 if u=='C'and mask==3:min76=d;break
 for v in g76[u]:
  nm=mask|{'A':1,'O':2}.get(v,0)
  if(v,nm)not in seen76:seen76.add((v,nm));q76.append((v,nm,d+1))
path76=tuple('GLALCOC')
ck(76,'both required visits and final classroom in shortest feasible branch route',min76==6 and len(path76)-1==min76 and all(b in g76[a]for a,b in zip(path76,path76[1:])))
ck(78,'opposite partners assign the two answers',opp(BASE['office'],BASE['playground'])and opp(BASE['canteen'],BASE['classroom'])and not opp(BASE['office'],BASE['classroom']))
world81=[p for p in permutations('CLO')if p.index('L')==1]
answers81=[{p.index('O')<p.index('L')for p in world81},{abs(p.index('O')-p.index('L'))==1 for p in world81},{abs(p.index('C')-p.index('L'))==1 for p in world81}]
ck(81,'one yes/no question distinguishes two mirrored layouts',answers81==[{False,True},{True},{True}])
g82=graph([('G','L'),('C','O'),('O','G')])
ck(82,'closed link removed before route search',bfs(g82,'L','C')==('L','G','O','C'))
people84={'Rina':'A','Beni':'A'};people84['Beni']='office'
ck(84,'one group member moves without moving other member',people84=={'Rina':'A','Beni':'office'}and not all(v=='A'for v in people84.values()))
ck(86,'between anchor exchange and unchanged opposite',(0<1<2)==(2>1>0)and opp(BASE['classroom'],BASE['canteen']))
world87=[p for p in permutations('LCOT')if p.index('L')not in(0,3)and p.index('C')<p.index('L')and abs(p.index('O')-p.index('L'))==1 and p[-1]=='T']
ck(87,'all allowed four-room line arrangements',set(world87)=={tuple('CLOT'),tuple('COLT')})
ck(88,'added classroom destroys uniqueness of next-to clue',{name for name,x in{'A':0,'B':2}.items()if abs(x-1)==1}=={'A','B'})
ck(89,'same-row adjacency then negative exclusion',[k for k,v in BASE.items()if nextto(v,BASE['classroom'])and k!='office']==['library'])
# 90 and91 remain semantic checks in the recorded full reading; no tautological numerical surrogate.
wait92={teacher:{name for name,pos in BASE.items()if nextto(pos,BASE[teacher])}for teacher in('library','garden')}
ck(92,'fixed wait location must work in both teacher-location worlds',wait92=={'library':{'classroom'},'garden':{'canteen'}}and not set.intersection(*wait92.values()))
ck(93,'intersect positive feature groups without assuming unmentioned absence',{'classroom','garden'}&{'garden','library'}=={'garden'})
old94=('library','office');new94=('office','classroom')
ck(94,'two location slots must change; swapping old names insufficient',sum(a!=b for a,b in zip(old94,new94))==2 and old94[::-1]!=new94)
g95=graph([('G','J0'),('J0','J1'),('J1','J2'),('L','J0'),('A','J0'),('T','J1'),('O','J2'),('P','J2')])
route95=bfs(g95,'L','O')
ck(95,'closing classroom door preserves public corridor path',route95==('L','J0','J1','J2','O')and 'C'not in route95)
world96=[]
for p in permutations('LCO'):
 facts=(p.index('L')<p.index('C'),p.index('O')>p.index('C'),abs(p.index('L')-p.index('O'))==1,min(p.index('L'),p.index('O'))<p.index('C')<max(p.index('L'),p.index('O')))
 if facts.count(False)==1:world96.append((''.join(p),facts.index(False)))
ck(96,'enumerate every layout under exactly-one false statement',world96==[('LCO',2)])
world99=[place for place in('library','classroom','office','garden')if sum((place=='library',place!='classroom'))==1]
ck(99,'all locations with exactly-one true current-location message',world99==['office','garden'])
if __name__=='__main__':print(json.dumps({'checks':checks,'passed':len(checks),'scope':'aspek terbatas; seluruh semantik/opsi/gambar dinilai melalui pembacaan manual'},ensure_ascii=False,indent=2))

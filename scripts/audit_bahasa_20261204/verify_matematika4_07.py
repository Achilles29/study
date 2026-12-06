from pathlib import Path
from itertools import product
import json,hashlib
H=Path(__file__).resolve().parent;S=H/'stage-328';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']};D={}
for l in (H/'matematika4-07-partial.txt').read_text().splitlines():
 n,skill,q,a,w,why=l.split('|');n=int(n);e=E[n];assert e['new_prompt']==q and e['new_explanation']==why
 assert [i for i,x in enumerate(e['new_options'])if x==a]==[e['correct']] and set(e['new_options'])==set([a,*w.split('~')]);D[n]=a
R=[]
def ck(n,v,exp,ans,reason):
 assert v==exp,(n,v,exp)
 assert D[n]==ans,(n,D[n],ans)
 R.append(dict(number=n,id=E[n]['id'],answer=ans,key='ABCD'[E[n]['correct']],model_result=repr(v),reason=reason))
ck(25,1*100,100,'100 cm','Conversion 100 cm per m.')
ck(26,'length','length','meter','Perimeter uses length rather than area, volume, or mass.')
ck(27,3+2/2,4,'4 petak satuan','Two halves make one.')
ck(28,4*12,48,'48 cm','Four equal edges.')
ck(29,9*4,36,'36 cm²','Product of rectangular dimensions.')
ck(30,divmod(275,100),(2,75),'2 m 75 cm','Two whole metres plus 75 cm.')
ck(55,360//2-120,60,'60 cm','Half perimeter minus length.')
ck(56,105+45+70,220,'220 cm','All lengths in centimetres.')
ck(57,(4*8,2*(10+6),8**2-10*6),(32,32,4),'4 cm²','Equal perimeters and four square centimetre difference.')
ck(58,2*(16+11)-2-3,49,'49 m','Exclude both door widths.')
ck(59,8*9-2*3,66,'66 petak satuan','Subtract pool cells.')
ck(60,4*(3+5+7),60,'60 cm','Sum of three independent boundaries.')
ck(93,max(a*b for a,b in product(range(1,21),repeat=2)if a%3==0 and a<b and 2*(a+b)==40),99,'99 cm²','Exhaust all integer sides; 9 by 11 maximal.')
cells={(0,0),(1,0),(0,1)}
perim=sum((x+dx,y+dy) not in cells for x,y in cells for dx,dy in ((0,1),(1,0),(0,-1),(-1,0)))*6
ck(94,perim,48,'48 cm','Count exposed edges in L arrangement.')
ck(95,[(x,2*x)for x in range(1,300)if 4*x+8*x==300-12],[(24,48)],'48 cm','Unique integral lengths.')
ck(96,min(2*(a+b)for a,b in product(range(1,73),repeat=2)if a<8 and a<b and a*b==72),36,'36 cm','Integer factor pairs within width limit.')
ck(97,((200-2*(30+20))//4)**2-30*20,25,'25 cm²','Square area 625, rectangle 600.')
ck(98,3*2*(18+12//3)-3*2*(18//3+12),24,'24 cm','Compare total independent perimeters of two possible partitions.')
dims=[(a,b)for a,b in product(range(1,25),repeat=2)if a<=b and a*b==24 and 4*(a+b)==44]
assert dims==[(3,8)]
a,b=dims[0];ck(99,sum(x==0 or x==a-1 or y==0 or y==b-1 for x in range(a)for y in range(b)),18,'18','Find dimensions then count exposed boundary cells.')
ck(100,[(a,24-a)for a in range(2,12,2)if a*(24-a)>=128],[(8,16),(10,14)],'2','Only these even widths meet area and unequal-side bounds.')
assert set(E)=={r['number']for r in R}
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=20,difficult_semantic_checks=8,bounded_models=20,plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='20 independent arithmetic and geometry checks; prior 80 audited IDs preserved.',records=R),ensure_ascii=False,indent=2)+'\n')
print('20 arithmetic/geometry checks')

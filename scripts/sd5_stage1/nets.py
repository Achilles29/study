"""Original code-drawn cube nets, with explicit folding frames."""
from common import *
from PIL import Image,ImageDraw,ImageFont
def norm(points):
 x=min(a for a,b in points);y=min(b for a,b in points)
 return tuple(sorted((a-x,b-y)for a,b in points))
def canon(points):
 variants=[]
 for reflect in [-1,1]:
  p={(x*reflect,y)for x,y in points}
  for _ in range(4):variants.append(norm(p));p={(-y,x)for x,y in p}
 return min(variants)
def fold(points):
 points=set(points);start=min(points);frames={start:((1,0,0),(0,1,0),(0,0,1))};todo=[start]
 neg=lambda v:tuple(-a for a in v)
 for x,y in todo:
  r,u,n=frames[x,y]
  for dx,dy,frame in [(1,0,(neg(n),u,r)),(-1,0,(n,u,neg(r))),(0,1,(r,neg(n),u)),(0,-1,(r,n,neg(u)))]:
   p=x+dx,y+dy
   if p not in points:continue
   if p in frames:
    if frames[p]!=frame:return None
   else:frames[p]=frame;todo.append(p)
 if len(frames)!=6 or len({v[2]for v in frames.values()})!=6:return None
 return frames
def nets():
 polys={((0,0),)}
 for n in range(2,7):
  polys={canon(set(p)|{(x+dx,y+dy)})for p in polys for x,y in p for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]if(x+dx,y+dy)not in p}
 valid=sorted(p for p in polys if fold(p));assert len(valid)==11
 return valid[:5]
def enrich(m):
 # Replace ten numerical items with ten spatial questions, retaining level counts.
 m.items=[it for it in m.items if it['source']['skill']not in['membentangkan balok','terowongan tegak']]
 font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',28)
 folder=HERE/'images';folder.mkdir(exist_ok=True)
 for j,points in enumerate(nets()):
  labels=[(i+j)%6+1 for i in range(6)];frames=fold(points);mapping={labels[i]:frames[p][2]for i,p in enumerate(points)}
  opposite={a:next(b for b in mapping if mapping[b]==tuple(-x for x in mapping[a]))for a in labels}
  w=max(540,(max(x for x,y in points)+1)*100+100);h=(max(y for x,y in points)+1)*100+140
  im=Image.new('RGB',(w,h),'white');d=ImageDraw.Draw(im)
  d.text((24,20),'Jaring-jaring kubus',font=font,fill='#12324c')
  for (x,y),label in zip(points,labels):
   px,py=50+x*100,90+(max(b for a,b in points)-y)*100
   d.rectangle((px,py,px+100,py+100),fill='#e7f0fa',outline='#244a68',width=3)
   d.text((px+40,py+32),str(label),font=font,fill='#17374f')
  name=f'jaring-{j+1}.png';im.save(folder/name)
  for level,targets in [('sedang',[1]),('sulit',[1,2])]:
   v=sum(opposite[t]for t in targets)
   prompt=(f'Jaring-jaring pada gambar dilipat menjadi kubus. Sisi manakah yang berhadapan dengan sisi 1?'if len(targets)==1 else 'Jaring-jaring ini dirakit menjadi kubus. Jumlahkan nomor sisi yang berhadapan dengan sisi 1 dan nomor sisi yang berhadapan dengan sisi 2. Berapa hasilnya?')
   prompt+='\n[GAMBAR: '+name+']'
   why='Sesudah dilipat, pasangan sisi berhadapan adalah '+', '.join(f'{a}–{b}'for a,b in sorted(opposite.items())if a<b)+'. '
   why+=f'Sisi berhadapan dengan 1 bernomor {opposite[1]}.'if len(targets)==1 else f'Yang dijumlahkan {opposite[1]} dan {opposite[2]}, sehingga hasilnya {v}.'
   m.number(level,'jaring-jaring dan sisi berhadapan',prompt,v,why,f'net_answer({list(points)},{labels},{targets})',offsets=(1,2,-1))
   m.items[-1]['new_images']={name:str(folder/name)}
   m.items[-1]['source']['authoring_file']='scripts/sd5_stage1/nets.py'
 return m

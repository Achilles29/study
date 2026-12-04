from pathlib import Path
import json,math,hashlib
from collections import deque
from PIL import Image,ImageDraw,ImageFont
from package import ROOT
OUT=Path('/tmp/sd4-bank-diagrams');OUT.mkdir(exist_ok=True);FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';F=lambda n:ImageFont.truetype(FONT,n)
def national_map():
 data=json.loads(Path('/tmp/sd4-natural-earth-countries.geojson').read_text());wanted={'Indonesia','Malaysia','Brunei','East Timor','Papua New Guinea','Australia','Philippines','Singapore'};features=[f for f in data['features']if f['properties']['ADMIN']in wanted]
 subset={'type':'FeatureCollection','source':'Natural Earth 1:110m countries, public domain','features':features};src=ROOT/'scripts/sd4_bank/indonesia-map-source.geojson';src.write_text(json.dumps(subset,ensure_ascii=False,separators=(',',':'))+'\n')
 im=Image.new('RGB',(1400,650),'#e8f4fa');d=ImageDraw.Draw(im);d.text((35,22),'Pulau utama pada wilayah Indonesia',font=F(34),fill='#173250')
 def xy(lon,lat):return(45+(lon-94)/49*1305,105+(7-lat)/20*425)
 for f in features:
  g=f['geometry'];polys=g['coordinates']if g['type']=='MultiPolygon'else[g['coordinates']]
  for rings in polys:
   d.polygon([xy(*pt)for pt in rings[0]],fill='#438ea7'if f['properties']['ADMIN']=='Indonesia'else'#c8cbd0',outline='#496a7a')
 d.rectangle((0,0,1400,95),fill='#e8f4fa');d.rectangle((0,535,1400,650),fill='#e8f4fa');d.text((35,22),'Pulau utama pada wilayah Indonesia',font=F(34),fill='#173250')
 for name,lon,lat in [('Sumatra',101,-.3),('Jawa',110,-7.8),('Kalimantan',114,.1),('Sulawesi',122.2,-2.3),('Papua',137,-4),('Laut Jawa',112,-5.2)]:
  d.text(xy(lon,lat),name,font=F(25),anchor='mm',fill='#173250',stroke_width=3,stroke_fill='#f4f9fc')
 d.line((1300,170,1300,105),fill='#173250',width=5);d.polygon([(1300,95),(1288,115),(1312,115)],fill='#173250');d.text((1300,75),'U',font=F(25),anchor='mm',fill='#173250')
 for x,col,text in[(35,'#438ea7','Biru tua: daratan wilayah Indonesia'),(550,'#c8cbd0','Abu-abu: daratan negara lain')]:d.rectangle((x,556,x+24,580),fill=col,outline='#496a7a');d.text((x+35,554),text,font=F(21),fill='#173250')
 d.text((35,600),'Ikhtisar untuk belajar; sumber geometri: Natural Earth 1:110m (domain publik).',font=F(20),fill='#405c70');p=OUT/'peta-pulau-indonesia.png';im.save(p);return p

def code(pt):return chr(65+pt[0])+str(pt[1]+1)
def graph(cols,rows,blocked):
 nodes={(x,y)for x in range(cols)for y in range(rows)}-set(blocked)
 return{p:sorted(q for q in[(p[0]+1,p[1]),(p[0]-1,p[1]),(p[0],p[1]+1),(p[0],p[1]-1)]if q in nodes)for p in nodes}
def search(g,start,end):
 dist={start:0};counts={start:1};parent={};queue=deque([start])
 while queue:
  p=queue.popleft()
  for q in g[p]:
   if q not in dist:dist[q]=dist[p]+1;counts[q]=counts[p];parent[q]=p;queue.append(q)
   elif dist[q]==dist[p]+1:counts[q]+=counts[p]
 assert end in dist
 path=[end]
 while path[-1]!=start:path.append(parent[path[-1]])
 return dist[end],counts[end],path[::-1]
def manhattan(a,b):
 p=a;out=[p]
 while p[0]!=b[0]:p=(p[0]+(1 if b[0]>p[0]else -1),p[1]);out.append(p)
 while p[1]!=b[1]:p=(p[0],p[1]+(1 if b[1]>p[1]else -1));out.append(p)
 return out

def draw_local(label,cols,rows,blocked,start,end,post,unit):
 cell=90;width=max(680,cols*cell+170);height=rows*cell+185;im=Image.new('RGB',(width,height),'#f4f8fd');d=ImageDraw.Draw(im);d.text((25,18),'Peta rekaan '+label,font=F(27),fill='#173250');xy=lambda p:(80+p[0]*cell,100+p[1]*cell)
 for x in range(cols):d.text((xy((x,0))[0],63),chr(65+x),anchor='mm',font=F(22),fill='#173250')
 for y in range(rows):d.text((35,xy((0,y))[1]),str(y+1),anchor='mm',font=F(22),fill='#173250')
 for y in range(rows):
  for x in range(cols):
   a=(x,y)
   for b in[(x+1,y),(x,y+1)]:
    if b[0]<cols and b[1]<rows:d.line((*xy(a),*xy(b)),fill='#a8bac9',width=5)
 for y in range(rows):
  for x in range(cols):
   pt=(x,y);cx,cy=xy(pt)
   if pt in blocked:
    d.line((cx-13,cy-13,cx+13,cy+13),fill='#b74c54',width=6);d.line((cx-13,cy+13,cx+13,cy-13),fill='#b74c54',width=6)
   else:d.ellipse((cx-6,cy-6,cx+6,cy+6),fill='#52758f')
 for p,t,col in[(start,'M','#347c49'),(end,'T','#2866a0'),(post,'P','#9c6a27')]:
  cx,cy=xy(p);d.ellipse((cx-17,cy-17,cx+17,cy+17),fill=col);d.text((cx,cy),t,font=F(20),anchor='mm',fill='white')
 d.line((width-75,145,width-75,90),fill='#173250',width=4);d.polygon([(width-75,80),(width-85,100),(width-65,100)],fill='#173250');d.text((width-75,61),'U',anchor='mm',font=F(22),fill='#173250')
 y=height-105;d.text((25,y),f'M: mulai   T: tujuan   P: pos   X: tidak dapat dilalui',font=F(18),fill='#173250');d.text((25,y+32),f'Tiap ruas bersebelahan = {unit} m; perjalanan hanya mengikuti garis.',font=F(18),fill='#173250');d.text((25,y+64),'Arah utara ke atas. Peta rekaan untuk latihan, bukan rute nyata.',font=F(17),fill='#52687a');p=OUT/('peta-jalan-'+label.lower()+'.png');im.save(p);return p

def hard_maps():
 specs=[('A',4,4,{(1,1),(2,2)},(0,0),(3,3),(0,3),100),('B',5,4,{(2,1),(2,2)},(0,0),(4,3),(4,0),50),('C',5,4,{(2,1),(2,2),(2,3)},(0,2),(4,2),(0,3),100),('D',5,5,{(2,0),(2,1),(2,2),(2,3)},(0,0),(4,0),(1,3),25)];out=[];evidence=[]
 def add(prefix,question,answer,wrong,why,img,label):
  assert len(set(map(str,[answer,*wrong])))==4
  out.append({'difficulty':'sulit','prompt':'[GAMBAR: '+img.name+']\n'+prefix+'\n\n'+question,'answer':str(answer),'wrong':list(map(str,wrong)),'explanation':why,'new_images':{img.name:img},'source':{'kind':'baru','design':'peta-'+label,'verification':'BFS jarak minimum, jumlah lintasan terpendek dan saksi jalur; data peta rekaan eksplisit.'}})
 def wrongnums(n):return[n+1,n+2,n+4]
 for label,cols,rows,blocked,start,end,post,unit in specs:
  g=graph(cols,rows,blocked);dist,count,path=search(g,start,end);pdist=search(g,start,post)[0]+search(g,post,end)[0];img=draw_local(label,cols,rows,blocked,start,end,post,unit);prefix=f'Peta rekaan jaringan jalan menunjukkan M di {code(start)}, T di {code(end)}, dan pos P di {code(post)}. Titik bertanda X tidak boleh dilewati. Perjalanan hanya melalui ruas mendatar atau tegak antartitik bersebelahan, tanpa memotong diagonal. Setiap ruas panjangnya {unit} meter.'
  route=lambda path:' → '.join(map(code,path))
  add(prefix,'Berapa panjang perjalanan terpendek dari M ke T tanpa harus singgah di P?',f'{dist*unit} m',[f'{n*unit} m'for n in wrongnums(dist)],f'Jalur sah terpendek melalui {dist} ruas, misalnya {route(path)}. Panjang {dist}×{unit}={dist*unit} m.',img,label)
  count_proof={'A':'Empat jalur terpendek ialah A1–B1–C1–D1–D2–D3–D4; A1–B1–C1–C2–D2–D3–D4; A1–A2–A3–A4–B4–C4–D4; serta A1–A2–A3–B3–B4–C4–D4. Masing-masing enam ruas.','B':'Jalur terpendek harus melintasi kolom C lewat C1 atau C4. Ada empat cara minimum lewat C1 dan empat lewat C4. Total 4+4=8.','C':'Semua jalur minimum melewati C1. Di sisi kiri ada tiga cara minimum mencapai B1 sebelum C1; di kanan ada tiga cara dari D1 menuju E3. Gabungannya 3×3=9.','D':'Semua jalur minimum melewati C5. Ada lima cara minimum dari A1 ke B5 dan lima cara dari D5 ke E1. Gabungannya 5×5=25.'}[label]
  count_wrong={'A':[2,8,20],'B':[4,16,35],'C':[1,3,18],'D':[5,10,50]}[label]
  add(prefix,'Ada berapa urutan perjalanan berbeda dari M ke T yang sama-sama terpendek? Dua urutan berbeda jika ada ruas atau titik yang dilewati berbeda.',count,count_wrong,count_proof,img,label)
  add(prefix,'Jika wajib singgah di P sebelum mencapai T, berapa panjang perjalanan minimum?',f'{pdist*unit} m',[f'{n*unit} m'for n in wrongnums(pdist)],f'Jarak minimum M ke P {search(g,start,post)[0]} ruas dan P ke T {search(g,post,end)[0]} ruas. Jumlah {pdist} ruas atau {pdist*unit} m.',img,label)
  neighbor=g[start][0];longer=[start,neighbor]+path;via=sorted(blocked)[0];invalid=manhattan(start,via)+manhattan(via,end)[1:];jump=path[:1]+path[2:];assert all(x in g and y in g[x]for x,y in zip(path,path[1:]));assert len(longer)>len(path)
  add(prefix,'Rencana mana merupakan perjalanan sah yang terpendek dari M ke T, tanpa kewajiban singgah di P?',route(path),[route(longer),route(invalid),route(jump)],f'Rencana benar memakai {dist} ruas dan menghindari X. Pilihan lain mengulang ruas sehingga lebih panjang, melalui titik tertutup, atau meloncat antartitik yang tidak bersebelahan.',img,label)
  opened=sorted(blocked)[0];newblocked=set(blocked)-{opened};newdist,newcount,newpath=search(graph(cols,rows,newblocked),start,end)
  add(prefix,f'Jika hanya X di {code(opened)} dibuka, sementara X lain tetap tertutup dan panjang ruas tidak berubah, berapa perjalanan terpendek M ke T sekarang?',f'{newdist*unit} m',[f'{n*unit} m'for n in wrongnums(newdist)],f'Peta diperiksa ulang setelah satu perubahan. Rute minimum kini {newdist} ruas, misalnya {route(newpath)}, sehingga {newdist*unit} m. Membuka satu titik tidak berarti semua X terbuka.',img,label)
  evidence.append({'map':label,'cols':cols,'rows':rows,'blocked':list(map(code,sorted(blocked))),'start':code(start),'target':code(end),'post':code(post),'unit_m':unit,'distance':dist,'shortest_paths':count,'witness':path,'via_post_distance':pdist,'opened':code(opened),'after_open_distance':newdist,'after_open_witness':newpath})
 return out,evidence
if __name__=='__main__':
 p=national_map();items,checks=hard_maps();print(p)
 for c in checks:print(c)

#!/usr/bin/env python3
"""Create an original Grade 1 English enrichment question bank for review/import."""
from __future__ import annotations
import csv, hashlib, json, re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs/kurikulum/kelas-01-sd/bank-soal/bahasa-inggris'
TOPICS=[
 ('01-sapaan-dan-perkenalan','Sapaan dan perkenalan lisan',1),
 ('02-benda-dan-warna-di-kelas','Benda serta warna di kelas',1),
 ('03-angka-dan-usia','Angka dan usia',1),
 ('04-keluarga-dan-teman','Keluarga dan teman',1),
 ('05-instruksi-dan-posisi','Instruksi kelas dan posisi benda',2),
 ('06-hewan-dan-benda-sekitar','Hewan serta benda sekitar',2),
 ('07-lagu-dan-cerita-bergambar','Lagu dan cerita bergambar',2),
 ('08-dialog-tentang-diri','Dialog singkat tentang diri',2),
]
CP='https://kurikulum.kemendikdasmen.go.id/file/1753929861_manage_file.pdf'
GUIDE='https://repositori.kemendikdasmen.go.id/33628/1/3.%20Final%20Panduan%20Mata%20Pelajaran%20Bahasa%20Inggris_12_09_2025_Revisi%203.pdf'
REG='https://pusatinformasi.rumahpendidikan.kemendikdasmen.go.id/hc/id/articles/55607998287001-Apa-itu-Program-Program-Pengembangan-Kompetensi-Guru-Sekolah-Dasar-Mengajar-Bahasa-Inggris-PKGSD-MBI'
MODULES='https://ditsd.kemendikdasmen.go.id/direktori/modul-dan-panduan'
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
COLORS={'red':'#e85d75','blue':'#2878b5','yellow':'#f2b705','green':'#38a169','purple':'#815ac0','orange':'#e17c24','pink':'#df6fa8','black':'#273746','white':'#f6f5ee','brown':'#8d5a3b'}
items=[]; seen=set(); image_hashes={}

def canvas(topic,n,title,subtitle=''):
 im=Image.new('RGB',(1000,590),'#fffdf7');d=ImageDraw.Draw(im)
 d.rounded_rectangle((15,15,985,575),radius=28,fill='#fffdf7',outline='#284b63',width=5)
 d.text((48,35),title,fill='#14364a',font=ImageFont.truetype(BOLD,33))
 if subtitle:d.text((50,83),subtitle,fill='#526777',font=ImageFont.truetype(FONT,22))
 return im,d

def icon(d,name,cx,cy,size=95,color=None):
 col=COLORS.get(color or 'blue','#2878b5'); ink='#183747'; s=size
 if name in ('book','notebook'):
  d.rounded_rectangle((cx-s*.58,cy-s*.63,cx+s*.58,cy+s*.62),radius=9,fill='#fff9e9',outline=ink,width=4)
  d.line((cx,cy-s*.58,cx,cy+s*.56),fill=col,width=7);d.line((cx-s*.43,cy-s*.26,cx-s*.1,cy-s*.26),fill=col,width=4)
 elif name=='pencil':
  d.polygon([(cx-s*.42,cy+s*.42),(cx+s*.35,cy-s*.46),(cx+s*.58,cy-s*.25),(cx-s*.2,cy+s*.6)],fill='#f2c14e',outline=ink)
  d.polygon([(cx-s*.42,cy+s*.42),(cx-s*.53,cy+s*.72),(cx-s*.2,cy+s*.6)],fill='#e6b38a',outline=ink)
  d.line((cx+s*.36,cy-s*.45,cx+s*.57,cy-s*.24),fill='#f07b68',width=7)
 elif name=='ruler':
  d.rounded_rectangle((cx-s*.65,cy-s*.19,cx+s*.65,cy+s*.2),radius=8,fill='#ffe08a',outline=ink,width=4)
  for k in range(6):
   x=cx-s*.48+k*s*.19;d.line((x,cy-s*.16,x,cy+(s*.03 if k%2 else s*.1)),fill=ink,width=2)
 elif name=='eraser': d.rounded_rectangle((cx-s*.48,cy-s*.28,cx+s*.48,cy+s*.28),radius=16,fill='#f2a1b3',outline=ink,width=4);d.line((cx,cy-s*.25,cx-s*.13,cy+s*.25),fill='#fff',width=5)
 elif name=='crayon':
  d.polygon([(cx-s*.42,cy+s*.28),(cx+s*.32,cy-s*.48),(cx+s*.52,cy-s*.28),(cx-s*.22,cy+s*.48)],fill=col,outline=ink);d.polygon([(cx-s*.42,cy+s*.28),(cx-s*.58,cy+s*.58),(cx-s*.22,cy+s*.48)],fill='#f3d3a5',outline=ink);d.line((cx-s*.12,cy+s*.03,cx+s*.15,cy-s*.25),fill='#fff',width=4)
 elif name=='door':
  d.rectangle((cx-s*.38,cy-s*.6,cx+s*.38,cy+s*.58),fill=col,outline=ink,width=4);d.ellipse((cx+s*.2,cy-s*.02,cx+s*.28,cy+s*.06),fill='#f5d76e',outline=ink,width=2)
 elif name=='board':
  d.rectangle((cx-s*.58,cy-s*.38,cx+s*.58,cy+s*.36),fill='#4b8063',outline=ink,width=5);d.line((cx-s*.45,cy-s*.17,cx+s*.32,cy-s*.17),fill='#fff',width=4);d.line((cx-s*.32,cy+s*.03,cx+s*.42,cy+s*.03),fill='#fff',width=4);d.line((cx-s*.4,cy+s*.36,cx-s*.45,cy+s*.62),fill=ink,width=5);d.line((cx+s*.4,cy+s*.36,cx+s*.45,cy+s*.62),fill=ink,width=5)
 elif name=='bag':
  d.rounded_rectangle((cx-s*.46,cy-s*.27,cx+s*.46,cy+s*.55),radius=20,fill=col,outline=ink,width=4);d.arc((cx-s*.28,cy-s*.62,cx+s*.28,cy+s*.02),180,360,fill=ink,width=5);d.rounded_rectangle((cx-s*.18,cy+s*.03,cx+s*.18,cy+s*.32),radius=8,fill='#fff3cf',outline=ink,width=3)
 elif name=='shelf':
  d.rectangle((cx-s*.48,cy-s*.35,cx+s*.48,cy-s*.22),fill='#b87b48',outline=ink,width=3);d.rectangle((cx-s*.48,cy+s*.12,cx+s*.48,cy+s*.25),fill='#b87b48',outline=ink,width=3);d.line((cx-s*.38,cy-s*.22,cx-s*.38,cy+s*.12),fill=ink,width=5);d.line((cx+s*.38,cy-s*.22,cx+s*.38,cy+s*.12),fill=ink,width=5)
 elif name in ('desk','table'):
  d.rectangle((cx-s*.55,cy-s*.08,cx+s*.55,cy+s*.1),fill='#b87b48',outline=ink,width=3)
  d.line((cx-s*.4,cy+s*.1,cx-s*.48,cy+s*.58),fill=ink,width=7);d.line((cx+s*.4,cy+s*.1,cx+s*.48,cy+s*.58),fill=ink,width=7)
 elif name=='chair':
  d.rectangle((cx-s*.42,cy-s*.45,cx+s*.36,cy-s*.06),fill=col,outline=ink,width=4);d.rectangle((cx-s*.42,cy-s*.02,cx+s*.45,cy+s*.15),fill='#b87b48',outline=ink,width=4);d.line((cx-s*.32,cy+s*.15,cx-s*.4,cy+s*.58),fill=ink,width=6);d.line((cx+s*.33,cy+s*.15,cx+s*.4,cy+s*.58),fill=ink,width=6)
 elif name=='apple':
  d.ellipse((cx-s*.38,cy-s*.22,cx+s*.38,cy+s*.43),fill=col,outline=ink,width=4);d.ellipse((cx-s*.08,cy-s*.37,cx+s*.2,cy-s*.09),fill='#58a55c',outline=ink,width=2);d.line((cx,cy-s*.18,cx+s*.05,cy-s*.45),fill='#694a35',width=5)
 elif name=='ball':
  d.ellipse((cx-s*.48,cy-s*.48,cx+s*.48,cy+s*.48),fill=col,outline=ink,width=4);d.arc((cx-s*.38,cy-s*.35,cx+s*.4,cy+s*.33),20,150,fill='#fff',width=4);d.arc((cx-s*.3,cy-s*.4,cx+s*.3,cy+s*.4),100,290,fill='#fff',width=4)
 elif name in ('cat','dog','rabbit','cow','duck','bird','fish','chicken','goat','butterfly'):
  # Friendly, unmistakable animal faces/silhouettes built from simple shapes.
  if name=='fish':
   d.ellipse((cx-s*.48,cy-s*.28,cx+s*.35,cy+s*.28),fill=col,outline=ink,width=4);d.polygon([(cx+s*.3,cy),(cx+s*.62,cy-s*.25),(cx+s*.62,cy+s*.25)],fill='#f6bd60',outline=ink);d.ellipse((cx-s*.28,cy-s*.08,cx-s*.19,cy+s*.01),fill=ink)
  elif name=='butterfly':
   d.ellipse((cx-s*.55,cy-s*.38,cx-s*.03,cy+s*.05),fill=col,outline=ink,width=3);d.ellipse((cx+s*.03,cy-s*.38,cx+s*.55,cy+s*.05),fill=col,outline=ink,width=3);d.ellipse((cx-s*.42,cy-s*.02,cx-s*.02,cy+s*.4),fill='#f2a1b3',outline=ink,width=3);d.ellipse((cx+s*.02,cy-s*.02,cx+s*.42,cy+s*.4),fill='#f2a1b3',outline=ink,width=3);d.line((cx,cy-s*.12,cx,cy+s*.45),fill=ink,width=6);d.arc((cx-s*.25,cy-s*.48,cx,cy-s*.1),180,300,fill=ink,width=3);d.arc((cx,cy-s*.48,cx+s*.25,cy-s*.1),240,360,fill=ink,width=3)
  elif name=='goat':
   d.polygon([(cx-s*.27,cy-s*.28),(cx-s*.4,cy-s*.65),(cx-s*.1,cy-s*.42)],fill='#d9b887',outline=ink);d.polygon([(cx+s*.27,cy-s*.28),(cx+s*.4,cy-s*.65),(cx+s*.1,cy-s*.42)],fill='#d9b887',outline=ink);d.ellipse((cx-s*.38,cy-s*.3,cx+s*.38,cy+s*.37),fill=col,outline=ink,width=4);d.polygon([(cx-s*.22,cy-s*.3),(cx-s*.14,cy-s*.66),(cx+s*.02,cy-s*.32)],fill='#f1d28a',outline=ink);d.polygon([(cx+s*.1,cy-s*.32),(cx+s*.28,cy-s*.66),(cx+s*.23,cy-s*.25)],fill='#f1d28a',outline=ink);d.ellipse((cx-s*.16,cy-s*.02,cx-s*.08,cy+s*.06),fill=ink);d.ellipse((cx+s*.08,cy-s*.02,cx+s*.16,cy+s*.06),fill=ink);d.polygon([(cx-s*.13,cy+s*.22),(cx+s*.13,cy+s*.22),(cx,cy+s*.55)],fill='#f2c9a5',outline=ink)
  elif name=='bird' or name=='duck' or name=='chicken':
   d.ellipse((cx-s*.42,cy-s*.25,cx+s*.34,cy+s*.34),fill=col,outline=ink,width=4);d.polygon([(cx+s*.25,cy-s*.02),(cx+s*.58,cy+s*.08),(cx+s*.27,cy+s*.15)],fill='#ef8354',outline=ink);d.ellipse((cx+s*.1,cy-s*.12,cx+s*.18,cy-s*.04),fill=ink)
   if name=='duck':
    d.ellipse((cx-s*.17,cy+s*.22,cx+s*.45,cy+s*.52),fill='#f2cf54',outline=ink,width=3);d.line((cx-s*.14,cy+s*.45,cx-s*.14,cy+s*.58),fill='#d68b32',width=4);d.line((cx+s*.18,cy+s*.45,cx+s*.18,cy+s*.58),fill='#d68b32',width=4)
   elif name=='chicken':
    d.ellipse((cx-s*.2,cy-s*.39,cx-s*.1,cy-s*.28),fill='#e85d75',outline=ink,width=2);d.ellipse((cx-s*.08,cy-s*.43,cx+s*.04,cy-s*.28),fill='#e85d75',outline=ink,width=2);d.ellipse((cx+s*.05,cy-s*.38,cx+s*.16,cy-s*.28),fill='#e85d75',outline=ink,width=2);d.line((cx-s*.12,cy+s*.28,cx-s*.12,cy+s*.48),fill='#d68b32',width=4);d.line((cx+s*.15,cy+s*.28,cx+s*.15,cy+s*.48),fill='#d68b32',width=4)
   else:
    d.ellipse((cx-s*.18,cy-s*.03,cx+s*.18,cy+s*.2),fill='#fff8e8',outline=ink,width=2);d.polygon([(cx-s*.37,cy+s*.02),(cx-s*.57,cy-s*.12),(cx-s*.45,cy+s*.19)],fill=col,outline=ink)
  elif name=='dog':
   d.ellipse((cx-s*.48,cy-s*.25,cx-s*.17,cy+s*.2),fill='#8d5a3b',outline=ink,width=3);d.ellipse((cx+s*.17,cy-s*.25,cx+s*.48,cy+s*.2),fill='#8d5a3b',outline=ink,width=3);d.ellipse((cx-s*.38,cy-s*.28,cx+s*.38,cy+s*.38),fill=col,outline=ink,width=4);d.ellipse((cx-s*.18,cy+s*.08,cx+s*.18,cy+s*.29),fill='#f2c9a5',outline=ink,width=2);d.ellipse((cx-s*.15,cy-s*.04,cx-s*.08,cy+s*.03),fill=ink);d.ellipse((cx+s*.08,cy-s*.04,cx+s*.15,cy+s*.03),fill=ink);d.ellipse((cx-s*.05,cy+s*.08,cx+s*.05,cy+s*.17),fill=ink)
  elif name=='cow':
   d.polygon([(cx-s*.28,cy-s*.25),(cx-s*.42,cy-s*.5),(cx-s*.15,cy-s*.38)],fill='#f2c9a5',outline=ink);d.polygon([(cx+s*.28,cy-s*.25),(cx+s*.42,cy-s*.5),(cx+s*.15,cy-s*.38)],fill='#f2c9a5',outline=ink);d.ellipse((cx-s*.4,cy-s*.28,cx+s*.4,cy+s*.4),fill=col,outline=ink,width=4);d.ellipse((cx-s*.3,cy-s*.1,cx-s*.08,cy+s*.1),fill='#273746');d.ellipse((cx+s*.12,cy+s*.04,cx+s*.34,cy+s*.25),fill='#273746');d.ellipse((cx-s*.16,cy-s*.04,cx-s*.09,cy+s*.03),fill=ink);d.ellipse((cx+s*.09,cy-s*.04,cx+s*.16,cy+s*.03),fill=ink);d.ellipse((cx-s*.13,cy+s*.19,cx+s*.13,cy+s*.34),fill='#f2c9a5',outline=ink,width=2)
  else:
   d.ellipse((cx-s*.4,cy-s*.28,cx+s*.4,cy+s*.38),fill=col,outline=ink,width=4)
   if name in ('cat','rabbit'):
    d.polygon([(cx-s*.32,cy-s*.14),(cx-s*.42,cy-s*.64),(cx-s*.05,cy-s*.34)],fill=col,outline=ink);d.polygon([(cx+s*.05,cy-s*.34),(cx+s*.4,cy-s*.64),(cx+s*.31,cy-s*.12)],fill=col,outline=ink)
   if name=='rabbit':d.ellipse((cx-s*.28,cy-s*.68,cx-s*.04,cy-s*.25),fill='#f4d6dc',outline=ink,width=2);d.ellipse((cx+s*.04,cy-s*.68,cx+s*.29,cy-s*.25),fill='#f4d6dc',outline=ink,width=2)
   d.ellipse((cx-s*.17,cy-s*.02,cx-s*.09,cy+s*.06),fill=ink);d.ellipse((cx+s*.09,cy-s*.02,cx+s*.17,cy+s*.06),fill=ink);d.ellipse((cx-s*.04,cy+s*.1,cx+s*.04,cy+s*.18),fill='#e5778e')
 elif name in ('mother','father','sister','brother','friend','child','girl','boy','teacher'):
  # Person pictogram: head, shirt, shoulders; clothes color encodes identity only.
  d.ellipse((cx-s*.23,cy-s*.55,cx+s*.23,cy-s*.09),fill='#f2c9a5',outline=ink,width=3);d.rounded_rectangle((cx-s*.42,cy-s*.04,cx+s*.42,cy+s*.42),radius=14,fill=col,outline=ink,width=3);d.line((cx-s*.25,cy+s*.4,cx-s*.3,cy+s*.62),fill=ink,width=5);d.line((cx+s*.25,cy+s*.4,cx+s*.3,cy+s*.62),fill=ink,width=5)
 elif name in ('sun','moon','star','flower','tree','house'):
  if name=='sun':
   d.ellipse((cx-s*.32,cy-s*.32,cx+s*.32,cy+s*.32),fill='#ffc857',outline=ink,width=3)
   for a in range(0,360,45):
    import math; x1=cx+math.cos(math.radians(a))*s*.4;y1=cy+math.sin(math.radians(a))*s*.4;x2=cx+math.cos(math.radians(a))*s*.58;y2=cy+math.sin(math.radians(a))*s*.58;d.line((x1,y1,x2,y2),fill='#ed9b27',width=5)
  elif name=='moon':d.ellipse((cx-s*.42,cy-s*.42,cx+s*.42,cy+s*.42),fill='#ffd166',outline=ink,width=3);d.ellipse((cx-s*.12,cy-s*.5,cx+s*.52,cy+s*.22),fill='#fffdf7')
  elif name=='star':
   import math; pts=[]
   for i in range(10):
    r=s*(.48 if i%2==0 else .23);a=-math.pi/2+i*math.pi/5;pts.append((cx+math.cos(a)*r,cy+math.sin(a)*r))
   d.polygon(pts,fill='#ffc857',outline=ink)
  elif name=='flower':
   for a in range(0,360,60):
    import math;x=cx+math.cos(math.radians(a))*s*.2;y=cy+math.sin(math.radians(a))*s*.2;d.ellipse((x-s*.18,y-s*.18,x+s*.18,y+s*.18),fill=col,outline=ink,width=2)
   d.ellipse((cx-s*.12,cy-s*.12,cx+s*.12,cy+s*.12),fill='#ffc857');d.line((cx,cy+s*.3,cx,cy+s*.6),fill='#44945d',width=6)
  elif name=='tree':d.rectangle((cx-s*.12,cy+s*.03,cx+s*.12,cy+s*.6),fill='#8d5a3b');d.ellipse((cx-s*.45,cy-s*.48,cx+s*.45,cy+s*.2),fill='#55a867',outline=ink,width=3)
  else:d.rectangle((cx-s*.4,cy-s*.06,cx+s*.4,cy+s*.52),fill='#f6bd60',outline=ink,width=3);d.polygon([(cx-s*.52,cy-s*.06),(cx,cy-s*.48),(cx+s*.52,cy-s*.06)],fill='#e76f51',outline=ink);d.rectangle((cx-s*.1,cy+s*.22,cx+s*.1,cy+s*.52),fill='#8d5a3b')
 elif name in ('plate','cup','wash','water','seed','bell','shoe'):
  if name=='plate':
   d.ellipse((cx-s*.5,cy-s*.32,cx+s*.5,cy+s*.32),fill='#fff',outline=ink,width=4);d.ellipse((cx-s*.32,cy-s*.19,cx+s*.32,cy+s*.19),outline=col,width=4)
  elif name=='cup':
   d.polygon([(cx-s*.35,cy-s*.28),(cx+s*.3,cy-s*.28),(cx+s*.22,cy+s*.38),(cx-s*.25,cy+s*.38)],fill='#dceefa',outline=ink);d.arc((cx+s*.15,cy-s*.2,cx+s*.56,cy+s*.22),270,90,fill=ink,width=4)
  elif name in ('wash','water','seed'):
   d.ellipse((cx-s*.15,cy-s*.3,cx+s*.15,cy+s*.03),fill='#58a6d6',outline=ink,width=2);d.polygon([(cx,cy-s*.54),(cx-s*.16,cy-s*.23),(cx+s*.16,cy-s*.23)],fill='#58a6d6',outline=ink)
   if name=='seed':d.ellipse((cx-s*.13,cy+s*.15,cx+s*.13,cy+s*.4),fill='#8d5a3b');d.line((cx,cy+s*.16,cx,cy-s*.05),fill='#52a667',width=5)
   if name=='wash':d.arc((cx-s*.42,cy+s*.05,cx+s*.42,cy+s*.5),0,180,fill='#e5aa82',width=10)
  elif name=='bell':
   d.arc((cx-s*.32,cy-s*.42,cx+s*.32,cy+s*.3),180,360,fill='#f2bd50',width=8);d.rounded_rectangle((cx-s*.32,cy-s*.05,cx+s*.32,cy+s*.32),radius=12,fill='#f2bd50',outline=ink,width=3);d.ellipse((cx-s*.07,cy+s*.28,cx+s*.07,cy+s*.43),fill=ink)
  else:
   d.polygon([(cx-s*.45,cy+s*.1),(cx+s*.05,cy+s*.1),(cx+s*.42,cy+s*.34),(cx+s*.36,cy+s*.5),(cx-s*.45,cy+s*.5)],fill=col,outline=ink);d.line((cx-s*.28,cy+s*.05,cx-s*.1,cy-s*.25),fill=ink,width=5)
 else:
  # Generic card for other classroom objects.
  d.rounded_rectangle((cx-s*.45,cy-s*.38,cx+s*.45,cy+s*.38),radius=12,fill=col,outline=ink,width=4)

def save_cards(topic,n,title,cards, subtitle='Look closely at each picture.'):
 im,d=canvas(topic,n,title,subtitle);w=205;gap=24;total=len(cards)*w+(len(cards)-1)*gap;left=(1000-total)//2
 for i,(name,color,label) in enumerate(cards):
  x=left+i*(w+gap);d.rounded_rectangle((x,150,x+w,510),radius=20,fill='#f0f5f8',outline='#c1d0d7',width=3);icon(d,name,x+w/2,295,100,color);d.text((x+12,425),label,fill='#29485a',font=ImageFont.truetype(BOLD,22))
  d.ellipse((x+w/2-21,115,x+w/2+21,157),fill='#fff',outline='#284b63',width=3);d.text((x+w/2-9,120),'ABCD'[i],fill='#173544',font=ImageFont.truetype(BOLD,23))
 folder=OUT/TOPICS[topic-1][0]/'gambar';folder.mkdir(parents=True,exist_ok=True);p=folder/f'{topic:02d}-{n:03d}.png';im.save(p,'PNG',optimize=True);image_hashes[p.name]=hashlib.sha256(p.read_bytes()).hexdigest();return p.name

def image_number(topic,n,title,values):
 im,d=canvas(topic,n,title,'Count each picture once.');total=sum(values);cells=[];x=45
 for j,num in enumerate(values):
  d.rounded_rectangle((x,155,x+220,490),radius=20,fill=['#eaf4ff','#fff0e2','#eaf7ec','#f5ebfa'][j%4],outline='#b9c9d4',width=3)
  d.text((x+22,175),'ABCD'[j],fill='#29485a',font=ImageFont.truetype(BOLD,26))
  for k in range(num):
   cx=x+48+(k%3)*58;cy=250+(k//3)*58;icon(d,'star' if j%2==0 else 'ball',cx,cy,38,['yellow','blue','red','green'][j],)
  x+=235
 p=OUT/TOPICS[topic-1][0]/'gambar'/f'{topic:02d}-{n:03d}.png';p.parent.mkdir(parents=True,exist_ok=True);im.save(p,'PNG',optimize=True);image_hashes[p.name]=hashlib.sha256(p.read_bytes()).hexdigest();return p.name

def add(t,n,prompt,correct,wrong,why,image=''):
 band='mudah' if n<=30 else 'sedang' if n<=60 else 'susah'
 prompt=prompt.strip()
 if image:prompt=f'[GAMBAR: {image}]\n{prompt}'
 sig=re.sub(r'\W+',' ',prompt.lower()).strip()
 if sig in seen:raise ValueError(f'duplicate prompt {t}/{n}: {prompt}')
 seen.add(sig)
 opts=[str(correct)]+[str(x) for x in wrong]
 norm=[re.sub(r'\s+',' ',x.strip()).casefold() for x in opts]
 if len(opts)!=4 or len(set(norm))!=4:raise ValueError(f'duplicate/bad choices {t}/{n}: {opts}')
 rot=(n*3+t*5)%4;opts=opts[rot:]+opts[:rot];key='ABCD'[opts.index(str(correct))]
 if not why or len(why)<18:raise ValueError(f'short explanation {t}/{n}: {why}')
 items.append({'topic':t,'number':n,'band':band,'prompt':prompt,'options':opts,'key':key,'explanation':why,'image':image})

def distractors(correct,pool,n,count=3):
 vals=[]
 for x in pool:
  x=str(x)
  if x!=str(correct) and x not in vals:vals.append(x)
 if len(vals)<count:raise ValueError('not enough distractors '+str((correct,pool)))
 k=(n*5)%len(vals);seq=vals[k:]+vals[:k];return seq[:count]

NAMES=['Ari','Mia','Ben','Luna','Rafi','Nina','Leo','Sita','Dio','Tara','Evan','Nala','Bima','Zoe','Kiki','Reno','Alya','Noah','Emma','Omar','Lila','Arman','Cleo','Dara','Fina','Gio','Hana','Ira','Juno','Kai','Lani','Miko','Niko','Ola','Pia','Qori','Raka','Sari','Timo','Uma','Vina','Wira','Yani','Zaki','Adit','Bella','Caca','Deni','Elsa','Farel','Gita','Heri','Intan','Jihan','Kamal','Lukman','Manda','Nanda','Oki','Putri','Rani','Seno','Tari','Umar','Vito','Wulan','Yuda','Zara','Acha','Beni','Citra','Dimas','Eka','Fira','Ghani','Hani','Ilham','Jaka','Kezia','Luki','Mira','Nino','Ovi','Prima','Renoa','Salsa','Tegar','Uli','Vero','Wisnu','Yola','Zevin','Awan','Bunga','Cleoza','Daffa','Erlan','Fay','Guna','Hilda','Ivo']
OBJECTS=['book','pencil','ruler','eraser','bag','crayon','chair','desk','door','board','ball','apple']
ANIMALS=['cat','dog','bird','fish','rabbit','duck','cow','chicken','goat','butterfly']

def animal_distractors(correct,n):
 excluded={'bird':{'duck','chicken'},'duck':{'bird','chicken'},'chicken':{'bird','duck'}}.get(correct,set())
 return distractors(correct,[animal for animal in ANIMALS if animal not in excluded],n)
NUM_WORDS=['one','two','three','four','five','six','seven','eight','nine','ten']

def topic1(n):
 name=NAMES[(n*3)%len(NAMES)]; name2=NAMES[(n*7+5)%len(NAMES)]; times=['morning','afternoon','evening']; greets=['Good morning.','Good afternoon.','Good evening.']; situ=n%10
 if n<=30:
  if situ<3:
   time=times[situ];correct=greets[situ];p=f'{name} arrives at school in the {time}. Which greeting fits?';wrong=[x for x in greets if x!=correct]+['Good night.'];why=f'The scene says {time}; “{correct}” is the greeting used for that time.'
  elif situ<6:
   correct=['I am fine, thank you.','My name is '+name+'.','Goodbye. See you tomorrow.'][situ-3];questions=[f'{name} meets a classmate who asks, “How are you?” What is a friendly reply?',f'A new friend asks {name}, “What is your name?” Choose a clear answer.',f'The school day is over. What can {name} say before leaving?'];wrong=[['My name is '+name+'.','Goodbye. See you tomorrow.','I am six.'],['I am fine, thank you.','Goodbye. See you tomorrow.','I like apples.'],['Good morning.','My name is '+name+'.','I am fine, thank you.']][situ-3];p=questions[situ-3];why=['“How are you?” asks about a feeling, so “I am fine, thank you” answers it.','“My name is '+name+'” tells the listener the speaker’s name.','“Goodbye. See you tomorrow” is suitable when leaving school.'][situ-3]
  else:
   greeting_case=situ-6
   if greeting_case==0:correct='Hello!';p=f'The teacher asks {name} to greet a new classmate with “Hello!” Which greeting does {name} repeat?';wrong=['Hi!','Goodbye!','Good morning.']
   elif greeting_case==1:correct='Hi!';p=f'{name}’s friend says “Hi!” at the classroom door. Which short greeting can {name} echo?';wrong=['Hello!','Goodbye!','Good afternoon.']
   elif greeting_case==2:correct='Goodbye!';p=f'The school day is over. Which one-word farewell can {name} use before going home?';wrong=['Hello!','Good morning.','Thank you!']
   else:correct='See you tomorrow!';p=f'{name} and a friend plan to meet again at school tomorrow. Which phrase says that?';wrong=['Goodbye!','Good morning.','I am fine.']
   why=f'“{correct}” fits this moment: it is used to '+('greet someone' if greeting_case in (0,1) else 'say goodbye or mention meeting again later')+'.'
  add(1,n,p,correct,wrong,why)
 elif n<=60:
  k=(n-31);mode=k%6
  if mode==0:
   reply=['I am happy, thank you.','I am good, thanks.','I am fine, thank you.'][k%3];mood=['happy','good','fine'][k%3];friend=NAMES[(n+4)%len(NAMES)];p=f'In the hallway, {name} asks {friend}, “How are you?” {friend} says they feel {mood}. Which reply matches?';correct=reply;wrong=distractors(correct,['Good morning.','My name is Ben.','I am fine, thank you.','I am six years old.'],n);why=f'The friend says they feel {mood}, so “{reply}” matches the question.'
  elif mode==1:
   correct=f'My name is {name}.';p=f'A name card is blank. {name} wants to tell a new classmate who is speaking. Which sentence helps?';wrong=distractors(correct,[f'How are you, {name}?','Goodbye, {name}.',f'I am fine, {name}.'],n);why=f'“My name is {name}” introduces the speaker. The other phrases greet, ask about a feeling, or say goodbye.'
  elif mode==2:
   correct=['Good morning.','Good afternoon.','Good evening.'][k%3];p=[f'The classroom clock shows 8:00 a.m. {name} welcomes a visitor. Which greeting sounds right?',f'{name} sees a visitor arrive after lunch. Choose a suitable greeting.',f'At sunset, {name} greets a neighbour who has just arrived. What can {name} say?'][k%3];wrong=distractors(correct,['Good night.','Goodbye.','See you tomorrow.','Hello.'],n);why=f'At that time, “{correct}” is an appropriate greeting. “Good night” is usually said when going to sleep.'
  elif mode==3:
   correct=['Nice to meet you.','What is your name?','See you tomorrow.'][k%3];p=[f'{name} and {name2} meet for the first time. What can {name} say after {name2} introduces themself?','A new child joins '+name+'’s game. Which question invites the child to share a name? ',f'{name} is leaving and plans to return the next day. Which words fit?'][k%3];wrong=distractors(correct,['I am fine.','Good morning.','My name is Mia.','How old are you?'],n);why=f'“{correct}” fits the situation: it '+('is a friendly response when meeting someone new.' if k%3==0 else 'asks for a name.' if k%3==1 else 'says goodbye with a plan to meet again.')
  else:
   correct=['Hello, my name is '+name+'.','I am fine, thank you.','Goodbye, see you soon.'][k%3];p=[f'At the library, {name} meets a new friend. Choose a line that greets the friend and says the speaker’s name.',f'{name2} asks {name}, “How are you today?” Which answer stays on topic?',f'The school bus is here. {name} is leaving with the other children. Which line is a goodbye?'][k%3];wrong=distractors(correct,['My name is '+name+'.','Good night.','I am seven.','Good afternoon.'],n);why='The best line matches the purpose: '+('greeting and introducing a name.' if k%3==0 else 'answering a question about a feeling.' if k%3==1 else 'saying goodbye before leaving.')
  add(1,n,p,correct,wrong,why)
 else:
  k=n-61;mode=k%8;name2=NAMES[(n*7+5)%len(NAMES)];time=['morning','afternoon','evening'][k%3]
  if mode==0:
   correct='Good morning. My name is '+name+'.';p=f'{name} arrives at school on a morning before the first lesson. The child should greet the teacher and introduce themself. Which line does both?';wrong=['Goodbye. See you soon.','How are you? I am fine.','My name is '+name+'.'];why='The line starts with a morning greeting and then gives the speaker’s name; it meets both clues.'
  elif mode==1:
   correct='How are you?';p=f'{name} has already said “Hello” and knows '+name2+'’s name. Now '+name+' wants to ask about '+name2+'’s feeling. What should '+name+' ask?';wrong=['What is your name?','Goodbye.','See you tomorrow.'];why='The name is already known; the remaining purpose is to ask how the friend feels.'
  elif mode==2:
   correct='Goodbye. See you tomorrow.';p=f'After class, {name} says, “I will meet you at school tomorrow.” Which closing matches that plan?';wrong=['Good morning.','What is your name?','I am fine, thank you.'];why='The speaker is leaving now and plans to meet again tomorrow, so a goodbye with that meaning fits.'
  elif mode==3:
   correct='Good evening.';p=f'It is evening. {name} is greeting a neighbour who has just arrived, not going to bed. Which phrase is best?';wrong=['Good night.','Goodbye.','See you tomorrow.'];why='The person has arrived, so a greeting is needed. “Good evening” greets someone in the evening; “Good night” is a bedtime farewell.'
  elif mode==4:
   correct='I am fine, thank you. And you?';p=f'{name2} asks {name}, “How are you?” {name} feels well and wants to ask the same question back. Choose the complete reply.';wrong=['My name is '+name+'. See you.','Good morning. What is your name?','Goodbye. I am seven.'];why='The reply answers the feeling question and returns it politely with “And you?”'
  elif mode==5:
   correct=f'Hello, {name2}. My name is {name}.';p=f'{name} meets {name2} for the first time at the playground. Which line greets the friend and gives {name}’s own name?';wrong=[f'Goodbye, {name2}. See you soon.',f'I am fine, {name2}. Thank you.',f'What is your name, {name}?'];why='This line greets the other child and then introduces the speaker; the other choices leave out one of those goals.'
  elif mode==6:
   correct='Good afternoon.';p=f'{name} meets a visitor after lunch. It is not morning, and nobody is leaving. Which greeting satisfies both clues?';wrong=['Good morning.','Goodbye.','Good night.'];why='After lunch is afternoon; since the visitor has arrived, choose a greeting rather than a farewell.'
  else:
   correct='Nice to meet you, too.';p=f'{name} says, “Nice to meet you,” after '+name2+' introduces themself. Which response politely mirrors the greeting?';wrong=['I am six.','Good morning.','See you tomorrow.'];why='“Nice to meet you, too” is the matching polite reply when two people meet for the first time.'
  add(1,n,p,correct,distractors(correct,wrong,n),why)


def topic2(n):
 obj=OBJECTS[(n*7)%len(OBJECTS)];name=NAMES[(n*5+2)%len(NAMES)];color=['red','blue','yellow','green','purple','orange'][n%6]
 if n<=30:
  mode=n%6
  if n<=12:
   # Small illustrated choice board: no printed answer labels.
   target=OBJECTS[(n*5+1)%len(OBJECTS)];pool=[target]+distractors(target,OBJECTS,n);pool=pool[:4];pool=(pool[(n%4):]+pool[:(n%4)])
   colors=['red','blue','yellow','green'];cards=[(x,colors[(i+n)%4],'') for i,x in enumerate(pool)];img=save_cards(2,n,'Classroom picture cards',cards)
   article='an' if target[0] in 'aeiou' else 'a';prompts=[f'Look at the four pictures. Which one is {article} {target}?',f'Find the picture of {article} {target}.',f'Which picture shows {article} {target}?',f'Choose the {target} from the picture cards.'];p=prompts[n%4];idx=pool.index(target);correct=f'Picture {"ABCD"[idx]}';wrong=[f'Picture {"ABCD"[x]}' for x in range(4) if x!=idx];why=f'Picture {"ABCD"[idx]} shows {"an" if target[0] in "aeiou" else "a"} {target}. The other pictures show different classroom objects.';add(2,n,p,correct,wrong,why,img);return
  if mode==0:
   correct=obj;p=f'{name} needs to draw a perfectly straight line. Which classroom item is made for that job?';wrong=distractors(correct,OBJECTS,n);why=f'A {obj} is the object named in the question; a ruler is the tool for drawing a straight line.' if obj=='ruler' else f'The object needed for a straight line is a ruler, not a {obj}.';correct='ruler';wrong=distractors(correct,OBJECTS,n)
  elif mode==1:
   correct=['red','blue','yellow','green'][n%4];p=f'The crayon in {name}’s hand is {correct}. Which colour word matches it?';wrong=distractors(correct,['red','blue','yellow','green','purple','orange'],n);why=f'The crayon is described as {correct}; that word names its colour.'
  elif mode==2:
   correct='book';p=f'On the desk, {name} finds something with pages and a cover. What is it?';wrong=distractors(correct,OBJECTS,n);why='A book has pages and a cover; the other choices are classroom objects with different uses.'
  elif mode==3:
   correct='eraser';p=f'“I made a mark by mistake,” says {name}. Which object can remove a pencil mark?';wrong=distractors(correct,OBJECTS,n);why='An eraser removes pencil marks.'
  elif mode==4:
   correct='bag';p=f'{name} packs a book, a ruler, and a pencil before going home. What can carry all three?';wrong=distractors(correct,OBJECTS,n);why='A school bag can carry the book, ruler, and pencil together.'
  else:
   correct='green';p=f'{name} sees a green apple. Which word tells its colour, not its name?';wrong=distractors(correct,['red','green','blue','yellow','purple'],n);why='“Apple” names the fruit; “green” tells what colour it is.'
  add(2,n,p,correct,wrong,why)
 elif n<=60:
  k=n-31;mode=k%6;colors=['red','blue','yellow','green','purple','orange'];c=colors[k%len(colors)]
  if mode==0:
   correct='pencil';p=f'The object is long and thin. {name} uses it to write. Which word should go on the label?';wrong=distractors(correct,OBJECTS,n);why='A pencil is long and thin and is used for writing.'
  elif mode==1:
   correct='ruler';p=f'“I need to measure this line,” says {name}. Which object should the child take?';wrong=distractors(correct,OBJECTS,n);why='A ruler measures a line; a pencil writes and an eraser removes marks.'
  elif mode==2:
   correct=c;p=f'{name} colours a star with a {c} crayon. Which colour did {name} choose?';wrong=distractors(correct,colors,n);why=f'The sentence says the crayon is {c}, so the colour word is {c}.'
  elif mode==3:
   correct='eraser';p=f'There is a wrong pencil line on {name}’s page. Which item fixes the mistake without tearing the page?';wrong=distractors(correct,OBJECTS,n);why='An eraser rubs away a pencil mark; the other objects do not do that job.'
  elif mode==4:
   correct='chair';p=f'{name} puts the book on the desk, then sits beside it. What does the child sit on?';wrong=distractors(correct,OBJECTS,n);why='The sentence says the child sits; a chair is used for sitting.'
  else:
   correct='yellow';p=f'{name} packs a blue bag and a yellow ruler. Which colour belongs to the ruler?';wrong=distractors(correct,colors,n);why='The second sentence tells us the ruler is yellow.'
  add(2,n,p,correct,wrong,why)
 else:
  k=n-61;mode=k%8
  if mode==0:
   correct='ruler';p=f'{name} sees three things on the desk: a book, a pencil, and one tool for measuring. Which item is the measuring tool?';wrong=distractors(correct,OBJECTS,n);why='Of the three objects, the ruler measures length; the book has pages and the pencil writes.'
  elif mode==1:
   correct='yellow';p=f'{name} draws a sun beside a pencil. The pencil is not red; it is the same colour as the sun. Which colour word fits?';wrong=distractors(correct,['red','blue','yellow','green','purple'],n);why='A yellow sun and a yellow pencil share the colour named in the clue.'
  elif mode==2:
   correct='book';p=f'{name} reads a classroom clue: “I have pages. I am not a pencil, and I do not erase marks.” Which object am I?';wrong=distractors(correct,OBJECTS,n);why='Many pages identify a book. A pencil writes and an eraser removes marks.'
  elif mode==3:
   correct='green';p=f'{name} compares an apple with the leaves on a tree. The apple is not red or yellow. What colour is it?';wrong=distractors(correct,['red','blue','yellow','green','orange'],n);why='Tree leaves are green in the picture clue, so the apple is green.'
  elif mode==4:
   correct='eraser';p=f'{name} has a pencil, a ruler, and an eraser. A line must be removed, then a straight one drawn. Which tool is used first?';wrong=distractors(correct,OBJECTS,n);why='The unwanted line is removed before drawing another one; an eraser does that first job.'
  elif mode==5:
   correct='blue';p=f'{name} sees a yellow ruler and a bag. The bag is the colour of the blue sea. Which colour is it?';wrong=distractors(correct,['red','blue','yellow','green','brown'],n);why='The clue compares the bag to the blue sea, while the ruler is yellow.'
  elif mode==6:
   correct='chair';p=f'{name} puts a book on the desk, then sits beside the desk, not on it. What is {name} sitting on?';wrong=distractors(correct,OBJECTS,n);why='The desk holds the book. The chair is beside the desk and is used for sitting.'
  else:
   correct='pencil';p=f'{name} sees an eraser next to a ruler in the pencil case. The sharpened wooden tool used for writing is between them. Which word names that item?';wrong=distractors(correct,OBJECTS,n);why='The pencil writes; the eraser rubs out marks and the ruler measures.'
  add(2,n,p,correct,wrong,why)

def topic3(n):
 name=NAMES[(n*7+1)%len(NAMES)];i=(n*3+2)%10;word=NUM_WORDS[i];value=i+1
 if n<=30:
  if n<=12:
   vals=[(n%6)+1,((n*3)%6)+1,((n*5)%6)+1,((n*7)%6)+1];vals[0]=value
   img=image_number(3,n,'Count the picture cards',vals);correct=word;p=f'{name} counts the stars in picture A. How many are there? Choose the number word.';wrong=distractors(correct,NUM_WORDS,n);why=f'Picture A has {value} star'+('s' if value!=1 else '')+'. The English number word is “'+word+'”.';add(3,n,p,correct,wrong,why,img);return
  mode=n%6
  if mode==0:correct=word;p=f'{name} has {value} crayons. How many crayons does {name} have?';wrong=distractors(correct,NUM_WORDS,n);why=f'{value} is written as “{word}” in English.'
  elif mode==1:correct=str(value);p=f'{name} sees the English word “{word}” on a card. Which numeral matches it?';wrong=distractors(correct,[str(x) for x in range(1,11)],n);why=f'The word “{word}” means {value}.'
  elif mode==2:seq_i=min(i,8);current=NUM_WORDS[seq_i];correct=NUM_WORDS[seq_i+1];p=f'{name} counts on once from “{current}.” Which number word comes next?';wrong=distractors(correct,NUM_WORDS,n);why=f'After {current} comes {correct} in the counting sequence.'
  elif mode==3:prev_i=max(0,i-1);current=NUM_WORDS[max(1,i)];correct=NUM_WORDS[prev_i];p=f'{name} hears “{current}” in the number song. Which word comes just before it?';wrong=distractors(correct,NUM_WORDS,n);why=f'The word before {current} is {correct}.'
  elif mode==4:correct=f'I am {value} year{"s" if value != 1 else ""} old.';p=f'{name} is {value}. Which sentence tells {name}’s age in English?';next_age=value%10+1;wrong=distractors(correct,[f'I am {next_age} year{"s" if next_age != 1 else ""} old.',f'My name is {value}.',f'I have {value} bags.'],n);why=f'{name} is {value}, so the age sentence is “I am {value} year{"s" if value != 1 else ""} old.”'
  else:correct='How old are you?';p=f'{name} wants to know a friend’s age. Which question should {name} ask?';wrong=distractors(correct,['What is your name?','How are you?','How many bags?'],n);why='“How old are you?” asks a person’s age; the other questions ask a name, a feeling, or an unclear quantity.'
  add(3,n,p,correct,wrong,why)
 elif n<=60:
  k=n-31;mode=k%6
  if mode==0:
   seq_i=min(i,7);correct=NUM_WORDS[seq_i+2];p=f'{name} counts “{NUM_WORDS[seq_i]},” then “{NUM_WORDS[seq_i+1]}.” Which word comes after both?';wrong=distractors(correct,NUM_WORDS,n);why=f'Counting continues {NUM_WORDS[seq_i]}, {NUM_WORDS[seq_i+1]}, {correct}.'
  elif mode==1:
   correct=str(value);p=f'On the birthday card, {name} writes “I am {word} year{"s" if value != 1 else ""} old.” What numeral should be on the cake?';wrong=distractors(correct,[str(x) for x in range(1,11)],n);why=f'“{word}” means {value}, so the cake should show {value}.'
  elif mode==2:
   seq_i=min(i,8);correct=NUM_WORDS[seq_i+1];p=f'The children stand in a counting line. {name} says “{NUM_WORDS[seq_i]}.” The next child says the next number. What does the next child say?';wrong=distractors(correct,NUM_WORDS,n);why=f'The next number after {NUM_WORDS[seq_i]} is {correct}.'
  elif mode==3:
   back_i=max(1,i);correct=NUM_WORDS[back_i-1];p=f'{name} says “{NUM_WORDS[back_i]}” while counting backwards by one. What word did {name} say just before it?';wrong=distractors(correct,NUM_WORDS,n);why=f'One count before {NUM_WORDS[back_i]} is {correct}.'
  elif mode==4:
   correct=f'I am {value} year{"s" if value != 1 else ""} old.';p=f'At the party, {name} is asked, “How old are you?” {name} is {value}. Pick the reply.';wrong=distractors(correct,['My name is '+str(value)+'.','I am fine, thank you.','I have one cake.'],n);why='The question asks about age, so the answer uses “I am ... years old.”'
  else:
   correct=word;p=f'{name} sees {value} on a number card. Which English word belongs under it?';wrong=distractors(correct,NUM_WORDS,n);why=f'The number {value} is spelled “{word}”.'
  add(3,n,p,correct,wrong,why)
 else:
  k=n-61;mode=k%8
  if mode==0:
   seq_i=min(i,7);correct=NUM_WORDS[seq_i+1];p=f'{name} finds a counting strip: “{NUM_WORDS[seq_i]}, __, {NUM_WORDS[seq_i+2]}.” Which word fills the gap?';wrong=distractors(correct,NUM_WORDS,n);why=f'The missing number word sits between {NUM_WORDS[seq_i]} and {NUM_WORDS[seq_i+2]}: {correct}.'
  elif mode==1:
   seq_i=min(i,7);correct=NUM_WORDS[seq_i+2];p=f'{name} counts two steps forward from “{NUM_WORDS[seq_i]}”: first {NUM_WORDS[seq_i+1]}, then ...?';wrong=distractors(correct,NUM_WORDS,n);why=f'Two forward steps are {NUM_WORDS[seq_i+1]} and then {correct}.'
  elif mode==2:
   back_i=max(1,i);correct=NUM_WORDS[back_i-1];p=f'On a number path, {name} is standing on “{NUM_WORDS[back_i]}.” One step back leads to which word?';wrong=distractors(correct,NUM_WORDS,n);why=f'One step back from {NUM_WORDS[back_i]} is {correct}.'
  elif mode==3:
   correct=NUM_WORDS[i];p=f'Ten children stand in a line. Counting from the front reaches {value} at {name}. Which English word names the count at that point?';wrong=distractors(correct,NUM_WORDS,n);why=f'When the count reaches {value}, the English number word is “{word}.”'
  elif mode==4:
   correct='I am '+str(value)+' years old.';p=f'{name} is older than a five-year-old but younger than a seven-year-old. Which age sentence is true?';correct='I am six years old.';wrong=['I am five years old.','I am seven years old.','My name is six.'];why='A whole-number age greater than five and less than seven is six; the sentence uses “I am six years old.”'
  elif mode==5:
   correct='ten';p=f'{name} sees two rows of five counters on a card. Which English number word tells how many counters there are altogether?';wrong=distractors(correct,NUM_WORDS,n);why='Five counters in each of two rows make ten; the English number word for ten is “ten.”'
  elif mode==6:
   seq_i=min(i,7);correct=NUM_WORDS[seq_i+1];p=f'{name} says the words in this order: {NUM_WORDS[seq_i]}, then the word after it, then {NUM_WORDS[seq_i+2]}. What is the middle word?';wrong=distractors(correct,NUM_WORDS,n);why=f'The word between {NUM_WORDS[seq_i]} and {NUM_WORDS[seq_i+2]} is {correct}.'
  else:
   correct='How old are you?';p=f'{name} already knows a friend’s name and the friend’s feeling. {name} still wants to learn the friend’s age. Which question is left to ask?';wrong=['What is your name?','How are you?','Goodbye!'];why='The name and feeling are already known; “How old are you?” asks for the remaining information.'
  add(3,n,p,correct,distractors(correct,wrong if mode in (4,7) else NUM_WORDS,n) if mode not in (4,7) else wrong,why)

def topic4(n):
 child=NAMES[(n*5)%len(NAMES)];people=['mother','father','sister','brother','grandmother','grandfather','friend','baby'];rel=people[(n*3+1)%len(people)]
 if n<=30:
  if n<=12:
   rel=people[(n*3)%len(people)]
   clue={'mother':f'{child}’s father is married to her.','father':f'{child}’s mother is married to him.','sister':f'{child}’s parents have another girl.','brother':f'{child}’s parents have another boy.','grandmother':f'{child}’s mother has a mother.','grandfather':f'{child}’s father has a father.','friend':f'{child} and another child play and learn together; they are not family.','baby':f'{child}’s family has a very young child.'}[rel]
   wrong=distractors(rel,people,n);p=f'{clue} What is that person to {child}?';why=f'The family clue describes a {rel}; that is the correct English word.';add(4,n,p,rel,wrong,why);return
  mode=n%6
  if mode==0:
   rel=['mother','father','sister','brother'][n%4];correct=rel;p=f'{child} says, “This is my {rel}.” Which word completes the sentence?';wrong=distractors(correct,['mother','father','sister','brother'],n);why=f'The sentence names the family member as {rel}.'
  elif mode==1:
   correct='friend';p=f'{child} and Mia play together in class. They are not family. What can {child} call Mia?';wrong=distractors(correct,people,n);why='A child who plays and learns with you can be your friend.'
  elif mode==2:
   correct='grandmother';p=f'{child} visits Mum’s mother. Which English word can {child} use for her?';wrong=distractors(correct,people,n);why='Mum’s mother is a grandmother.'
  elif mode==3:
   correct='grandfather';p=f'At home, {child} calls Dad’s father before dinner. Who is he?';wrong=distractors(correct,people,n);why='Dad’s father is a grandfather.'
  elif mode==4:
   correct='baby';p=f'{child}’s little brother is still very young. What word describes him?';wrong=distractors(correct,people,n);why='A very young child is a baby.'
  else:
   correct='sister';p=f'{child} has one girl in the family who is also {child}’s sibling. Which word fits?';wrong=distractors(correct,['mother','father','sister','brother'],n);why='A girl who shares the family as a sibling is a sister.'
  add(4,n,p,correct,wrong,why)
 elif n<=60:
  k=n-31;mode=k%6
  if mode==0:
   correct='mother';p=f'{child} says, “My mother is my mum.” Which word means mum?';wrong=distractors(correct,people,n);why='“Mum” and “mother” name the same family role.'
  elif mode==1:
   correct='brother';p=f'{child} has a boy sibling. He is not the father. What is he to {child}?';wrong=distractors(correct,['father','brother','grandfather','friend'],n);why='A boy sibling is a brother; a father and grandfather are older family roles.'
  elif mode==2:
   correct='friend';p=f'{child} says, “Mia is in my class. We draw and play together.” Which word best describes Mia?';wrong=distractors(correct,people,n);why='The story says Mia is a classmate who plays with the child; “friend” fits.'
  elif mode==3:
   correct='grandfather';p=f'{child} visits an older man who is Mum’s father. What can {child} call him?';wrong=distractors(correct,people,n);why='Mum’s father is a grandfather.'
  elif mode==4:
   correct='Nala is my sister.';p=f'{child}’s family has a girl sibling named Nala. Which sentence is correct?';wrong=['Nala is my brother.','Nala is my father.','Nala is my baby.'];why='Nala is a girl sibling, so “Nala is my sister” is the correct sentence.'
  else:
   correct='They are my family.';p=f'{child} points to Mum, Dad, and a sister together. Which sentence can describe all three?';wrong=['It is my pencil.','He is my friend.','She is my mother.'];why='Several close relatives together can be called “my family.”'
  add(4,n,p,correct,distractors(correct,wrong if mode==4 else people,n) if mode!=4 else wrong,why)
 else:
  k=n-61;mode=k%8;friend=NAMES[(n*9+3)%len(NAMES)]
  if mode==0:
   correct='sister';boy_name=NAMES[(n*13+7)%len(NAMES)];girl_name=NAMES[(n*17+11)%len(NAMES)];
   while boy_name==child or boy_name==girl_name:boy_name=NAMES[(NAMES.index(boy_name)+1)%len(NAMES)]
   while girl_name==child or girl_name==boy_name:girl_name=NAMES[(NAMES.index(girl_name)+1)%len(NAMES)]
   p=f'{child} has two siblings: a boy named {boy_name} and a girl named {girl_name}. Which word describes {girl_name}?';wrong=['mother','brother','grandmother'];why=f'{girl_name} is the girl sibling, so she is a sister.'
  elif mode==1:
   correct='grandfather';p=f'{child}’s father has a father named Bima. What is Bima to {child}?';wrong=['brother','friend','grandmother'];why='The father’s father is the child’s grandfather.'
  elif mode==2:
   correct='friend';p=f'{child} and {friend} are not siblings. They share crayons, take turns, and play together. What are they to each other?';wrong=['mother and baby','brother and sister','teacher and father'];why='They are classmates who play kindly, so “friends” is the best description.'
  elif mode==3:
   correct='mother';p=f'{child} says, “My mother is Dad’s wife.” Which family word is being described?';wrong=['sister','baby','grandmother'];why='The clue names the child’s mother.'
  elif mode==4:
   correct='He is my brother.';p=f'A family clue says the person is a boy sibling. Which sentence could {child} say about him?';wrong=['She is my sister.','He is my father.','She is my mother.'];why='A boy sibling is a brother, so the sentence uses “He” and “brother.”'
  elif mode==5:
   correct='She is my sister.';p=f'A family clue says the person is a girl sibling. Which sentence could {child} say about her?';wrong=['He is my brother.','She is my grandmother.','He is my father.'];why='The person is a girl sibling, which matches “She is my sister.”'
  elif mode==6:
   correct='family';p=f'Mum, Dad, one brother, and {child} all live together. Which word can name this group?';wrong=['classroom','animal','colour'];why='The group consists of people in one family.'
  else:
   correct='friend';p=f'{child} meets a child from another class at the library. They are not related, but they help each other find a book. What may they become?';wrong=['mother','sister','grandfather'];why='Children who are kind and spend time together may be friends; the other choices are family roles.'
  add(4,n,p,correct,distractors(correct,wrong,n) if len(wrong)>=3 else wrong,why)

def position_image(topic,n,target,object_name='ball'):
 im,d=canvas(topic,n,f'Where is the {object_name}?',f'Each card has a table and a red {object_name}.')
 positions=['on','under','in','next to'];cards=positions[:];cards=cards[n%4:]+cards[:n%4]
 for j,pos in enumerate(cards):
  x=80+j*225;d.rounded_rectangle((x,155,x+195,505),radius=20,fill='#eef5fa',outline='#c1d0d7',width=3);d.text((x+76,168),'ABCD'[j],fill='#29485a',font=ImageFont.truetype(BOLD,26))
  # tabletop and legs
  d.rectangle((x+45,335,x+150,355),fill='#b87b48',outline='#183747',width=3);d.line((x+60,355,x+55,450),fill='#183747',width=7);d.line((x+138,355,x+145,450),fill='#183747',width=7)
  if pos=='on':icon(d,object_name,x+98,300,48,'red')
  elif pos=='under':icon(d,object_name,x+98,407,45,'red')
  elif pos=='in':d.rectangle((x+47,357,x+148,433),fill='#e7a567',outline='#183747',width=3);icon(d,object_name,x+98,393,38,'red')
  else:icon(d,object_name,x+164,350,42,'red')
 p=OUT/TOPICS[topic-1][0]/'gambar'/f'{topic:02d}-{n:03d}.png';p.parent.mkdir(parents=True,exist_ok=True);im.save(p,'PNG',optimize=True);image_hashes[p.name]=hashlib.sha256(p.read_bytes()).hexdigest();return p.name,cards.index(target)

def topic5(n):
 name=NAMES[(n*3+4)%len(NAMES)];commands=['stand up','sit down','open your book','close your book','listen','look','raise your hand','point to the door'];pos=['on','under','in','next to'];
 if n<=30:
  mode=n%6
  if n<=12:
   object_name=('ball','book','bag')[(n-1)//4];target=pos[(n*3)%4];img,idx=position_image(5,n,target,object_name);correct=f'Picture {"ABCD"[idx]}';wrong=[f'Picture {"ABCD"[x]}' for x in range(4) if x!=idx];relation=f'in the box beneath' if target=='in' else target;p=f'Find the picture where the red {object_name} is {relation} the table.';why=f'In Picture {"ABCD"[idx]}, the red {object_name} is {relation} the table.';add(5,n,p,correct,wrong,why,img);return
  if mode==0:correct='stand up';p=f'The teacher is ready to start a game. {name} is sitting. Which instruction asks {name} to get to their feet?';wrong=distractors(correct,commands,n);why='“Stand up” tells someone who is sitting to get to their feet.'
  elif mode==1:correct='open your book';p=f'{name} is ready to read, but the book is shut. What can the teacher say?';wrong=distractors(correct,commands,n);why='“Open your book” asks the child to make the shut book open.'
  elif mode==2:correct='raise your hand';p=f'{name} knows the answer and wants to speak without calling out. Which instruction fits?';wrong=distractors(correct,commands,n);why='Raising a hand lets the teacher know the child wants to answer.'
  elif mode==3:correct='listen';p=f'{name} is in class while the teacher explains a new game. Which instruction asks the class to hear the directions carefully?';wrong=distractors(correct,commands,n);why='“Listen” asks the children to pay attention to what they hear.'
  elif mode==4:correct='close your book';p=f'Reading time is over. {name} has finished the page. Which instruction asks for the opposite of “open your book”?';wrong=distractors(correct,commands,n);why='“Close your book” is the opposite action to opening it.'
  else:correct='point to the door';p=f'{name} is asked to show where the door is without walking there. Which instruction tells {name} what to do?';wrong=distractors(correct,commands,n);why='“Point to the door” asks the child to show it with a finger.'
  add(5,n,p,correct,wrong,why)
 elif n<=60:
  k=n-31;mode=k%6
  if mode==0:correct='under';p=f'{name} sees a ball below the table, touching the floor. Which small word tells its position?';wrong=distractors(correct,pos,n);why='“Under” means below something.'
  elif mode==1:correct='on';p=f'{name} puts a book on top of the desk. Where is the book?';wrong=distractors(correct,pos,n);why='The book is on top of the desk, so “on” is correct.'
  elif mode==2:correct='in';p=f'{name} finds crayons inside the pencil case. Which word tells where they are?';wrong=distractors(correct,pos,n);why='“In” means inside the pencil case.'
  elif mode==3:correct='next to';p=f'{name} sees a chair beside the desk. Which phrase best describes its position?';wrong=distractors(correct,pos,n);why='“Next to” means beside.'
  elif mode==4:correct='look';p=f'{name} has closed their eyes during a picture game. Which instruction asks them to use their eyes?';wrong=distractors(correct,commands,n);why='“Look” asks the child to use their eyes and see.'
  else:correct='sit down';p=f'After standing for a movement song, {name} is told to take a seat. What instruction means that?';wrong=distractors(correct,commands,n);why='“Sit down” asks someone to take a seat.'
  add(5,n,p,correct,wrong,why)
 else:
  k=n-61;mode=k%8
  if mode==0:
   correct='Open your book, then point to the picture.';p=f'{name} must first make the book ready and then show one picture with a finger. Which two-step instruction has the right order?';wrong=['Point to the picture, then close the book.','Sit down, then raise your hand.','Close your book, then listen.'];why='The page must be opened before the child can point to a picture in it.'
  elif mode==1:
   correct='The ball is under the chair.';p=f'{name} finds a ball below the chair seat. Which sentence gives its position?';wrong=['The ball is on the chair.','The ball is in the chair.','The ball is next to the chair.'];why='Below the seat is “under the chair,” not on, in, or beside it.'
  elif mode==2:
   correct='Raise your hand, then answer.';p=f'{name} wants to answer politely. The class rule is: show you want a turn before speaking. What should {name} do first?';wrong=['Answer, then raise a hand.','Close the book, then stand up.','Point to the door, then sit down.'];why='The rule says to show that you want a turn before speaking, so raise a hand first.'
  elif mode==3:
   correct='The pencil is in the bag.';p=f'{name} puts a pencil inside the bag. Which sentence matches the clue exactly?';wrong=['The pencil is on the bag.','The pencil is under the bag.','The pencil is next to the bag.'];why='“Inside” matches the position word “in.”'
  elif mode==4:
   correct='Stand up, then sit down.';p=f'{name} plays a movement game: everyone starts seated, stands up for a turn, and sits down at the end. Which order fits?';wrong=['Sit down, then stand up.','Open a book, then close the door.','Listen, then point to a pencil.'];why='The game begins with everyone seated, asks them to stand, and ends with them sitting again.'
  elif mode==5:
   correct='The book is next to the bag.';p=f'{name} places a book and bag side by side. They do not touch the top of each other. Which sentence fits?';wrong=['The book is in the bag.','The book is under the bag.','The book is on the bag.'];why='Side by side is “next to.”'
  elif mode==6:
   correct='Close your book, then listen.';p=f'{name} finishes a storybook. The teacher will now explain a new game. Which two instructions should come in that order?';wrong=['Listen, then close your book.','Raise your hand, then open the door.','Stand up, then close your eyes.'];why='First finish the book by closing it; then listen to the new instructions.'
  else:
   correct='Point to the door, then sit down.';p=f'{name} must show the door without leaving the chair area and then return to a seat. Which two commands fit?';wrong=['Sit down, then point to the door.','Open the door, then run outside.','Raise your hand, then close your book.'];why='The requested order is to point first and sit down afterward; the other first steps do not match.'
  add(5,n,p,correct,distractors(correct,wrong,n) if len(wrong)>=3 else wrong,why)

def topic6(n):
 name=NAMES[(n*11+2)%len(NAMES)];animal=ANIMALS[(n*3+1)%len(ANIMALS)]
 if n<=30:
  if n<=12:
   target=ANIMALS[(n*3+2)%len(ANIMALS)];pool=[target]+animal_distractors(target,n);pool=pool[:4];pool=pool[n%4:]+pool[:n%4];img=save_cards(6,n,'Animals around us',[(x,['orange','brown','yellow','blue'][i%4],'') for i,x in enumerate(pool)],'Look at the animal pictures.')
   idx=pool.index(target);correct=f'Picture {"ABCD"[idx]}';wrong=[f'Picture {"ABCD"[x]}' for x in range(4) if x!=idx];animal_name='a small wild bird' if target=='bird' else 'a '+target;p=f'{name} looks at the animal cards. Which picture shows {animal_name}?';why=f'Picture {"ABCD"[idx]} shows the {target}.';add(6,n,p,correct,wrong,why,img);return
  mode=n%6
  if mode==0:correct='cat';p=f'{name} hears “meow” from a pet near the door. Which animal could make that sound?';wrong=animal_distractors(correct,n);why='A cat commonly says “meow.”'
  elif mode==1:correct='fish';p=f'{name} watches a pet swim in a bowl of water. It has fins. What is it?';wrong=animal_distractors(correct,n);why='A fish has fins and swims in water.'
  elif mode==2:correct='rabbit';p=f'{name} sees a small animal with long ears hopping by. Which word fits?';wrong=animal_distractors(correct,n);why='Long ears and hopping are clues for a rabbit.'
  elif mode==3:correct='duck';p=f'{name} sees a bird paddle across the pond and say “quack.” Which animal is it?';wrong=animal_distractors(correct,n);why='A duck can swim and makes a “quack” sound.'
  elif mode==4:correct='dog';p=f'{name} hears a pet give a friendly “woof” and sees its tail wag. What is the pet?';wrong=animal_distractors(correct,n);why='A dog may bark “woof” and wag its tail.'
  else:correct='bird';p=f'{name} hears a small wild bird chirp from a tree branch. Which word names the animal?';wrong=animal_distractors(correct,n);why='The clue describes a bird with wings in a tree.'
  add(6,n,p,correct,wrong,why)
 elif n<=60:
  k=n-31;mode=k%6
  if mode==0:correct='cow';p=f'{name} visits a farm where one animal says “moo.” Which animal is it?';wrong=animal_distractors(correct,n);why='A cow says “moo,” the sound described in the farm clue.'
  elif mode==1:correct='chicken';p=f'{name} hears a farm bird cluck. It lays eggs and has two legs. Which animal is it?';wrong=animal_distractors(correct,n);why='A chicken is a farm bird that lays eggs.'
  elif mode==2:correct='butterfly';p=f'{name} sees a colourful insect with wings visiting a flower. What is it?';wrong=animal_distractors(correct,n);why='A butterfly has wings and often visits flowers.'
  elif mode==3:correct='rabbit';p=f'{name} spots an animal with two long ears hopping beside a tree. What is it?';wrong=animal_distractors(correct,n);why='Long ears and hopping identify a rabbit.'
  elif mode==4:correct='bird';p=f'{name} points to a small wild bird perched in the garden. Which word names it?';wrong=animal_distractors(correct,n);why='The small wild bird perched in the garden matches the clue.'
  else:correct='dog';p=f'The family pet fetches a ball when {name} calls. Which animal is the pet?';wrong=animal_distractors(correct,n);why='Fetching a ball when called is a familiar action for a dog.'
  add(6,n,p,correct,wrong,why)
 else:
  k=n-61;mode=k%8
  if mode==0:correct='fish';p=f'{name} reads three clues: it lives in water, uses fins, and does not walk on legs. Which word fits all three?';wrong=animal_distractors(correct,n);why='A fish lives in water and uses fins to swim; it does not walk on legs.'
  elif mode==1:correct='duck';p=f'{name} hears a pond animal say “quack.” It has feathers, walks on two legs, and swims. Which is it?';wrong=animal_distractors(correct,n);why='A duck is a feathered bird that swims and quacks.'
  elif mode==2:correct='cow';p=f'{name} hears a farm animal say “moo” and sees it give milk. It is not a pet cat or dog. Name it.';wrong=animal_distractors(correct,n);why='The sound and farm clue point to a cow.'
  elif mode==3:correct='butterfly';p=f'{name} watches an insect visit a flower. It has colourful wings and is not a bird. What is it?';wrong=animal_distractors(correct,n);why='A butterfly has colourful wings and visits flowers; it is an insect, not a bird.'
  elif mode==4:correct='rabbit';p=f'{name} reads the clues “long ears, hops, and does not say meow.” Which animal fits?';wrong=animal_distractors(correct,n);why='The long ears and hopping identify a rabbit; “meow” belongs to a cat.'
  elif mode==5:correct='chicken';p=f'{name} sees a farm bird with a comb that lays eggs. It does not say “quack.” Which specific farm animal is it?';wrong=animal_distractors(correct,n);why='A chicken is the farm bird. The “quack” clue would point to a duck.'
  elif mode==6:correct='dog';p=f'{name} has a pet. It barks, wags its tail, and can fetch a ball. Which animal is described?';wrong=animal_distractors(correct,n);why='Barking, tail-wagging, and fetching are clues for a dog.'
  else:correct='bird';p=f'{name} hears a small wild animal chirp from a tree. It is not a butterfly. Which word names it?';wrong=animal_distractors(correct,n);why='A small winged animal that chirps and sits in a tree is a bird.'
  add(6,n,p,correct,wrong,why)

def story_board(topic,n,story):
 im,d=canvas(topic,n,'A small story','Look at the three moments from left to right.')
 for i,(icon_name,caption,color) in enumerate(story):
  x=65+i*315;d.rounded_rectangle((x,165,x+275,500),radius=24,fill=['#eaf4ff','#fff3df','#eaf7ec'][i],outline='#c1c9d4',width=3);d.ellipse((x+113,180,x+163,230),fill='#fff',outline='#284b63',width=3);d.text((x+130,186),'ABC'[i],fill='#173544',font=ImageFont.truetype(BOLD,24));icon(d,icon_name,x+138,330,90,color);d.text((x+28,435),caption,fill='#29485a',font=ImageFont.truetype(BOLD,20))
 p=OUT/TOPICS[topic-1][0]/'gambar'/f'{topic:02d}-{n:03d}.png';p.parent.mkdir(parents=True,exist_ok=True);im.save(p,'PNG',optimize=True);image_hashes[p.name]=hashlib.sha256(p.read_bytes()).hexdigest();return p.name

STORIES=[
 ('Luna plants a seed. She gives it water. A small flower grows.',[('seed','plant','green'),('water','water','blue'),('flower','flower','pink')],['plant','water','flower']),
 ('Ben opens a book. He reads a page. He puts the book away.',[('book','open','red'),('book','read','blue'),('book','put away','brown')],['open book','read','put away']),
 ('Mia washes her hands. She eats a snack. She puts the plate away.',[('wash','wash hands','blue'),('apple','eat snack','red'),('plate','put plate away','yellow')],['wash hands','eat','put plate away']),
 ('Ari takes out a ball. He plays in the yard. He puts the ball in his bag.',[('ball','take out ball','green'),('ball','play','red'),('bag','put in bag','blue')],['take ball','play','put in bag']),
 ('Nina sees a bird. She watches it fly. She waves goodbye.',[('bird','see bird','yellow'),('bird','watch it fly','blue'),('bird','wave goodbye','pink')],['see bird','watch fly','wave']),
 ('Rafi takes a pencil. He draws a star. He shows the picture to a friend.',[('pencil','take pencil','yellow'),('star','draw star','blue'),('friend','show picture','green')],['take pencil','draw','show']),
 ('Zoe finds a toy. She plays with it. She puts it back on the shelf.',[('ball','find toy','yellow'),('ball','play','red'),('shelf','put on shelf','purple')],['find toy','play','put away']),
 ('Dio hears the school bell. He closes his book. He walks to the door.',[('bell','hear bell','yellow'),('book','close book','blue'),('door','walk to door','brown')],['hear bell','close book','walk']),
 ('Tara sees a thirsty plant. She fills a cup. She waters the plant.',[('flower','see plant','pink'),('cup','fill cup','blue'),('water','water plant','green')],['see plant','fill cup','water']),
 ('Leo puts on his shoes. He goes outside. He comes home with his ball.',[('shoe','put on shoes','brown'),('house','go outside','orange'),('house','come home','blue')],['put on shoes','go outside','come home']),
]

def topic7(n):
 k=n-1;story,frames,steps=STORIES[k%len(STORIES)];first,middle,last=steps;story_clean=story.rstrip(' .');name=NAMES[(n*3+1)%len(NAMES)]
 if n<=30:
  mode=n%6
  if n<=12:
   img=story_board(7,n,frames);correct=first if mode in (0,3) else middle if mode in (1,4) else last
   prompts=[f'In the three-picture story “{story_clean}”, which action comes first?',f'What action follows the opening picture in “{story_clean}”?',f'Which action is shown in the final picture of “{story_clean}”?',f'Look at “{story_clean}”. Which event starts the story?',f'The opening picture has “{first}” as its caption. Which action is in the next picture?',f'The first two captions are “{first}” and “{middle}.” Which action belongs in the last picture?']
   p=prompts[mode];why=f'The pictures show {first}, then {middle}, and finally {last}.';wrong=distractors(correct,[first,middle,last,'sing a song','go to sleep','eat lunch'],n);add(7,n,p,correct,wrong,why,img);return
  if mode==0:correct=first;p=f'Which event starts the story “{story_clean}”?';wrong=distractors(correct,[middle,last,'go to sleep','eat lunch','run home'],n);why=f'The opening event is “{first}.”'
  elif mode==1:correct=middle;p=f'The story starts with “{first}.” Which event comes next?';wrong=distractors(correct,[first,last,'go to school','play a song'],n);why=f'After “{first},” the next event is “{middle}.”'
  elif mode==2:correct=last;p=f'After “{first}” and “{middle},” which event comes last?';wrong=distractors(correct,[first,middle,'go to sleep','eat an apple'],n);why=f'The story ends with “{last}.”'
  elif mode==3:correct=first;p=f'A friend retells “{story_clean}”. Which event belongs at the beginning?';wrong=distractors(correct,[middle,last,'come home','sing a song'],n);why=f'The first event is “{first}.”'
  elif mode==4:correct=middle;p=f'Which event follows “{first}” in the story?';wrong=distractors(correct,[first,last,'close the door','wave hello'],n);why=f'The event after “{first}” is “{middle}.”'
  else:correct=last;p=f'The first scenes show “{first},” then “{middle}.” Which action comes last?';wrong=distractors(correct,[first,middle,'start again','open a window'],n);why=f'The final scene shows “{last},” completing the story.'
  add(7,n,p,correct,wrong,why)
 elif n<=60:
  mode=(n-31)%6
  if mode==0:correct=middle;p=f'The story begins with “{first}.” Which event should come next?';wrong=distractors(correct,[first,last,'meet a teacher','go to bed'],n);why=f'The event after “{first}” is “{middle}.”'
  elif mode==1:correct=last;p=f'Which event shows that the story “{story_clean}” has reached its ending?';wrong=distractors(correct,[first,middle,'start the story','ask a question'],n);why=f'The last event is “{last},” after the other two actions.'
  elif mode==2:correct=first;p=f'A friend wants to retell “{story_clean}” in order. Which event belongs at the beginning?';wrong=distractors(correct,[middle,last,'the last action','a new story'],n);why=f'The beginning is “{first}.”'
  elif mode==3:correct='after';p=f'{name} fills a cup, then waters a plant. Which word tells that watering happens later?';wrong=distractors(correct,['before','under','blue'],n);why='The cup is filled first; watering happens after that.'
  elif mode==4:correct='before';p=f'{name} closes a book, then puts it away. Which word tells that closing happens earlier?';wrong=distractors(correct,['after','on','green'],n);why='“Before” tells us that closing the book comes earlier.'
  else:correct=middle;p=f'The story starts with “{first}” and ends with “{last}.” Which event belongs in the middle?';wrong=distractors(correct,[first,last,'a different story','good morning'],n);why=f'The missing event is “{middle},” between the opening and ending.'
  add(7,n,p,correct,wrong,why)
 else:
  mode=(n-61)%8
  if mode==0:
   correct=f'{first} → {middle} → {last}';p=f'{name} retells the three events in “{story_clean}”. Which order puts them in the right sequence?';wrong=[f'{middle} → {first} → {last}',f'{last} → {middle} → {first}',f'{first} → {last} → {middle}'];why=f'The story goes from “{first}” to “{middle}” and ends with “{last}.”'
  elif mode==1:
   correct=middle;p=f'The story opens with “{first}” and ends with “{last}.” Which event belongs between them?';wrong=distractors(correct,[first,last,'a new character','a different ending'],n);why=f'The event between the beginning and ending is “{middle}.”'
  elif mode==2:
   correct=first;p=f'The middle event is “{middle}.” What happened just before it?';wrong=distractors(correct,[middle,last,'a different event'],n);why=f'“{first}” happens before the middle event “{middle}.”'
  elif mode==3:
   correct=middle;p=f'The opening action is “{first}”; the ending is “{last}.” Which event connects those two moments?';wrong=distractors(correct,[first,last,'a new beginning','a different ending'],n);why=f'“{middle}” is between “{first}” and “{last}.”'
  elif mode==4:
   correct=first;p=f'The ending is “{last},” and the event before it is “{middle}.” What began the story?';wrong=distractors(correct,[middle,last,'a song','a question'],n);why=f'The opening action is “{first}.”'
  elif mode==5:
   correct='water the plant';p=f'{name} sees a thirsty plant and fills a cup. What should happen next?';wrong=['put the empty cup away','pick the flower before watering','close a book'];why='The child has filled the cup, so the next helpful action is to water the plant.'
  elif mode==6:
   chants=[('Clap your hands','Stamp your feet'),('Tap your knees','Wave hello'),('Turn around','Clap twice'),('Touch your head','Touch your toes'),('March in place','Wave your hands')];repeat,other=chants[(n//8)%len(chants)];correct=repeat;p=f'{name} hears a class chant: “{repeat}, {other}, {repeat}.” Which action is repeated?';wrong=[other,'Sit down','Open your book'];why=f'“{repeat}” appears at the start and end of the chant, so that is the repeated action.'
  else:
   correct=middle;p=f'The story goes “{first},” then “{middle},” then “{last}.” Which event happens between the opening and ending?';wrong=distractors(correct,[first,last,'a different event'],n);why=f'“{middle}” comes after “{first}” and before “{last}.”'
  add(7,n,p,correct,wrong,why)

def topic8(n):
 name=NAMES[(n*7+4)%len(NAMES)];fruit=['apples','bananas','mangoes','oranges','grapes','watermelons'][n%6];toy=['a ball','a book','a kite','a doll','a puzzle','a train'][n%6];activity=['draw','sing','run','read','swim','dance'][n%6]
 if n<=30:
  mode=n%6
  if mode==0:correct='My name is '+name+'.';p=f'A classmate smiles and asks, “Who are you?” Which sentence can {name} use?';wrong=distractors(correct,['I am fine.','Goodbye.','I like '+fruit+'.'],n);why='“My name is ...” tells a person the speaker’s name.'
  elif mode==1:correct='I like '+fruit+'.';p=f'{name} enjoys eating '+fruit+'. Which sentence shares that preference?';wrong=distractors(correct,['I am '+str(n%10+1)+' years old.','My name is '+name+'.','I can close the door.'],n);why='The sentence “I like ...” tells what the speaker enjoys.'
  elif mode==2:correct='I can '+activity+'.';p=f'{name} knows how to {activity}. What can {name} say?';wrong=distractors(correct,['I like '+fruit+'.','I am fine.','My name is '+name+'.'],n);why='“I can ...” tells about an ability; the given ability is to '+activity+'.'
  elif mode==3:correct='I am '+str(n%6+5)+' years old.';p=f'{name} is {n%6+5}. Which sentence tells {name}’s age?';wrong=distractors(correct,['I like '+fruit+'.','My name is '+name+'.','I am happy.'],n);why='“I am ... years old” is used to tell someone’s age.'
  elif mode==4:correct='What is your name?';p=f'{name} wants to learn a new classmate’s name. Which question should {name} ask?';wrong=distractors(correct,['How are you?','How old are you?','Goodbye.'],n);why='“What is your name?” asks someone to share a name.'
  else:correct='I am fine, thank you.';p=f'A friend asks {name}, “How are you?” {name} feels well. Choose the reply.';wrong=distractors(correct,['My name is '+name+'.','I like '+fruit+'.','I can '+activity+'.'],n);why='The question asks about a feeling; “I am fine, thank you” answers it politely.'
  add(8,n,p,correct,wrong,why)
 elif n<=60:
  k=n-31;mode=k%6
  if mode==0:correct='I like '+fruit+'.';p=f'In a short introduction, {name} says a favourite food is '+fruit+'. Which line belongs in the “things I like” part?';wrong=distractors(correct,['I can '+activity+'.','I am '+str(k%8+3)+' years old.','My name is '+name+'.'],n);why='The line about liking '+fruit+' tells a preference, not a name, age, or ability.'
  elif mode==1:correct='I can '+activity+'.';p=f'{name} tells the class about a skill. {name} can '+activity+'. Which sentence shares the skill?';wrong=distractors(correct,['I like '+fruit+'.','I am happy.','My name is '+name+'.'],n);why='“I can ...” communicates an ability, and the skill in the prompt is to '+activity+'.'
  elif mode==2:correct='What do you like?';p=f'{name} wants to ask a friend about favourite food, not the friend’s name or age. Which question fits?';wrong=distractors(correct,['What is your name?','How old are you?','How are you?'],n);why='“What do you like?” asks about a preference.'
  elif mode==3:correct='I like '+toy+'.';p=f'{name} plays with '+toy+' every day and wants to say so in English. Pick the sentence.';wrong=distractors(correct,['I can '+activity+'.','I am '+str(k%8+3)+' years old.','Good morning.'],n);why='“I like ...” tells what the speaker enjoys; here it is '+toy+'.'
  elif mode==4:correct='I am '+str(k%8+3)+' years old.';p=f'{name} is '+str(k%8+3)+' years old. Which answer would fit “How old are you?”';wrong=distractors(correct,['I am fine, thank you.','I like '+fruit+'.','My name is '+name+'.'],n);why='The question “How old are you?” needs the age sentence.'
  else:correct='I can read.';p=f'{name} can read a short book. Which sentence describes that ability?';wrong=distractors(correct,['I like books.','I am a book.','What is your name?'],n);why='“I can read” says the child is able to read; liking a book is a different idea.'
  add(8,n,p,correct,wrong,why)
 else:
  k=n-61;mode=k%8
  if mode==0:correct='Hello, my name is '+name+'. I like '+fruit+'.';p=f'{name} must greet a new friend, say a name, and share a favourite food. Which two-sentence introduction does all three?';wrong=['Goodbye. I can '+activity+'.','My name is '+name+'. I am fine.','How old are you? I like '+toy+'.'];why='The answer begins with a greeting and name, then shares a preference.'
  elif mode==1:correct='What do you like?';p=f'{name} already knows a friend’s name and age. {name} wants to know the friend’s favourite thing. Which question is still useful?';wrong=['What is your name?','How old are you?','Goodbye!'];why='The friend’s name and age are known, so the remaining question asks about a preference.'
  elif mode==2:correct='I can sing, but I like to draw.';p=f'{name} can sing and enjoys drawing. Which line tells one ability and one preference?';wrong=['I like sing and can draw.','My name is sing.','I am fine, thank you.'];why='“I can sing” tells an ability, while “I like to draw” tells a preference.'
  elif mode==3:correct='How are you?';p=f'{name} has introduced themself and said their age. Now {name} wants to ask about a friend’s feeling. What should {name} ask?';wrong=['What is your name?','How old are you?','What do you like?'];why='A question about a feeling is “How are you?”; name, age, and likes are different information.'
  elif mode==4:correct='My name is '+name+'. I am '+str(k%8+3)+' years old.';p=f'{name} wants to tell a new friend both a name and an age. Which pair of sentences includes both facts?';wrong=['I like '+fruit+'. I can '+activity+'.','How are you? What do you like?','Goodbye. I am fine.'];why='The first sentence gives the name and the second tells the age.'
  elif mode==5:correct='I like '+toy+'.';p=f'{name} says, “I can play with {toy}. It is my favourite toy.” Which sentence gives the favourite, not the ability?';wrong=['I can play with '+toy+'.','My name is '+name+'.','I am fine.'];why=f'“I like {toy}” states a preference; “I can play” states an ability.'
  elif mode==6:correct='I am fine, thank you. What do you like?';p=f'{name} answers “How are you?” and then asks a friend about a favourite. Which reply-and-question pair fits?';wrong=['My name is '+name+'. Goodbye.','I like '+fruit+'. How old are you?','I can '+activity+'. What is your name?'];why='The first sentence answers a feeling question; the second asks about a preference.'
  else:correct='I can '+activity+'.';p=f'{name} likes {fruit}, but the teacher asks what {name} is able to do. Which answer mentions an ability?';wrong=['I like '+fruit+'.','My name is '+name+'.','I am happy.'];why='“I can ...” tells an ability, while the other lines give a preference, name, or feeling.'
  add(8,n,p,correct,wrong,why)

def write_outputs():
 generators=[topic1,topic2,topic3,topic4,topic5,topic6,topic7,topic8]
 for topic,generate in enumerate(generators,1):
  for n in range(1,101):generate(n)
 if len(items)!=800:raise ValueError(f'expected 800 questions, got {len(items)}')
 headers=['mapel','kelas','tingkat','soal','a','b','c','d','kunci','bahasan','gambar','kesulitan']
 by_topic={t:[] for t in range(1,9)}
 for item in items:by_topic[item['topic']].append(item)
 for t,rows in by_topic.items():
  folder=OUT/TOPICS[t-1][0];folder.mkdir(parents=True,exist_ok=True)
  csv_path=folder/'impor.csv'
  with csv_path.open('w',encoding='utf-8-sig',newline='') as f:
   w=csv.DictWriter(f,fieldnames=headers,quoting=csv.QUOTE_MINIMAL);w.writeheader()
   for x in rows:
    w.writerow({'mapel':'bahasa-inggris','kelas':'sd_1','tingkat':'basic','soal':x['prompt'],'a':x['options'][0],'b':x['options'][1],'c':x['options'][2],'d':x['options'][3],'kunci':x['key'],'bahasan':x['explanation'],'gambar':x['image'],'kesulitan':x['band']})
  counts={k:sum(x['band']==k for x in rows) for k in ('mudah','sedang','susah')}
  refs=sorted({x['image'] for x in rows if x['image']})
  audit={'topic':TOPICS[t-1][1],'semester':TOPICS[t-1][2],'question_count':len(rows),'difficulty_counts':counts,'image_count':len(refs),'image_files':refs,'unique_prompts':len({re.sub(r'\W+',' ',x['prompt'].lower()).strip() for x in rows}),'all_options_distinct':all(len(set(o.casefold() for o in x['options']))==4 for x in rows),'all_keys_valid':all(x['key'] in 'ABCD' for x in rows),'all_explanations_present':all(len(x['explanation'])>=18 for x in rows),'references_found':all((folder/'gambar'/x).is_file() for x in refs)}
  (folder/'audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
  readme=f'''# {TOPICS[t-1][1]} — Bahasa Inggris kelas 1 SD

Semester {TOPICS[t-1][2]}. Berkas `impor.csv` memuat 100 soal pilihan ganda: 30 mudah, 30 sedang, dan 40 sulit. Kolom menggunakan kode mapel/kelas pada format impor Project Pintar. Tingkat “sulit” adalah tantangan penalaran internal, bukan klaim sertifikasi lomba.

## Isi folder

1. `impor.csv` — soal, empat pilihan, kunci, pembahasan, tingkat, dan nama gambar.
2. `gambar/` — gambar PNG yang dirujuk kolom `gambar` dan penanda `[GAMBAR: nama.png]` pada naskah.
3. `audit.json` — jumlah soal dan pemeriksaan struktur otomatis.

## Catatan pembelajaran

1. Bahasa Inggris pada kelas 1 merupakan pengayaan pilihan sesuai kesiapan satuan pendidikan. Jika diajarkan pada Fase A, materinya berfokus pada pengenalan bahasa dan komunikasi lisan yang menyenangkan serta kontekstual.
2. Kosakata, ujaran, dan kalimat dijaga tetap pendek dan dekat dengan pengalaman anak kelas 1. Soal sulit menambah tantangan melalui petunjuk, urutan, pengamatan, dan penalaran dalam lingkup bahasa tersebut; bukan dengan tata bahasa atau kosakata tingkat lanjut.
3. Pilihan ganda dapat memeriksa pemahaman kata dan ungkapan, tetapi tidak menggantikan praktik mendengar, berbicara, dan memberi respons lisan.
4. Soal ditulis khusus untuk bank ini. Ilustrasi dibuat untuk naskah ini dan tidak menyalin gambar buku.

## Rujukan

1. [Capaian Pembelajaran, Keputusan BSKAP 046/H/KR/2025 Lampiran II](https://kurikulum.kemendikdasmen.go.id/file/1753929861_manage_file.pdf).
2. [Panduan Mata Pelajaran Bahasa Inggris 2025](https://repositori.kemendikdasmen.go.id/33628/1/3.%20Final%20Panduan%20Mata%20Pelajaran%20Bahasa%20Inggris_12_09_2025_Revisi%203.pdf), khususnya keterangan bahwa Bahasa Inggris diwajibkan mulai Fase B, sedangkan Fase A dapat diajarkan bila sekolah siap dan difokuskan pada pengenalan serta kemampuan lisan.
3. [Ketentuan masa transisi Bahasa Inggris SD](https://pusatinformasi.rumahpendidikan.kemendikdasmen.go.id/hc/id/articles/55607998287001-Apa-itu-Program-Program-Pengembangan-Kompetensi-Guru-Sekolah-Dasar-Mengajar-Bahasa-Inggris-PKGSD-MBI): pilihan sampai tahun ajaran 2026/2027 dan wajib mulai 2027/2028.
4. [Direktorat Sekolah Dasar — contoh modul ajar Fase A kelas 1](https://ditsd.kemendikdasmen.go.id/direktori/modul-dan-panduan): My Classroom, Let's Do It, Let's Answer the Color, dan Classroom Instruction.
'''
  (folder/'README.md').write_text(readme,encoding='utf-8')
 rootread=['# Bank soal Bahasa Inggris — Kelas 1 SD','', 'Bank ini berisi delapan topik pengayaan kelas 1, 100 soal per topik (800 soal seluruhnya). Tiap topik memuat 30 soal mudah, 30 sedang, dan 40 sulit. “Sulit” menunjukkan penalaran lebih menantang dalam cakupan anak kelas 1; bukan klaim lomba resmi.','', 'Bahasa Inggris kelas 1 berada di Fase A dan bersifat pilihan sesuai kesiapan sekolah. Jika diberikan, fokusnya pengenalan bahasa dan komunikasi lisan yang menyenangkan. Rincian ruang lingkup dan sumber terdapat di README setiap topik.','', '## Topik', '']
 for i,(slug,title,sem) in enumerate(TOPICS,1):rootread.append(f'{i}. [{title} — Semester {sem}]({slug}/README.md) · 100 soal')
 rootread += ['', '## Berkas', '', 'Setiap folder topik berisi `impor.csv`, `audit.json`, `README.md`, dan folder `gambar/` bila topik menggunakan ilustrasi.', '']
 (OUT/'README.md').write_text('\n'.join(rootread),encoding='utf-8')
 all_images=sorted(OUT.rglob('gambar/*.png'))
 expected={x['image'] for x in items if x['image']}
 if len(items)!=800 or len(all_images)!=len(expected):raise ValueError(f'image inventory mismatch: {len(all_images)} vs {len(expected)}')
 missing=[x for x in expected if not any(p.name==x for p in all_images)]
 if missing:raise ValueError('missing images '+str(missing[:5]))
 for i in range(1,9):
  rows=by_topic[i]
  if len(rows)!=100 or [sum(x['band']==b for x in rows) for b in ('mudah','sedang','susah')]!=[30,30,40]:raise ValueError('difficulty distribution mismatch '+str(i))
 print(json.dumps({'topics':8,'questions':len(items),'difficulty_per_topic':{'mudah':30,'sedang':30,'susah':40},'images':len(all_images),'output':str(OUT)},ensure_ascii=False))

if __name__=='__main__':write_outputs()

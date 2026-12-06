"""Original abstract toy-board diagrams, not a map of any real place."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-230';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/bahasa-inggris/06-petunjuk-arah-sederhana'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=25,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=5)
def base(title,h=610,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'eng3-06.txt').read_text().splitlines()}
def save(nums,tag,im,desc):
 name=f'revisi-eng3-arah-{tag.lower()}-v{2 if tag=="panah-GH" else 1}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest()
 for n in nums:cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)
im,d=base('Three word cards',400)
for i,(t,c)in enumerate([('SHOP',blue),('BANK',green),('CAFE',warm)]):
 x=45+i*350;rr(d,(x,140,x+310,300),c,25);label(d,x+155,220,t,35)
save([9],'kartu',im,'Three lexicon cards, left SHOP, middle BANK, right CAFE.')
im,d=base('Compass directions',630)
x,y=550,322
d.line((x,y-200,x,y+200),fill='#66899e',width=9);d.line((x-200,y,x+200,y),fill='#66899e',width=9)
# short arrow heads at all cardinal ends
for a,b in [(0,-1),(1,0),(0,1),(-1,0)]:
 xx=x+200*a;yy=y+200*b
 d.polygon([(xx,yy),(xx-34*a+20*b,yy-34*b-20*a),(xx-34*a-20*b,yy-34*b+20*a)],fill=ink)
d.ellipse((x-13,y-13,x+13,y+13),fill=ink)
label(d,x,y-241,'NORTH',30);label(d,x+280,y,'?',45);label(d,x,y+245,'SOUTH',29);label(d,x-280,y,'WEST',29)
save([18],'kompas',im,'North up, South down, West left, east unknown question mark right, centre.')
nodes={a:(267+(i%3)*275,145+(i//3)*180)for i,a in enumerate('ABCDEFGHI')}
edges=[(a,b)for i,a in enumerate('ABCDEFGHI')for j,b in enumerate('ABCDEFGHI')if j>i and abs(i%3-j%3)+abs(i//3-j//3)==1]
def board(tag,nums,mode,desc):
 im,d=base('Papan permainan huruf',780 if mode=='oneway' else 730)
 # Compass legend fixed coordinates (not a real site)
 label(d,945,128,'NORTH',24);d.line((945,220,945,151),fill=ink,width=6);d.polygon([(945,145),(928,170),(962,170)],fill=ink)
 for a,b in edges:
  if mode=='noE' and 'E'in(a,b):continue
  if mode=='noDA' and {a,b}=={'D','A'}:continue
  d.line((*nodes[a],*nodes[b]),fill='#8faab8',width=10)
 for a,(x,y)in nodes.items():
  if a=='E'and mode=='noE':
   rr(d,(x-55,y-42,x+55,y+42),'#e2e5e7',13);label(d,x,y,'E ×',30,'#6d7880')
  else:
   rr(d,(x-55,y-42,x+55,y+42),blue,13);label(d,x,y,a,36)
 if mode=='oneway':
  # add arrow on G-H midpoint, explicitly label only this particular connector
  ax,ay=nodes['G'];bx,by=nodes['H'];mx=(ax+bx)//2
  d.polygon([(mx+24,ay),(mx-13,ay-14),(mx-13,ay+14)],fill='#b65b3c')
  label(d,mx,ay+47,'G → H',22,'#9b4b34')
 if mode=='noDA':
  x,y=nodes['A'];_,yy=nodes['D'];label(d,x,(y+yy)//2,'×',37,'#b65b3c')
 footer={'normal':'Setiap garis menghubungkan dua titik. Semua garis dua arah.','noE':'E tidak dipakai pada ronde ini. Garis lainnya dua arah.','noDA':'Garis D–A dihapus. Garis lainnya dua arah.','oneway':'Panah G → H hanya satu arah. Garis lainnya dua arah.'}[mode]
 label(d,550,610 if mode=='oneway' else 570,'Atas = north • kanan = east • bawah = south • kiri = west',24)
 label(d,550,662 if mode=='oneway' else 622,footer,24)
 label(d,550,714 if mode=='oneway' else 674,'Ini papan permainan abstrak, bukan peta tempat.',21)
 save(nums,tag,im,desc)
board('papan',[14,32,41,54,73,77,89,93],'normal','Abstract letter grid A B C / D E F / G H I. Unit connections north/east/south/west, all bidirectional.')
board('tanpa-E',[61,70,80,95,98,100],'noE','Same toy grid E crossed out and four incident edges absent, other connections two-way.')
board('tanpa-DA',[65],'noDA','Same toy grid connector D–A absent with cross mark; all other connections bidirectional.')
board('panah-GH',[85],'oneway','Same toy grid G-to-H arrow and label, only that edge directed; others bidirectional.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='230',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='230',cards=cards),ensure_ascii=False,indent=2)+'\n')
print('files',len(files),'references',len(cards))

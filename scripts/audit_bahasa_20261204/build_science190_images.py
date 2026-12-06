"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-190';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/pengayaan-sains-olimpiade-ipa/06-bunyi-dan-getaran';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'science2-06.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sains2-bunyi-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)



def rows(title,datasets):
 im,d=base(245+len(datasets)*103,title)
 n=len(datasets[0][1]);w=920/n
 for i in range(n):
  x=int(200+(i+.5)*w);text(d,x,114,str(i+1),25)
 for i,(lab,seq) in enumerate(datasets):
  y=158+i*103;text(d,95,y+42,lab,27)
  for j,k in enumerate(seq):
   x=int(200+(j+.5)*w);card(d,(int(x-w/2+4),y,int(x+w/2-4),y+87),'white')
   d.ellipse((x-24,y+20,x+24,y+68),fill='#336b94' if k else 'white',outline='#336b94',width=5)
 return im
save(65,rows('Tanda nada pada dua lembar',[('A',[1,1,0,1,1,0]),('B',[0,1,1,0,1,1])]),'A positions 1,2,4,5; B 2,3,5,6; union six intersection two.')
save(74,rows('Pola simbol musik',[('Pola',[1,0,1,0])]),'Four symbols filled empty filled empty; triple print with one error yields 5 filled,7 empty.')
save(77,rows('Dua deret simbol',[('A',[1,1,0,1,1,0]),('B',[1,0,1,0,1,0])]),'Both empty only sixth position.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='190',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='190',cards=cards),ensure_ascii=False,indent=2)+'\n')

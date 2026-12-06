"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-192';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/pengayaan-sains-olimpiade-ipa/08-data-pengamatan-dan-kesimpulan';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'science2-08.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sains2-data-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)



def table(title,headers,data,subtitle=None):
 extra=45 if subtitle else 0
 im,d=base(165+len(data)*100+extra,title);xs=[int(1160*(i+.5)/len(headers))for i in range(len(headers))]
 if subtitle:text(d,580,86,subtitle,23)
 for x,lab in zip(xs,headers):text(d,x,108+extra,lab,24)
 for i,row in enumerate(data):
  y=145+extra+i*100;card(d,(25,y,1135,y+85),blue)
  for x,val in zip(xs,row):text(d,x,y+43,str(val),27)
 return im
def filled(d,x,y,k,r=24):
 d.ellipse((x-r,y-r,x+r,y+r),fill='#397b66' if k else '#ffffff',outline='#397b66',width=4)
def checkrows(title,counts,subtitle,labels='PQR'):
 im,d=base(195+len(counts)*115,title);text(d,580,87,subtitle,22)
 for i,(lab,n)in enumerate(zip(labels,counts)):
  y=125+i*115;card(d,(30,y,1130,y+96),'white');text(d,125,y+48,lab,30)
  for j in range(6):filled(d,280+j*142,y+48,j<n,24)
 text(d,580,175+len(counts)*115,'● = keterangan sudah ada      ○ = keterangan belum tercatat',23)
 return im
save(4,table('Jumlah ilustrasi dalam koleksi',['Kelompok','Batu','Daun'],[['P','4','3'],['Q','2','5'],['R','3','4']]),'P rock count 4.')
im,d=base(350,'Legenda catatan')
for x,k,t in [(310,True,'Keterangan sudah ada'),(850,False,'Keterangan belum tercatat')]:
 card(d,(x-245,95,x+245,310),'white');filled(d,x,170,k,35);text(d,x,253,t,23)
save(8,im,'Empty circle means description unrecorded, not zero.')
save(13,checkrows('Kelengkapan enam ilustrasi',[6,5,4],'Tiap kelompok memiliki enam ilustrasi.'),'P six complete, Q five, R four.')
im,d=base(435,'Piktogram koleksi alat sains')
def lupa(d,x,y):
 d.ellipse((x-45,y-45,x+45,y+45),fill='#d8edf5',outline='#3d657c',width=6)
 d.line((x+32,y+35,x+79,y+80),fill='#3d657c',width=13)
for i,x in enumerate([290,580,870]):lupa(d,x,164)
card(d,(170,280,990,393),blue);lupa(d,280,323);text(d,635,335,'1 gambar lup = 2 lup',29)
save(18,im,'Explicit legend one magnifier picture equals two magnifiers.')
save(23,table('Kartu deskripsi dalam tiga kelompok',['Kelompok','Kartu deskripsi'],[['P','5'],['Q','4'],['R','4']]),'Q and R each four; P five.')
im,d=base(375,'Gambar batu dalam album')
for i,(lab,n) in enumerate([('P',5),('Q',2)]):
 y=100+i*116;card(d,(30,y,1130,y+104),'white');text(d,120,y+52,lab,30)
 for j in range(n):
  x=270+j*160
  d.polygon([(x-45,y+68),(x-30,y+32),(x+9,y+20),(x+42,y+48),(x+37,y+82),(x-30,y+83)],fill='#aebbd0',outline='#566b7b',width=3)
save(31,im,'Five rock icons P, two rock icons Q.')
save(35,table('Ilustrasi menurut kategori',['Kelompok','Batu','Daun'],[['P','5','2'],['Q','3','6'],['R','4','4']]),'R each four.')
save(40,table('Perbandingan jumlah ilustrasi',['Kelompok','Daun','Batu'],[['P','2','6'],['Q','6','3'],['R','4','4']]),'Q highest leaf 6; P highest rock 6.')
save(46,table('Kelengkapan label gambar',['Kelompok','Sudah lengkap','Jumlah gambar'],[['P','6','6'],['Q','3','6'],['R','5','6']]),'14 labels complete out of 18.')
save(56,table('Daftar kumulatif gambar batu',['Tahap','Sudah diberi nama'],[['1','3'],['2','5']],'Gambar yang telah diberi nama tetap terhitung.'),'Three then five; two added.')
save(61,checkrows('Daftar label ilustrasi',[6,5,4],'Tiap kelompok memiliki enam tempat label.'),'Missing P0 Q1 R2, three total.')
save(62,table('Daftar periksa halaman P',['Tahap','Jumlah halaman berbeda'],[['Awal','2'],['Tengah','5'],['Akhir','6']],'Angka menunjukkan jumlah kumulatif.'),'Cumulative 2,5,6. Final distinct six not sum thirteen.')
save(72,table('Jumlah ilustrasi menurut sumber',['Kelompok','Sumber A','Sumber B'],[['P','2','5'],['Q','3','4']]),'Q larger in A; P larger in B.')
save(81,table('Pemeriksaan halaman secara kumulatif',['Kelompok','Tahap 1','Tahap 2','Tahap 3'],[['P','5','?','6'],['Q','4','?','5'],['R','4','?','4']]),'Middle total14 with bounds yields 6,4,4 or 5,5,4.')
save(92,table('Jumlah halaman telah diperiksa',['Tahap','Jumlah kumulatif'],[['1','2'],['2','4'],['3','6']]),'No rule supplied; next value not known.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='192',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='192',cards=cards),ensure_ascii=False,indent=2)+'\n')

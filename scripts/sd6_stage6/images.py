"""Original diagrams for declared logic cases; no external art assets."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'sd5_stage12'))
from social_images import canvas,box,arrow,ft
HERE=Path(__file__).resolve().parent;OUT=HERE/'images';OUT.mkdir(exist_ok=True)
FILES={1:(1,'rantai-aturan.png'),2:(4,'peta-waktu.png'),3:(1,'kartu-tanpa-pengembalian.png'),4:(8,'bagian-dan-gabungan.png'),5:(7,'dua-faktor-uji.png'),6:(4,'aturan-rekomendasi.png'),7:(1,'isi-usul-dan-tanggapan.png'),8:(1,'sebelum-sesudah-antrean.png')}
def make(s,n):
 if n==1:
  im,d=canvas('Dua hubungan satu arah pada model arsip','Aturan berlaku pada saat yang sama. Panah menyatakan jika ... maka ..., bukan arah sebaliknya.')
  for i,(title,c)in enumerate([('Disetujui','#deecfa'),('Ditandatangani','#ddf1e4'),('Dicatat','#e8e0f2')]):
   x=45+i*370;box(d,(x,230,x+280,405),[title],c,28)
   if i<2:arrow(d,(x+290,318),(x+355,318))
  box(d,(145,480,975,580),['Arum: disetujui','Beni: belum dicatat'],'white',27)
 elif n==2:
  im,d=canvas('Waktu tempuh pada peta rekaan','Semua ruas dua arah, waktu tetap dalam menit. Gambar tidak berskala jarak.')
  nodes={'A':(150,350),'B':(540,190),'C':(540,510),'D':(960,350)}
  for a,b in [('A','B'),('B','D'),('A','C'),('C','D'),('B','C')]:d.line([nodes[a],nodes[b]],fill='#53768d',width=6)
  for x,y,t in[(300,230,'2 menit'),(750,225,'5 menit'),(300,455,'4 menit'),(750,460,'2 menit'),(560,330,'1 menit')]:
   w=d.textlength(t,font=ft(25));d.rectangle((x-6,y-4,x+w+6,y+36),fill='#f4f7fb');d.text((x,y),t,font=ft(25),fill='#15334e')
  for label,(x,y)in nodes.items():box(d,(x-60,y-40,x+60,y+40),[label],'#deecfa',30)
 elif n==3:
  im,d=canvas('Lima kartu setara dalam kantong','Ambil dua berurutan tanpa dikembalikan. Setiap kartu tersisa mempunyai kesempatan sama.')
  for i,(label,c)in enumerate([('M1','#c56861'),('M2','#c56861'),('M3','#c56861'),('B1','#5b91b7'),('B2','#5b91b7')]):
   x=50+i*220;d.rounded_rectangle((x,240,x+170,455),15,fill=c,outline='#304b64',width=3);d.text((x+50,315),label,font=ft(35,True),fill='white')
  box(d,(180,500,940,575),['Merah: M1, M2, M3     Biru: B1, B2'],'white',26)
 elif n==4:
  im,d=canvas('Komposisi responden berubah antarhari','Angka adalah setuju dari jumlah responden; orang pada dua hari berbeda.')
  box(d,(60,175,520,555),['Senin','P: 9 dari 10','Q: 1 dari 4'],'#deecfa',31)
  box(d,(600,175,1060,555),['Selasa','P: 2 dari 2','Q: 4 dari 8'],'#ddf1e4',31)
 elif n==5:
  im,d=canvas('Empat kondisi pada uji lipatan','Angka = banyak keping yang ditahan. Faktor lain pada simulasi dibuat sama.')
  d.text((420,155),'Lipatan A',font=ft(27,True),fill='#15334e');d.text((790,155),'Lipatan B',font=ft(27,True),fill='#15334e')
  for y,name,a,b,c in[(240,'Tipis','2','4','#deecfa'),(430,'Tebal','6','8','#ddf1e4')]:
   d.text((70,y+40),name,font=ft(30),fill='#15334e');box(d,(350,y,630,y+135),[a+' keping'],c,32);box(d,(730,y,1010,y+135),[b+' keping'],c,32)
 elif n==6:
  im,d=canvas('Aturan peringkat pada aplikasi rekaan','Skor = 2 x suka + 1 x bagikan. Aturan ini tidak memeriksa benar-salah isi.')
  for i,(who,like,share,c)in enumerate([('P','5','0','#deecfa'),('Q','3','5','#ddf1e4'),('R','4','1','#e8e0f2')]):
   x=40+i*365;box(d,(x,200,x+330,555),[who,'Suka: '+like,'Bagikan: '+share],c,30)
 elif n==7:
  im,d=canvas('Usul dan tanggapan pada diskusi sudut baca','Bandingkan isi yang benar-benar diusulkan dengan gambaran pada tanggapan.')
  box(d,(45,185,540,555),['Usul Rani','10 menit pertama tenang','Sesudahnya diskusi buku'],'#deecfa',25)
  box(d,(585,185,1080,555),['Tanggapan Bima','Semua percakapan','dilarang selamanya'],'#f6e6cf',26)
 else:
  im,d=canvas('Dua perubahan pada waktu antre','Tiga pengamatan per tahap. Papan dan banyak loket tidak dipisahkan pada uji awal.')
  box(d,(60,175,520,565),['Sebelum','1 loket','Belum ada papan','Waktu: 6, 7, 8 menit'],'#deecfa',28)
  box(d,(600,175,1060,565),['Sesudah','2 loket','Papan dipasang','Waktu: 3, 4, 5 menit'],'#ddf1e4',28)
 d.text((35,635),'Diagram dibuat untuk kasus ini; semua aturan dan data juga tersedia pada teks soal.',font=ft(21),fill='#304b64');im.save(OUT/FILES[n][1])
def decorate(s,n,items):
 case,name=FILES[n];q=next(q for q in items if'existing'not in q and q['difficulty']=='sulit'and q['source']['case']==case)
 q['prompt']+='\n[GAMBAR: '+name+']';q['new_images']={name:str(OUT/name)}

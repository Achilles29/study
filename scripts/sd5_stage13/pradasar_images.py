"""Labelled original diagrams; no external pictures or personal data."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'sd5_stage12'))
from social_images import canvas,box,arrow,ft
from PIL import ImageDraw
HERE=Path(__file__).resolve().parent;OUT=HERE/'images'
def save(im,name):OUT.mkdir(exist_ok=True);im.save(OUT/name)
def make():
 im,d=canvas('Jaringan rute audit','Jalur dua arah; B ditutup. Titik C wajib dikunjungi sebelum E.')
 coords={'A':(130,340),'B':(425,200),'D':(425,480),'C':(735,340),'E':(980,340)}
 for a,b in [('A','B'),('B','C'),('A','D'),('D','C'),('C','E')]:d.line([coords[a],coords[b]],fill='#526f87',width=6)
 for name,(x,y)in coords.items():box(d,(x-55,y-45,x+55,y+45),[name], '#f6d9db'if name=='B'else'#deecfa',32)
 d.text((65,590),'Setiap jalur = 1 langkah. Tidak ada jalur selain garis yang tampak.',font=ft(24),fill='#304b64');save(im,'rute-audit.png')
 im,d=canvas('Fungsi motif(n)','Posisi awal petak 1; panggilan berikutnya melanjutkan posisi saat itu.')
 box(d,(65,170,1055,295),['Ulangi n kali: cap bintang, lalu maju 1 petak'],'#deecfa',28)
 box(d,(65,345,1055,455),['Setelah seluruh pengulangan: cap 1 lingkaran'],'#ddf1e4',28)
 arrow(d,(560,300),(560,335));d.text((210,550),'Panggilan: motif(2), kemudian motif(1)',font=ft(28,True),fill='#15334e');save(im,'fungsi-motif.png')
 im,d=canvas('Kasus batas pada penerimaan angka','Tujuan: terima bilangan bulat 4 sampai 8, termasuk kedua ujung.')
 for i,v in enumerate(range(2,11)):
  x=80+i*115;box(d,(x,210,x+90,300),[str(v)],'#ddf1e4'if 4<=v<=8 else'#eee6fa',30)
 box(d,(70,365,1050,530),['Bug A: menolak 4','Bug B: menolak 8','Bug C: menerima 3'],'white',27)
 d.text((100,595),'Di luar nilai bug yang disebut, masing-masing program sesuai tujuan.',font=ft(23),fill='#304b64');save(im,'uji-batas.png')
 im,d=canvas('Jaringan lokal dan sambungan luar','Semua jalur lokal berfungsi; W menuju internet sedang putus.')
 for xy,lines in [((55,170,275,275),['Komputer A']),((55,390,275,495),['Komputer B']),((420,280,650,390),['R']),((795,170,1065,275),['Printer P']),((795,440,1065,555),['Internet','melalui W'])]:box(d,xy,lines,'#deecfa',27)
 for a,b in [((275,220),(420,320)),((275,440),(420,350)),((650,320),(795,220))]:d.line([a,b],fill='#526f87',width=5)
 d.line([(650,360),(795,480)],fill='#b14552',width=5);d.text((710,380),'X',font=ft(35,True),fill='#b14552');d.text((65,595),'D tersimpan lokal di A; Z hanya tersedia pada server luar.',font=ft(24),fill='#304b64');save(im,'jaringan-lokal.png')
 im,d=canvas('Data foto dan benda asal','Setiap benda mempunyai 2 foto: depan dan samping. Pisahkan per benda.')
 for i,name in enumerate('ABCDEF'):
  x=40+(i%3)*365;y=165+(i//3)*205
  box(d,(x,y,x+335,y+165),[name,'bundar'if i<3 else'bersudut','depan + samping'],'#ddf1e4'if i<3 else'#deecfa',27)
 d.text((100,610),'Set uji: satu benda dari tiap label; kedua foto tetap bersama.',font=ft(24),fill='#304b64');save(im,'benda-dan-foto.png')
 im,d=canvas('Hasil uji pada dua kondisi foto','Semua kartu baru; label acuan sudah diperiksa.')
 box(d,(65,180,515,540),['Terang','8 diuji','8 benar','0 salah'],'#deecfa',32)
 box(d,(605,180,1055,540),['Redup','4 diuji','1 benar','3 salah'],'#eee6fa',32)
 d.text((105,605),'Tujuan penggunaan mencakup kedua kondisi; laporkan semua uji.',font=ft(24),fill='#304b64');save(im,'hasil-dua-kondisi.png')
 im,d=canvas('Sumber dan draf pada latihan audit','Data rekaan; jumlah bibit per kotak adalah sama pada keenam kotak.')
 for i in range(6):
  x=45+i*180;box(d,(x,180,x+150,305),[f'Kotak {i+1}','4 bibit'],'#ddf1e4',24)
 box(d,(70,365,1050,535),['Draf awal: total 20 bibit','Target: 22 bibit','Kesimpulan lama: kurang 2'],'#eee6fa',28)
 d.text((160,605),'Periksa hitungan dan akibat koreksinya pada kesimpulan.',font=ft(24),fill='#304b64');save(im,'audit-kotak-bibit.png')
 im,d=canvas('Tiga prototipe pencari alat','Wajib: paling banyak 4 langkah, tanpa identitas pribadi, pembeda nonwarna.')
 for x,name,lines in [(40,'P',['3 langkah','Nama lengkap','Label teks']),(410,'Q',['4 langkah','Kode kelompok','Label teks']),(780,'R',['2 langkah','Kode kelompok','Hanya warna'])]:
  box(d,(x,180,x+300,535),[name]+lines,'#deecfa',27)
 d.text((160,610),'Semua syarat wajib diperiksa, bukan jumlah langkah saja.',font=ft(24),fill='#304b64');save(im,'tiga-prototipe.png')
FILES={1:(3,'rute-audit.png'),2:(1,'fungsi-motif.png'),3:(1,'uji-batas.png'),4:(2,'jaringan-lokal.png'),5:(1,'benda-dan-foto.png'),6:(3,'hasil-dua-kondisi.png'),7:(8,'audit-kotak-bibit.png'),8:(1,'tiga-prototipe.png')}
def decorate(n,items):
 case,name=FILES[n];q=next(q for q in items if'existing'not in q and q['difficulty']=='sulit'and q['source']['case']==case)
 q['prompt']+='\n[GAMBAR: '+name+']';q['new_images']={name:str(OUT/name)}
if __name__=='__main__':make()

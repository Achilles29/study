"""Original explanatory diagrams; facts of the cases, not photographs or copied works."""
from pathlib import Path
import sys,math
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'sd5_stage12'))
from social_images import canvas,box,arrow,ft
HERE=Path(__file__).resolve().parent;OUT=HERE/'images';OUT.mkdir(exist_ok=True)
FILES={(s,n):(1,f'{s}-{n:02}-diagram.png')for s in ['seni-musik','seni-rupa','seni-tari']for n in range(1,9)}
def cards(d,groups,size=25):
 w=1040/len(groups)
 for i,g in enumerate(groups):box(d,(35+i*w,205,15+(i+1)*w,535),g,['#deecfa','#ddf1e4','#f6e6cf','#e8e0f2'][i%4],size)
def footer(d,t='Skema dibuat untuk kasus ini; baca syarat serta keterangan pada soal.'):
 d.text((35,625),t,font=ft(21),fill='#304b64')
def person(d,x,y,scale=1,c='#24618b'):
 d.ellipse((x-12*scale,y-40*scale,x+12*scale,y-16*scale),fill=c)
 for a,b in [((x,y-13*scale),(x,y+26*scale)),((x-25*scale,y+2*scale),(x+25*scale,y+2*scale)),((x,y+26*scale),(x-18*scale,y+57*scale)),((x,y+26*scale),(x+18*scale,y+57*scale))]:d.line((a,b),fill=c,width=max(2,int(6*scale)))
def beats(d,y,labels,heading):
 d.text((45,y-45),heading,font=ft(26,True),fill='#15334e');w=960/len(labels)
 for i,label in enumerate(labels):box(d,(100+i*w,y,90+(i+1)*w,y+115),[str(i+1),label],'#deecfa',24)
def leaf(d,x,y,scale=1,c='#4e8563'):
 d.ellipse((x-35*scale,y-13*scale,x+35*scale,y+13*scale),fill=c);d.line((x-30*scale,y,x+30*scale,y),fill='#d6e7db',width=2)
def make(s,n):
 _,name=FILES[s,n]
 if s=='seni-musik':
  if n==1:
   im,d=canvas('Dua pembagian durasi pada urutan nada sama','Setiap petak = satu ketukan. Tempo serta dinamika dibuat sama.')
   beats(d,200,['do','re','mi','mi lanjut'],'A');beats(d,430,['do','do lanjut','re','mi'],'B')
  elif n==2:
   im,d=canvas('Petunjuk: menguat dengan tempo tetap','Kekuatan bunyi bertambah; jarak antarketukan tidak berubah.')
   for i,h in enumerate([75,140,205,270]):
    x=160+i*240;d.rectangle((x,530-h,x+100,530),fill='#5c92ba');d.text((x+32,550),str(i+1),font=ft(27),fill='#15334e')
   d.text((60,170),'Skema kekuatan relatif, bukan tinggi nada',font=ft(25),fill='#304b64')
  elif n==3:
   im,d=canvas('Pembagian nada pada latihan angklung','Pembagian alat pada kasus ini; bukan seluruh jenis atau penyetelan angklung.')
   for i,(who,note)in enumerate([('Sari','do'),('Bima','mi'),('Raka','sol')]):
    x=160+i*350
    d.rectangle((x-60,195,x+85,425),outline='#8f7144',width=7)
    for xx,top in[(x-25,225),(x+30,255)]:d.rectangle((xx,top,xx+20,395),fill='#d6b778',outline='#8f7144',width=2)
    d.text((x-40,450),who+' : '+note,font=ft(28,True),fill='#15334e')
   box(d,(160,520,960,585),['Melodi: do - mi - sol - mi'],'#deecfa',28)
  elif n==4:
   im,d=canvas('Catatan kendala latihan Nala','Awal dan akhir lancar; perpindahan re ke sol di tengah tersendat.')
   cards(d,[['Awal','Lancar'],['Bagian tengah','re -> sol','Tersendat'],['Akhir','Lancar']],28)
  elif n==5:
   im,d=canvas('Syarat aransemen empat ketukan','Melodi tetap; iringan hanya pada ketukan 1 dan 3.')
   beats(d,190,['do','re','mi','do'],'Melodi');beats(d,420,['ketuk','diam','ketuk','diam'],'Pengiring')
  elif n==6:
   im,d=canvas('Masuk pengiring setelah empat ketukan melodi','Hitungan persiapan terpisah dari empat ketukan awal melodi.')
   cards(d,[['Persiapan','1 - 2 - 3 - 4'],['Awal melodi','4 ketukan','Pengiring diam'],['Birama berikut','Pengiring masuk']],25)
  elif n==7:
   im,d=canvas('Sambungan pembuka menuju lagu utama','Ucapan pembawa acara menimpa bunyi penanda pada uji panggung.')
   box(d,(50,300,450,460),['Perkusi pembuka','4 ketukan'],'#deecfa',27);box(d,(680,300,1070,460),['Penyanyi','Masuk berikutnya'],'#ddf1e4',27)
   arrow(d,(460,380),(665,380));d.text((470,425),'Penanda',font=ft(24),fill='#15334e')
   box(d,(355,155,790,260),['Ucapan masih berlangsung'],'#f6e6cf',25);arrow(d,(565,270),(565,340),'#9b6948')
  else:
   im,d=canvas('Kondisi dua rekaman evaluasi tempo','Materi dan kecepatan tidak dibuat sama pada dua rekaman.')
   cards(d,[['A','Frasa lengkap','Acuan tetap'],['B','Lebih cepat','3 frasa sulit dihapus']],27)
 elif s=='seni-rupa':
  if n==1:
   im,d=canvas('Draf kebun dengan pesaing warna merah','Satu buah menjadi sasaran penekanan, tetapi hiasan merah mengelilinginya.')
   for x,y in[(180,235),(330,250),(730,230),(860,355),(220,460),(740,475),(390,475)]:leaf(d,x,y,1.5)
   for x,y in[(420,280),(640,260),(400,390),(690,410)]:d.ellipse((x-24,y-24,x+24,y+24),fill='#c45d56')
   d.ellipse((500,300,600,400),fill='#bc4940');d.text((480,425),'Buah sasaran',font=ft(25),fill='#15334e');arrow(d,(535,420),(545,405))
  elif n==2:
   im,d=canvas('Dua tiang sama tinggi pada jarak berbeda','Ukuran tampak berbeda. Tiang dekat menutup sebagian tiang jauh. Tidak berskala.')
   d.polygon([(60,580),(1060,580),(850,190),(300,190)],fill='#e3e8e8')
   d.rectangle((540,210,585,415),fill='#a4b1bd',outline='#42647f',width=3)
   d.rectangle((460,145,555,565),fill='#426b86',outline='#15334e',width=3)
   d.text((330,570),'Dekat',font=ft(26),fill='#15334e');d.text((650,280),'Jauh',font=ft(26),fill='#15334e');arrow(d,(640,310),(595,330))
  elif n==3:
   im,d=canvas('Motif serupa, catatan proses berbeda','Contoh rekaan; gambar motif tidak menunjukkan seluruh tahapan teknik.')
   for i,(label,process)in enumerate([('A','Perintang malam'),('B','Cetak langsung')]):
    x=80+i*540;d.rectangle((x,170,x+420,470),fill='#d7e5ef',outline='#42647f',width=3)
    for xx in range(x+50,x+390,90):
     for yy in[230,340]:d.ellipse((xx-22,yy-22,xx+22,yy+22),fill='#4c6f91')
    d.text((x+25,490),label+': '+process,font=ft(27),fill='#15334e')
  elif n==4:
   im,d=canvas('Draf poster: tindakan belum dominan','Skema kondisi awal. Gambar daun besar; ajakan kecil dan berkontras rendah.')
   d.rectangle((300,140,820,590),fill='#e7efdc',outline='#42647f',width=3)
   d.text((325,160),'Bawa botol minum',font=ft(17),fill='#677962')
   d.ellipse((390,240,740,430),fill='#5e8b5f');d.line((410,405,720,270),fill='#cfdfc8',width=5)
   d.text((340,530),'Bawa botolmu saat kegiatan',font=ft(18),fill='#a1b492')
  elif n==5:
   im,d=canvas('Dua contoh tepi sapuan cat air','Skema efek pada percobaan: P menyebar lembut, Q lebih tegas.')
   for i,label in enumerate(['P: kertas dibasahi','Q: kertas kering']):
    x=90+i*540;box(d,(x,170,x+420,545),[''],'white',25);d.text((x+30,190),label,font=ft(25),fill='#15334e')
    if i==0:
     for r in range(120,49,-4):
      v=(r-50)/70;c=tuple(int(a+(255-a)*v)for a in[90,150,190]);d.ellipse((x+210-r,360-r*.65,x+210+r,360+r*.65),fill=c)
    else:d.ellipse((x+110,290,x+310,430),fill='#5a96be')
  elif n==6:
   im,d=canvas('Model burung: sayap lebar, alas sempit','Model ringan rekaan. Pada uji meja datar, model mudah miring.')
   d.polygon([(530,250),(140,175),(240,350),(515,340)],fill='#83afca',outline='#42647f');d.polygon([(590,250),(980,175),(880,350),(605,340)],fill='#83afca',outline='#42647f')
   d.ellipse((480,220,640,415),fill='#dfbf80',outline='#8f7144',width=4);d.ellipse((535,160,625,250),fill='#dfbf80',outline='#8f7144',width=3);d.polygon([(625,190),(665,205),(625,220)],fill='#ae6e42')
   d.line((555,410,555,510),fill='#8f7144',width=10);d.rectangle((505,510,610,540),fill='#a4b1bd',outline='#42647f',width=3);d.text((470,560),'Alas sempit',font=ft(27),fill='#15334e')
  elif n==7:
   im,d=canvas('Tiga bukti proses susunan ruang','Catatan B: ruang ditambah agar bentuk utama lebih mudah dibedakan.')
   for i,label in enumerate(['A: rapat','B: lebih longgar','C: memakai pilihan B']):
    x=30+i*365;box(d,(x,200,x+335,535),[''],'white',22);d.text((x+12,225),label,font=ft(21),fill='#15334e')
    for j,dx in enumerate([100,135,170]if i==0 else[70,170,270]):d.ellipse((x+dx-35,340,x+dx+35,410),fill=['#c67768','#759d7c','#7f8caf'][j])
  else:
   im,d=canvas('Draf pameran berdasarkan warna bingkai','Tema yang diinginkan: perjalanan dari sketsa menuju karya jadi.')
   for i,(label,c)in enumerate([('Model akhir','#5c92ba'),('Sketsa awal','#a17c9e'),('Sampel bahan','#5c92ba')]):
    x=50+i*365;d.rectangle((x,210,x+285,505),fill='white',outline=c,width=16);d.text((x+25,330),label,font=ft(24),fill='#15334e')
 else:
  if n==1:
   im,d=canvas('Cuplikan latihan yang belum teridentifikasi','Ilustrasi duduk berderet dan tepuk; bukan penetapan nama tari tradisi.')
   for x in[250,550,850]:
    d.ellipse((x-25,225,x+25,275),fill='#426b86');d.line((x,280,x,400),fill='#426b86',width=15);d.line((x,400,x-60,445,x+50,445),fill='#426b86',width=13)
    d.line((x-70,330,x,305,x+15,330),fill='#426b86',width=9);d.line((x+70,330,x+10,305,x-5,330),fill='#426b86',width=9)
   d.line((100,470,1020,470),fill='#a4b1bd',width=5)
  elif n==2:
   im,d=canvas('Lintasan dan arah hadap pada dua contoh','Denah rekaan; penonton depan di bawah. Dua jenis informasi dibedakan.')
   box(d,(40,150,650,570),[''],'white',22);arrow(d,(150,230),(520,480));d.text((170,180),'Rani berpindah diagonal',font=ft(24),fill='#15334e')
   for x,y in[(150,230),(520,480)]:d.ellipse((x-12,y-12,x+12,y+12),fill='#426b86');arrow(d,(x,y+20),(x,y+65))
   box(d,(720,150,1080,570),[''],'#deecfa',22);d.text((750,190),'Seno tetap di tanda',font=ft(23),fill='#15334e');d.ellipse((870,320,900,350),fill='#426b86');arrow(d,(900,335),(1000,335));d.text((760,440),'Hadap ke samping',font=ft(23),fill='#15334e')
  elif n==3:
   im,d=canvas('Delapan hitungan dalam dua frasa','Masuk pada awal frasa pertama; pose akhir pada akhir frasa kedua.')
   for yy,heading,start in [(210,'Frasa pertama',1),(430,'Frasa kedua',5)]:
    d.text((45,yy-45),heading,font=ft(26,True),fill='#15334e')
    for i in range(4):box(d,(100+i*240,yy,330+i*240,yy+115),[str(start+i)],'#deecfa',32)
   # Cell headings in beats() count local positions, labels count the full motif.
  elif n==4:
   im,d=canvas('Target perubahan formasi empat penari','Denah tampak atas; penonton di bawah. Ini posisi, bukan rincian lintasan.')
   for y,label in[(190,'Awal: mendatar'),(400,'Target: diagonal')]:d.text((70,y-50),label,font=ft(25),fill='#15334e')
   for i in range(4):
    x=300+i*150;d.ellipse((x-20,190-20,x+20,190+20),fill='#426b86');yy=535-i*65;d.ellipse((x-20,yy-20,x+20,yy+20),fill='#57936c')
   d.text((390,580),'Sisi penonton depan',font=ft(24),fill='#15334e')
  elif n==5:
   im,d=canvas('Dua tanda masuk belum selaras','Suara menyebut 1 lebih dahulu; anggukan terjadi setelahnya.')
   d.line((130,450,1000,450),fill='#42647f',width=4)
   for x,label,c in[(330,'Suara: 1','#5c92ba'),(690,'Anggukan','#a17c9e')]:
    d.line((x,270,x,465),fill=c,width=7);box(d,(x-150,190,x+150,280),[label],'white',27)
   arrow(d,(200,520),(930,520));d.text((400,550),'Urutan waktu, tidak berskala',font=ft(23),fill='#15334e')
  elif n==6:
   im,d=canvas('Kendala pada akhir putaran menuju langkah lanjut','Tumpuan akhir sempit; pose sendiri lebih stabil pada tempo lambat.')
   d.ellipse((536,240,584,288),fill='#24618b');d.line((560,294,560,372),fill='#24618b',width=12);d.line((510,324,610,324),fill='#24618b',width=10)
   for xx in[550,570]:d.line((560,372,xx,485),fill='#24618b',width=10)
   d.ellipse((535,480,558,515),fill='#c17c65');d.ellipse((562,480,585,515),fill='#c17c65');d.line((320,520,800,520),fill='#a4b1bd',width=4)
   d.text((75,190),'Akhir putaran',font=ft(27),fill='#15334e');d.text((770,430),'Langkah berikut',font=ft(25),fill='#15334e');arrow(d,(650,400),(750,430))
  elif n==7:
   im,d=canvas('Ruang pentas dengan penonton tiga sisi','Skema ruang baru. Arah dan fokus beberapa motif sedang ditinjau.')
   box(d,(280,170,850,510),['Area tari'],'#deecfa',29)
   for x,y,t in[(60,325,'Sisi kiri'),(905,325,'Sisi kanan'),(440,555,'Sisi depan')]:d.text((x,y),t,font=ft(25),fill='#15334e')
   for x in[410,570,730]:d.ellipse((x-12,425,x+12,449),fill='#426b86')
  else:
   im,d=canvas('Cakupan dua rekaman untuk evaluasi level','Skema cakupan, bukan foto murid. A tubuh lengkap; B dekat pada wajah.')
   box(d,(80,155,505,575),[''],'white',25);person(d,290,300,2.1);d.text((130,180),'A: tubuh lengkap',font=ft(25),fill='#15334e')
   box(d,(620,155,1045,575),[''],'white',25);d.ellipse((735,275,935,475),fill='#426b86');d.text((670,180),'B: wajah lebih jelas',font=ft(25),fill='#15334e');d.text((680,510),'Kaki tidak terekam',font=ft(24),fill='#15334e')
 footer(d);im.save(OUT/name)
def decorate(s,n,items):
 case,name=FILES[s,n];q=next(q for q in items if'existing'not in q and q['difficulty']=='sulit'and q['source']['case']==case)
 q['prompt']+='\n[GAMBAR: '+name+']';q['new_images']={name:str(OUT/name)}

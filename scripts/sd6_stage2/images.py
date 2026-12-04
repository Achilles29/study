"""Original diagrams; no photos, anatomy or copyrighted textbook assets."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'sd5_stage12'))
from social_images import canvas,box,arrow,ft
HERE=Path(__file__).resolve().parent;OUT=HERE/'images';OUT.mkdir(exist_ok=True)
FILES={(s,n):(2 if s=='pjok'and n==7 else 1,f'{s}-{n:02}-diagram.png')for s in ['bahasa-inggris','pendidikan-pancasila','pjok']for n in range(1,9)}
def cards(d,groups,size=25):
 w=1020/len(groups)
 for i,g in enumerate(groups):box(d,(40+i*w,205,25+(i+1)*w,525),g,['#deecfa','#ddf1e4','#eee6fa','#f7ead8'][i%4],size)
def flow(d,groups):
 w=1080/len(groups)
 for i,g in enumerate(groups):
  x=20+i*w;box(d,(x,245,x+w-40,465),g,'#deecfa',22)
  if i<len(groups)-1:arrow(d,(x+w-35,355),(x+w-7,355))
def footer(d,t):d.text((40,615),t,font=ft(21),fill='#304b64')
def person(d,x,y,label,color='#24618b'):
 d.ellipse((x-12,y-38,x+12,y-14),fill=color);d.line((x,y-12,x,y+25),fill=color,width=6);d.line((x-20,y+5,x+20,y+5),fill=color,width=5);d.line((x,y+25,x-15,y+48),fill=color,width=5);d.line((x,y+25,x+15,y+48),fill=color,width=5);d.text((x-35,y+55),label,font=ft(22),fill='#15334e')
def make(s,n):
 case,name=FILES[s,n]
 if s=='bahasa-inggris':
  if n==1:
   im,d=canvas('Choosing a quiet place','The group needs a quiet place from nine to ten; nothing is booked.')
   cards(d,[['Courtyard','Music club','until 10:00'],['Classroom','Free 09:00-10:00','Tables must stay']],26)
  elif n==2:
   im,d=canvas('The school map','North is at the top. The tent entrance faces south. Not to scale.')
   for xy,g in [((40,350,290,490),['Story tent']),((400,350,650,490),['Garden']),((800,350,1060,490),['Hall']),((800,150,1060,290),['Clinic'])]:box(d,xy,g,'#ddf1e4',27)
   arrow(d,(150,500),(150,570));d.text((110,575),'Entrance',font=ft(22),fill='#15334e');arrow(d,(500,260),(500,155));d.text((490,120),'N',font=ft(25,True),fill='#15334e')
  elif n==3:
   im,d=canvas('Submitting a class story','Keep the saved draft for comparison.')
   flow(d,[['Save','draft'],['Read with','partner'],['Make agreed','corrections'],['Teacher','checks'],['Post','checked copy']])
  elif n==4:
   im,d=canvas("Mila's interview and drawing",'The first drawing was not finished on Monday.')
   flow(d,[['Monday','before lunch','Drew shop'],['Monday','after lunch','Asked questions'],['Tuesday','Added doorway','Finished drawing']])
  elif n==5:
   im,d=canvas('Thursday plan: two possible outcomes','It is Tuesday morning. A museum room is offered; bus reply is pending.')
   box(d,(30,270,340,430),['Bus confirmed by','Tuesday afternoon?'],'#eee6fa',24)
   box(d,(620,170,1080,315),['YES: museum visit'],'#ddf1e4',27);box(d,(620,430,1080,560),['NO: activity at school'],'#deecfa',27)
   arrow(d,(350,330),(610,245));arrow(d,(350,390),(610,495))
  elif n==6:
   im,d=canvas('Library notices','Opening time is unchanged. B applies this Saturday only.')
   d.line((100,470,1020,470),fill='#42647f',width=4)
   for hour in range(8,13):
    x=100+(hour-8)*230;d.line((x,460,x,480),fill='#42647f',width=3);d.text((x-25,490),str(hour)+':00',font=ft(23),fill='#15334e')
   d.line((100,260,1020,260),fill='#76a6cf',width=22);d.text((110,205),'A: usual Saturday hours',font=ft(26),fill='#15334e')
   d.line((100,370,560,370),fill='#579c71',width=22);d.text((110,315),'B: this Saturday',font=ft(26),fill='#15334e')
  elif n==7:
   im,d=canvas('Notes for a message','Wednesday is a proposal; the partner has not agreed yet.')
   flow(d,[['Tuesday','Cannot attend'],['Wednesday','After school?'],['Need reply','Before telling','the teacher']])
  else:
   im,d=canvas('Latest garden count','The spoken script and written description need to match the chart.')
   for x,v,label,c in [(280,8,'Beans','#579c71'),(690,5,'Flowers','#8875b3')]:
    y=540-v*40;d.rectangle((x,y,x+150,540),fill=c);d.text((x+55,y-40),str(v),font=ft(28,True),fill='#15334e');d.text((x,555),label,font=ft(27),fill='#15334e')
   d.line((150,540,1000,540),fill='#42647f',width=4)
 elif s=='pendidikan-pancasila':
  if n==1:
   im,d=canvas('Dua keluarga dan satu pemeriksaan kebutuhan','Nama keluarga rekaan; dana memenuhi kebutuhan paling mendesak lebih dahulu.')
   cards(d,[['Keluarga A','Dikenal panitia'],['Kebutuhan diperiksa','dengan cara sama'],['Keluarga B','Baru pindah']],24)
  elif n==2:
   im,d=canvas('Membedakan fungsi tiga hal','Bagan konsep, bukan tangga hierarki peraturan perundang-undangan.')
   cards(d,[['Pancasila','Dasar negara'],['UUD NRI 1945','Hukum dasar','tertulis'],['Kesepakatan kelas','Aturan kegiatan','peminjaman buku']],24)
  elif n==3:
   im,d=canvas('Akses meja dan giliran alat','Denah rekaan: permintaan meja terjangkau tidak menambah giliran alat.')
   box(d,(65,180,500,490),['Area terjangkau','Meja 1','Meja 2'],'#ddf1e4',29)
   for i in range(3):d.rectangle((550+i*45,490-(i+1)*45,595+i*45,490),fill='#9eacc0')
   box(d,(760,180,1070,360),['Meja lain','melalui tangga'],'#deecfa',25);arrow(d,(510,260),(735,260))
  elif n==4:
   im,d=canvas('Batas informasi pengalaman keluarga','Contoh menu rumah Nara bukan hasil penelitian seluruh daerah.')
   d.ellipse((120,190,470,540),fill='#ddf1e4',outline='#42647f',width=3);d.ellipse((220,285,370,435),fill='#f7ead8',outline='#42647f',width=3)
   d.text((200,350),'Rumah Nara',font=ft(21),fill='#15334e');box(d,(650,230,1060,490),['Keluarga lain?','Belum diteliti'],'#deecfa',27)
  elif n==5:
   im,d=canvas('Pilihan tempat pentas','Kedua kendala perlu diperiksa sebelum tempat ditetapkan.')
   cards(d,[['Aula','Cukup luas','Jadwal belum pasti'],['Halaman','Tersedia','Sebagian jalur licin']],27)
  elif n==6:
   im,d=canvas('Karya bersama, asal tetap diakui','Sekolah P dan Q rekaan; poster mencantumkan pembuat masing-masing.')
   box(d,(40,180,350,430),['Sekolah P','Anyaman'],'#f7ead8',29)
   for x in range(80,320,25):d.line((x,415,x+15,365),fill='#b88b59',width=4)
   box(d,(750,180,1080,430),['Sekolah Q','Cerita'],'#deecfa',29);box(d,(425,450,695,565),['Pameran bersama'],'#ddf1e4',23)
   arrow(d,(355,380),(435,445));arrow(d,(740,380),(680,445))
  elif n==7:
   im,d=canvas('Model wilayah administrasi rekaan','Bukan peta resmi. Kabupaten Rimba dan Kota Samudra berdampingan.')
   box(d,(40,150,1080,565),[''],'#deecfa',20);d.text((75,175),'Indonesia > Provinsi Lestari (contoh rekaan)',font=ft(27,True),fill='#15334e')
   box(d,(80,275,535,510),['Kabupaten Rimba'],'#ddf1e4',27);box(d,(580,275,1040,510),['Kota Samudra'],'#f7ead8',27)
  else:
   im,d=canvas('Uji pengaturan antrean isi ulang','Satu pekan, dicatat bersama guru; belum ada jaminan antrean hilang.')
   flow(d,[['Temukan','jam ramai'],['Atur waktu','+ akses saat','dibutuhkan'],['Uji','1 pekan'],['Catat hasil','dan tinjau']])
 else:
  if n==1:
   im,d=canvas('Tiga bagian lintasan gerak','Permukaan kering. Penilaian mencakup kendali dan penerimaan bola.')
   box(d,(40,180,350,530),['Ruang lebar'],'#ddf1e4',27);box(d,(430,270,680,440),['Koridor sempit'],'#deecfa',23);box(d,(790,270,1080,440),['Berhenti','Terima bola'],'#f7ead8',26)
   arrow(d,(360,355),(415,355));arrow(d,(695,355),(775,355))
  elif n==2:
   im,d=canvas('Bola tangan modifikasi tanpa kontak','Pemegang bola tidak berjalan. Rekan boleh mencari ruang. Denah rekaan.')
   d.rectangle((60,145,1060,580),outline='#42647f',width=4)
   person(d,270,350,'Raka');person(d,510,350,'Penjaga','#a66c55');person(d,750,350,'Tertutup');person(d,670,185,'Terbuka')
   arrow(d,(310,320),(620,200));d.ellipse((290,330,310,350),fill='#bf8f42')
  elif n==3:
   im,d=canvas('Jarak lempar-tangkap bertambah','Bola lunak; penerima memberi isyarat siap sebelum kiriman.')
   for y,x2,label in [(250,620,'Jarak awal'),(470,960,'Jarak berikutnya')]:
    person(d,150,y,'Pengirim');person(d,x2,y,'Penerima');arrow(d,(200,y),(x2-60,y));d.text((380,y-65),label,font=ft(27),fill='#15334e')
  elif n==4:
   im,d=canvas('Dua lintasan untuk membandingkan catatan','Skema tidak berskala. Percobaan kedua lebih pendek dan menurun.')
   d.line((100,250,1010,250),fill='#579c71',width=9);d.text((100,180),'1: lurus, kering',font=ft(28),fill='#15334e')
   d.line((100,410,690,525),fill='#8875b3',width=9);d.text((100,350),'2: lebih pendek, sedikit menurun',font=ft(28),fill='#15334e')
  elif n==5:
   im,d=canvas('Rangkaian senam pada matras','Gerak mengikuti arahan guru dan tingkat penguasaan, bukan meniru gerak sulit.')
   flow(d,[['Posisi','awal'],['Keseimbangan','sederhana'],['Peralihan','tumpuan'],['Posisi','akhir']])
   d.rounded_rectangle((90,530,1030,570),12,fill='#9cb9cc',outline='#42647f',width=2)
  elif n==6:
   im,d=canvas('Tujuan sama, kesiapan awal berbeda','Keduanya menyusun rencana bersama guru untuk meningkatkan daya tahan.')
   cards(d,[['Nisa','Baru kembali aktif'],['Tujuan bersama','Daya tahan'],['Arif','Terbiasa aktif teratur']],23)
  elif n==7:
   im,d=canvas('Evaluasi layanan kebersihan menstruasi','Contoh fasilitas sekolah; tidak memuat nama atau pengalaman pribadi murid.')
   cards(d,[['Tersedia','Pembalut','Pakaian ganti'],['Belum tersedia','Air','Tempat sampah'],['Pengaturan saat ini','Daftar nama dipajang','Perlu ditinjau']],23)
  else:
   im,d=canvas('Menata ulang area permainan','Denah rekaan: permukaan basah berada dekat tempat mendarat semula.')
   box(d,(50,160,510,555),['Bagian basah','Dekat pendaratan'],'#c3dcf1',28);box(d,(610,160,1070,555),['Bagian kering','Batas perlu','diatur ulang'],'#ddf1e4',28)
 footer(d,'Ilustrasi dibuat untuk kasus ini; baca juga syarat serta keterangan dalam soal.')
 im.save(OUT/name)
def decorate(s,n,items):
 case,name=FILES[s,n];q=next(q for q in items if'existing'not in q and q['difficulty']=='sulit'and q['source']['case']==case)
 q['prompt']+='\n[GAMBAR: '+name+']';q['new_images']={name:str(OUT/name)}

"""Original explanatory diagrams; all factual labels also occur in the question text."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import textwrap
HERE=Path(__file__).resolve().parent;OUT=HERE/'images'
CARDS={
1:('Akses alat gambar','akses-alat.png',2,[('Enam paket','Alat gambar bersama'),('Empat anggota','Sudah membawa alat'),('Dua anggota','Belum memiliki alat pinjaman')]),
2:('Aturan ruang baca','aturan-konteks.png',1,[('Jam kelompok','Diskusi pelan diperbolehkan'),('Membaca mandiri','Suasana tenang'),('Poster lama','Selalu diam — perlu diperbarui')]),
3:('Peran dan kesempatan Ika','peran-ika.png',4,[('Sudah dilakukan','Mencatat kegiatan'),('Belum dilakukan','Mencoba alat'),('Tujuan proyek','Semua berkesempatan mencoba dengan pendamping')]),
4:('Situasi di grup proyek','grup-proyek.png',3,[('Kejadian','Foto teman diubah menjadi ejekan'),('Kebutuhan','Meminta bantuan dengan bukti'),('Batas penting','Tidak memperluas penyebaran')]),
5:('Pilihan ruang membaca','pilihan-ruang.png',1,[('Ruang A','Paling luas; sedang diperbaiki'),('Ruang B','Lebih kecil; aman dipakai'),('Keduanya','Cukup untuk jumlah anggota')]),
6:('Bantuan untuk taman baca','kebutuhan-bantuan.png',2,[('Sumber informasi','Pengelola taman baca'),('Kebutuhan','Buku anak yang layak dibaca'),('Bukan prioritas','Hiasan yang sulit dirawat')]),
7:('Model wilayah rekaan di Indonesia','model-wilayah.png',1,[('Provinsi Seruni','Bagian dari Indonesia'),('Kabupaten Telaga','Di dalam Provinsi Seruni'),('Kota Pesisir','Di dalam Provinsi Seruni')]),
8:('Papan informasi — status persiapan','status-papan.png',3,[('Tulisan','Sudah selesai'),('Pemeriksaan isi','Belum selesai'),('Permintaan izin','Belum selesai')]),
}
def make():
 OUT.mkdir(exist_ok=True)
 font=lambda size:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',size)
 for n,(title,name,case,cards)in CARDS.items():
  im=Image.new('RGB',(1260,370),'#f1f6fb');d=ImageDraw.Draw(im)
  d.text((28,22),title,font=font(30),fill='#173650')
  for i,(label,body)in enumerate(cards):
   x=25+i*410;d.rounded_rectangle((x,88,x+390,302),radius=16,fill='white',outline='#7195b2',width=2)
   d.text((x+18,108),label,font=font(24),fill='#245878')
   for j,line in enumerate(textwrap.wrap(body,width=27)):
    assert j<4
    d.text((x+18,158+j*32),line,font=font(22),fill='#173650')
  d.text((28,332),'Ilustrasi Project Pintar — baca bersama keterangan soal.',font=font(18),fill='#466278')
  im.save(OUT/name)
def decorate(n,items):
 _,name,case,_=CARDS[n]
 q=next(it for it in items if 'existing'not in it and it['source']['case']==case)
 q['prompt']+='\n[GAMBAR: '+name+']';q['new_images']={name:str(OUT/name)}

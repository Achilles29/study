"""Combine the mapped Phase B sources with individually authored Grade 4 supplements."""
import sys,json
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'sd4_bank'))
from package import ROOT,source,take,authored,casefile,export
OUT=Path('/tmp/sd4-stage2-diagrams');OUT.mkdir(exist_ok=True)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';F=lambda n:ImageFont.truetype(font,n)
def cards(name,title,lines):
 im=Image.new('RGB',(1200,450),'#f2f7fb');d=ImageDraw.Draw(im);d.text((35,25),title,font=F(31),fill='#173650')
 for i,(label,*body)in enumerate(lines):
  x=35+i*390;d.rounded_rectangle((x,105,x+360,360),radius=16,fill='white',outline='#849fb3',width=3);d.text((x+20,125),label,font=F(27),fill='#235d88')
  for j,t in enumerate(body):d.text((x+20,185+j*44),t,font=F(22),fill='#173650')
 d.text((35,405),'Diagram pembelajaran Project Pintar; baca bersama keterangan soal.',font=F(20),fill='#466278');p=OUT/name;im.save(p);return p
history=cards('linimasa-pancasila.png','Tiga tahap dalam rangkaian sejarah tahun 1945',[
 ('1 Juni','Pidato Sukarno','dalam sidang BPUPK'),('22 Juni','Piagam Jakarta','Panitia Sembilan'),('18 Agustus','Pengesahan UUD','oleh PPKI')])
stock=cards('stok-kartu-proyek.png','Catatan kartu proyek — kategori perlu dibedakan',[
 ('Awal: 18 kartu','12 layak pakai','6 tidak layak'),('Sumbangan: 6','4 layak pakai','2 belum diperiksa'),('Kemudian','1 kartu layak dipakai','Tidak tersedia lagi')])
def newtext(name):
 p=ROOT/'scripts/sd4_stage2'/name;items=authored(p.read_text())
 for line,item in enumerate(items,1):item['source'].update(file=str(p.relative_to(ROOT)),line=line)
 return items
src='docs/kurikulum/kelas-03-sd/bank-soal/pendidikan-pancasila/'
new=newtext('pancasila-01.txt')+casefile(ROOT/'scripts/sd4_stage2/pancasila-01-kasus.txt')
new[0]['prompt']='[GAMBAR: '+history.name+']\n'+new[0]['prompt'];new[0]['new_images']={history.name:history}
export('pendidikan-pancasila',1,take(source(src+'01-pancasila-dalam-tindakan-sehari-hari'),[12,12,16])+new,['40 butir nilai Pancasila Fase B dan 60 butir baru sejarah, pembacaan sumber serta keteladanan.','Kelahiran 1 Juni, Piagam Jakarta 22 Juni dan pengesahan UUD 18 Agustus 1945 dibedakan; Proklamasi 17 Agustus tidak disamakan dengan pengesahan UUD.','Model pekerjaan pameran dinyatakan rekaan; tidak disajikan sebagai kutipan atau rincian sidang sejarah.'])
for n,folder,notes in [
 (2,'02-norma-di-rumah-dan-sekolah',['70 butir norma terkurasi dan 30 pelengkap konstitusi, kedudukan/lingkup aturan, akses informasi serta penilaian pelaksanaan.','Aturan numerik dan pengecualian kelas adalah model yang dijelaskan di soal, bukan klaim aturan hukum negara universal.']),
 (4,'04-identitas-dan-keragaman-budaya',['70 butir identitas/keragaman dan 30 pelengkap penghargaan agama/kepercayaan serta pengalaman keluarga.','Tidak memaksa pengungkapan pribadi, tidak menebak agama dari nama atau alamat, tidak menganggap semua anggota kelompok mempunyai kebiasaan identik.']),
 (5,'06-kerja-sama-lintas-perbedaan',['70 butir kerja sama dan 30 pelengkap persatuan dalam keberagaman, akses, pengakuan peran, pembagian kesempatan serta keputusan yang mempertimbangkan syarat.']),
 (7,'07-mengenal-wilayah-tempat-tinggal',['70 butir wilayah lingkungan dan 30 pelengkap hubungan unit wilayah dengan NKRI, pencatatan alamat, batas model serta kepedulian lintas lingkungan.','Struktur unit, batas dan angka alamat pada kasus dinyatakan rekaan; nomor wilayah yang sama tidak dianggap identitas lokasi yang sama.'])]:
 new=newtext(f'pancasila-{n:02d}.txt')
 export('pendidikan-pancasila',n,take(source(src+folder),[21,21,28])+new,notes)
new=casefile(ROOT/'scripts/sd4_stage2/pancasila-08-kasus.txt')
for x in new:
 if x['source']['case']==17:x['prompt']='[GAMBAR: '+stock.name+']\n'+x['prompt'];x['new_images']={stock.name:stock}
export('pendidikan-pancasila',8,new,['100 butir baru dalam 20 konteks proyek berbeda: 30 mudah, 30 sedang, 40 sulit.','Fokus kepedulian, kesempatan berperan, kerja aman dengan pendamping, penggunaan sumber, pengakuan peran dan laporan hasil yang tidak melebih-lebihkan bukti.','Perencanaan angka dinyatakan sebagai model, bukan penugasan mengangkat beban atau menangani bahan berbahaya.'])

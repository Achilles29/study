import sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'sd4_bank'))
from package import ROOT,source,take,authored,export
src='docs/kurikulum/kelas-03-sd/bank-soal/pjok/'
def newitems(n):
 p=ROOT/f'scripts/sd4_stage2/pjok-{n:02d}.txt';items=authored(p.read_text())
 for i,x in enumerate(items,1):x['source'].update(file=str(p.relative_to(ROOT)),line=i)
 return items
OUT=Path('/tmp/sd4-stage2-diagrams');OUT.mkdir(exist_ok=True);F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
im=Image.new('RGB',(1100,450),'#f2f7fb');d=ImageDraw.Draw(im);d.text((35,25),'Ruang latihan lantai — pergantian dengan arahan guru',font=F(30),fill='#173650');d.rounded_rectangle((45,120,665,340),radius=25,fill='#96cada',outline='#36627c',width=4);d.text((355,200),'MATRAS: satu pemakai',font=F(30),anchor='mm',fill='#173650');d.text((355,260),'Guru mendampingi dan memeriksa',font=F(23),anchor='mm',fill='#173650');d.rectangle((740,120,1060,340),fill='white',outline='#819caf',width=3);d.text((900,180),'TEMPAT TUNGGU',font=F(25),anchor='mm',fill='#173650');d.text((900,240),'Di luar jalur gerak',font=F(23),anchor='mm',fill='#173650');d.text((35,400),'Perhatikan batas ruang latihan dan tempat menunggu.',font=F(21),fill='#466278');fig=OUT/'ruang-latihan-lantai.png';im.save(fig)
new=newitems(5);new[1]['prompt']='[GAMBAR: '+fig.name+']\n'+new[1]['prompt'];new[1]['new_images']={fig.name:fig}
export('pjok',5,take(source(src+'04-senam-dan-keseimbangan'),[21,21,28])+new,['70 butir kendali/keseimbangan Fase B dan30pelengkap latihan lantai, matras, demonstrasi berguling, rangkaian duduk/bertumpu/berdiri, penilaian serta kebutuhan pendampingan.','Tidak memberi urutan teknik gerak berisiko atau meminta murid meniru guling/posisi sulit sendirian. Soal pengetahuan tidak menggantikan praktik dengan guru.'])
export('pjok',7,take(source(src+'06-kebugaran-dan-denyut-nadi-awal'),[21,21,28])+newitems(7),['70 butir kebugaran/data Fase B serta30pelengkap pemanasan, perubahan aktivitas bertahap, penutup, penyesuaian dan pembacaan laporan.','Durasi serta hitungan pada kasus adalah model yang diberikan, bukan resep latihan universal. Nadi dan keringat tidak dipakai mendiagnosis kesehatan seseorang.'])
items=take(source(src+'07-gizi-seimbang-serta-kebersihan'),[12,12,16])+take(source(src+'08-aturan-aman-dan-sportivitas'),[12,12,16])+newitems(8)
export('pjok',8,items,['40 butir gizi/kebersihan,40aturan aman/sportivitas dan20butir baru pencegahan cedera, laporan faktual, kondisi alat, privasi serta bantuan orang dewasa.','Tidak mengajarkan pemilihan obat, pemindahan korban atau penanganan cedera kompleks oleh murid sendiri. Praktik pertolongan memerlukan pendamping yang sesuai.'])

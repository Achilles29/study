import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'sd4_bank'))
from package import ROOT,source,take,authored,casefile,export
base='docs/kurikulum/kelas-03-sd/bank-soal/bahasa-inggris/'
x=authored((ROOT/'scripts/sd4_stage2/english-05.txt').read_text())
for line,item in enumerate(x,1):item['source'].update(file='scripts/sd4_stage2/english-05.txt',line=line)
export('bahasa-inggris',5,take(source(base+'04-hobi-dan-kesukaan'),[21,21,28])+x,['70 butir hobi/kesukaan Fase B dan 30 pelengkap can/cannot, kemampuan versus minat, bantuan, perubahan hasil belajar serta syarat tugas.','Kemampuan satu kegiatan atau satu waktu tidak digeneralisasi menjadi semua kegiatan atau ketidakmampuan selamanya.'])
old=source(base+'07-membaca-teks-pendek-bergambar')
indices=[3,6,8,9,11,14,15,17,20,22,23,25,26,29,30,32,35,38,39,40,42,43,45,47,48,50,51,53,55,57,61,62,64,65,67,68,70,73,74,76,78,80,81,85,86,89,90,92,96,98]
selected=[old[i-1]for i in indices]
new=casefile(ROOT/'scripts/sd4_stage2/english-06-stories.txt')
export('bahasa-inggris',6,selected+new,['50 narasi pendek bergambar/peristiwa dari bank terkurasi dan 50 butir baru dalam 10 cerita orisinal.','Cerita pengalaman dipahami melalui tokoh, urutan, peran, masalah/penyelesaian, rujukan, perubahan rencana serta batas bukti.','Kosakata bantuan diberikan pada cerita awal; tidak menjadikan hafalan tata bahasa tingkat lanjut sebagai syarat jawaban. Model langkah menyebut panjang langkah sama.'])

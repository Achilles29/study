from pathlib import Path
assert not any((Path(__file__).resolve().parents[2]/'docs/kurikulum/pengayaan-sd/kelas-06-sd/bank-soal/pengayaan-sosial-olimpiade-ips').glob('*/import-receipt.json')), 'Published authoring is frozen'
import re,json
P=Path(__file__).resolve().parent
# Explicit labels, reviewed against the source sentences; leave normal proper nouns intact.
words='''ACDtetap Aagar Aakses Abanyak Abekerja Abertanya Abuktikan Adari Adibebaskan Adua Afinal Aialah Akapasitas Apasar Asepanjang Asetelah Aterbatas Atertunda Atertutup Auntuk BCditutup BCmenghapus Bagar Bakan Bakses Bbelum Bboleh Bdibuat Bialah Bjalur Bjika Bkurang Bmemiliki Bmemisahkan Bsedikit Btahun Btiga Cbelum Cdibuat Cialah Ckemudian Cmasing Dmenurut Jditutup Jialah Jsaja Jyang Mseluas Pbaik Pbelum Pbertambah Pbertanggal Pdari Pdinilai Pdiperkirakan Pdipilih Pdiwawancarai Pjuga Pjustru Pmakin Pmelewati Pmembeli Pmemperbaiki Pmengarsir Ppetani Ppindah Ppunya Psepertiga Psetuju Ptampak Ptelah Pterhenti Pwaktunya Qdianggap Qkarena Qlalu Qmasing Qmembeli Qmemiliki Qmengarsir Qmenyalin Qmerupakan Qmundur Qnelayan Qotomatis Qpasar Qsepertiga Qsetuju Qsore Qtak Qtepat Qtermasuk RTQtidak RTberukuran RTsalah RTsebelum RTtidak Rharus Rjembatan Rmerah Rsama Rtermasuk Tberarti Tdalam Tsebaiknya Xotomatis Yialah'''.split()
replace={w:re.sub(r'^([A-Z]+)',r'\1 ',w)for w in words}
replace.update({'BagianAialah':'Bagian A ialah','BuLaras':'Bu Laras','Meidan':'Mei dan','JumlahAtetap':'Jumlah A tetap','ProporsiRTbernilai':'Proporsi RT bernilai','PkeY':'P ke Y','RkeX':'R ke X','Ynaikmenjadi':'Y naik menjadi','kebutuhan ruang kelas tepat':'jumlah ruang kelas tambahan yang diperlukan','belajar bentuk tiruan':'mempelajari bentuk melalui tiruan','tanggal hari selesai':'tanggal pasti penyelesaian'})
changes=[]
for p in sorted(P.glob('pengayaan*.txt')):
 t=p.read_text();before=t
 for a,b in replace.items():t=re.sub(r'\b'+re.escape(a)+r'\b',lambda m:b,t)
 t=re.sub(r'([A-Za-z]):(?=[A-Za-z0-9])',r'\1: ',t)
 t=re.sub(r'%(?=[a-z])','% ',t)
 t=t.replace('setiapcm','setiap cm').replace('perpenduduk','per penduduk')
 if t!=before:p.write_text(t);changes.append(p.name)
(P/'LANGUAGE-REVIEW.json').write_text(json.dumps({'files':changes,'scope':'Label kelompok dan beberapa frasa janggal diperbaiki secara eksplisit sebelum ekspor. Isi dasar bersama tidak diubah.'},ensure_ascii=False,indent=2)+'\n')
print(len(changes))

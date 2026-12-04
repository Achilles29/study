"""Record prepublication editorial corrections; never modify published packages."""
from pathlib import Path
import json,re
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S='pengayaan-sains-olimpiade-ipa'
assert not any((ROOT/'docs/kurikulum/pengayaan-sd/kelas-06-sd/bank-soal'/S).glob('*/import-receipt.json'))
assert not(H/'EDITORIAL-FIXES.json').exists(),'Edits already recorded.'
changes=[]
for p in H.glob('*.txt'):
 before=p.read_text();s=before
 s=s.replace('antarpeta habitat','antarpetak habitat').replace('garis bayangan tempat putaran berlangsung','garis khayal tempat putaran berlangsung')
 s=s.replace('Jika jarum jam pada gambar menunjukkan P diputar90° dari arah awal dalam model24jam/putaran, selang yang diwakili ialah ....','Pada simulasi24jam/putaran, titik P ikut berputar90° dari arah awal. Selang yang diwakili ialah ....')
 s=re.sub(r'(?<=[0-9])(?=[A-Za-z])',' ',s);s=re.sub(r'(?<=[A-Za-z])(?=[0-9])',' ',s)
 words='memenuhi|biaya|menghasilkan|total|hasil|suhu|tetap|hanya|menjadi|memberi|butuh|mengambil|menyisakan|gagal|lolos|awal|akhir|baru|lama|saja|menerima|menurunkan|aman|yang|sudah|mulai|basah|kering|di|lebih|berikut|tanpa|saat|semula|dengan|memerlukan|mengubah|mempunyai|tidak|pada|sebagai|sebelum|sesudah|teruji|mencakup|terbaca|menyimpan'
 s=re.sub(r'\b([APQBRSWXY])(?=(?:'+words+r')\b)',r'\1 ',s)
 s=s.replace('suhu Paman','suhu P aman')
 if s!=before:changes.append({'file':p.name,'before_sha256':__import__('hashlib').sha256(before.encode()).hexdigest(),'after_sha256':__import__('hashlib').sha256(s.encode()).hexdigest()});p.write_text(s)
(H/'EDITORIAL-FIXES.json').write_text(json.dumps({'date':'2026-11-26','files':changes,'findings':['30 dasar energi yang sudah masuk kelas6 dikeluarkan sebelum ekspor; diganti30dasar sumberdaya/efisiensi baru.','Kata antarpetak dan poros sebagai garis khayal diperbaiki.','Satu soal rotasi tidak lagi merujuk gambar yang tidak disertakan.','Spasi angka, satuan dan kode kelompok dirapikan pada seluruh naskah baru.','Neraca energi panel membedakan surplus tak tertampung, isi awal dan kapasitas.']},ensure_ascii=False,indent=2)+'\n')

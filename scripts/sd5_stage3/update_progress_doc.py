"""Append an auditable Pancasila-only completion note without editing earlier dated sections."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[2]
audit=json.loads((ROOT/'docs/kurikulum/kelas-05-sd/bank-soal/AUDIT-TAHAP-3.json').read_text())
assert audit['status']=='complete'and audit['exact_database_content_matches']==800
path=ROOT/'docs/kurikulum/bank-soal-progres.md';old=path.read_text()
start='<!-- sd5-stage3-pancasila-20261121 -->';end='<!-- /sd5-stage3-pancasila-20261121 -->'
section=start+"\n## Pembaruan 21 November 2026 — Pendidikan Pancasila kelas 5\n\n1. **Pendidikan Pancasila kelas 5 selesai dan aktif:** delapan materi / 800 soal; tiap materi 30 mudah, 30 sedang, 40 sulit dengan kunci dan pembahasan.\n2. Komposisi **320 baru dan 480 dasar terkurasi dengan ID bersama**, tanpa mengubah isi sumber. Ada 64 konteks penalaran baru dan 11 gambar berbeda pada 17 soal.\n3. Seluruh 800 butir cocok dengan bank setelah impor. Isi kelas 5 sebelumnya serta cakupan/isi kelas 3 dan kelas 4 tetap dalam audit. [Katalog](kelas-05-sd/bank-soal/pendidikan-pancasila/README.md), [riset/kurasi](kelas-05-sd/bank-soal/pendidikan-pancasila/RESEARCH.md), [audit](kelas-05-sd/bank-soal/AUDIT-TAHAP-3.json).\n4. Lima mapel kelas 5 telah selesai pada tahap 1–3. **Berikutnya PJOK kelas 5**; belum dikerjakan pada tahap ini.\n"+end
if start in old:
 assert end in old;new=old[:old.index(start)]+section+old[old.index(end)+len(end):]
else:new=old.rstrip()+'\n\n'+section+'\n'
assert path.read_text()==old,'Concurrent progress document update.'
path.write_text(new)
print('Appended Pancasila-only completion section.')

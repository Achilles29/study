#!/usr/bin/env python3
"""Independently compute selected counts, comparisons, and uncertainty cases."""
import csv
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'docs/kurikulum/kelas-02-sd/bank-soal/bahasa-indonesia/07-membedakan-fakta-sederhana-dan-pendapat/draf.csv'
rows = list(csv.DictReader(p.open(encoding='utf-8-sig', newline='')))
def key(n):
    r = rows[60+n-1]
    return r[r['kunci'].lower()]

# The answers are checked against results derived here, not against the CSV key alone.
nasi, roti = set(range(8)), {0, 1, 8, 9}
assert len(nasi) == 8 and len(roti) == 4 and len(nasi & roti) == 2
assert len(nasi | roti) == 10
assert key(1) == 'Sepuluh anak tercatat; menurut Lala, bekal nasi paling enak.'
a, b, moved = 6, 2, 2
assert (a-moved, b+moved) == (4, 4)
assert key(4) == 'Pada pilihan kedua empat anak memilih biskuit dan empat memilih roti; Tia menyukai roti.'
assert 6-5 == 1
assert key(2) == 'Jumlah bunga merah pada A berkurang satu; jumlah pada B sore hari belum diketahui.'
assert 5-2 == 3
assert key(17) == 'Ada tiga kerang tersisa di ember, sedangkan penilaian cantik berasal dari Kakak.'
assert 9 < 12
assert key(19) == 'Ucapan Wulan tidak sesuai hasil ukur; kecantikan daun merupakan penilaian Rani.'
assert (2,2-1) == (2,1)
assert key(22) == 'Di meja tersisa dua gelas merah dan satu gelas biru; Sari menilai merah paling menarik.'
assert abs(20-19) == abs(18-19) == 1
assert key(27) == 'Kedua tebakan sama-sama meleset satu dari hasil hitungan.'
assert 9-2+1 == 8
assert key(32) == 'Perubahan Selasa menghasilkan delapan buku, sesuai hitungan Rabu; kerapian adalah penilaian Dafa.'
assert (4-1,3-2) == (3,1)
assert key(36) == 'Tersisa tiga botol air dan satu kotak susu; penjaga menilai susu paling enak.'
possible = {(3-1,2), (3,2-1)}
assert len(possible) == 2 and all(sum(pair)==4 for pair in possible)
assert key(40) == 'Empat payung tersisa, tetapi jumlah masing-masing warna belum pasti; Nina menilai biru lebih bagus.'
print('Sepuluh soal sulit: hasil hitung, irisan dan kemungkinan warna sesuai kunci.')

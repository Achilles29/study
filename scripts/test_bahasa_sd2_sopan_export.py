#!/usr/bin/env python3
"""Regression check for a period after a room name being mistaken for option A."""
import csv
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / 'docs/kurikulum/kelas-02-sd/bank-soal/bahasa-indonesia/02-berbicara-sopan-dan-bertanya-untuk-klarifikasi'
subprocess.run(['python3', str(ROOT / 'scripts/draft_bahasa_sd2_sopan.py')], check=True)
with (FOLDER / 'draf.csv').open(encoding='utf-8-sig', newline='') as file:
    rows = list(csv.DictReader(file))
assert len(rows) == 100
row = rows[71]
assert 'di ruang A. Pesan kedua memindahkan tempat ke ruang B.' in row['soal']
assert row[row['kunci'].lower()] == 'Rapat Kamis pukul sembilan di ruang B.'
assert all('Pesan kedua' not in row[key] for key in 'abcd')
expected = {
    1: 'Sita, bolehkah aku meminjam penghapusmu?',
    31: 'Bu, latihan dilakukan sesudah istirahat pertama atau kedua?',
    57: 'Aku melihat botol merah di meja. Apakah itu punyamu?',
    64: 'Apakah kotak B berisi paku?',
    72: 'Rapat Kamis pukul sembilan di ruang B.',
    99: 'Bu, kata Mia tugasnya sudah dikumpulkan tanpa nama, tetapi Mia belum tahu apakah Ibu sudah memeriksanya.',
}
for number, answer in expected.items():
    item = rows[number - 1]
    assert item[item['kunci'].lower()] == answer, f'key mismatch in question {number}'
for number, item in enumerate(rows, 1):
    assert not re.search(r'(?i)\b(?:pilihan|jawaban|tanggapan|pertanyaan|opsi|tawaran)\s+[A-D]\b', item['bahasan']), (
        f'possibly stale option reference in question {number}'
    )
print('PASS: parsing, sampled answer keys and stale choice references')

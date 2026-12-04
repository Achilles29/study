#!/usr/bin/env python3
"""Regression check that a label in an option is not parsed as option A."""
import csv
import subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
folder=ROOT/'docs/kurikulum/kelas-02-sd/bank-soal/bahasa-indonesia/04-memahami-petunjuk-dan-informasi-sehari-hari'
subprocess.run(['python3',str(ROOT/'scripts/draft_bahasa_sd2_petunjuk.py')],check=True)
with (folder/'draf.csv').open(encoding='utf-8-sig',newline='') as f:
 rows=list(csv.DictReader(f))
assert len(rows)==100
row=rows[97]
assert row['soal'].startswith('Pada jadwal tertulis: Senin kelompok A,')
assert row[row['kunci'].lower()]=='Kelompok B.'
assert set(row[k] for k in 'abcd')=={'Kelompok A.','Kelompok B.','Kelompok C.','Tidak ada kelompok.'}
print('PASS: group A stays in the option, question and answer are intact')

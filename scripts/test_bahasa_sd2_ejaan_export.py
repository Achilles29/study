#!/usr/bin/env python3
"""Regression checks: capitalization differences are meaningful answer choices."""
import csv
import subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
folder=ROOT/'docs/kurikulum/kelas-02-sd/bank-soal/bahasa-indonesia/05-menulis-kalimat-dengan-ejaan-awal'
subprocess.run(['python3',str(ROOT/'scripts/draft_bahasa_sd2_ejaan.py')],check=True)
path=folder/'draf.csv'
with path.open(encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
assert len(rows)==100
first=rows[0]
options=[first[k] for k in 'abcd']
assert len(set(options))==4 and len({x.casefold() for x in options})<4
assert first[first['kunci'].lower()]=='Rani membaca buku.'
# Punctuation and case must survive export exactly; each is meaningful here.
expected={
    84:'Beni bertanya, “Di mana tasmu?”',
    90:'“Aku sudah pulang,” kata Rani.',
    94:'Mujair memelihara ikan mujair.',
    95:'Bukuku ada di meja. Bukumu ada di rak.',
    96:'Kucing keluar dari rumah. Ibu pergi ke luar rumah.',
}
for number,correct in expected.items():
    row=rows[number-1]
    assert row[row['kunci'].lower()]==correct,(number,row[row['kunci'].lower()])

base=['python3',str(ROOT/'scripts/audit_bank_material.py'),str(path),'--mapel','bahasa-indonesia','--kelas','sd_2']
assert subprocess.run(base,stdout=subprocess.PIPE,stderr=subprocess.PIPE).returncode!=0
assert subprocess.run(base+['--case-sensitive-options'],stdout=subprocess.PIPE,stderr=subprocess.PIPE).returncode==0
print('PASS: capitalization contrasts remain distinct and audit requires explicit mode')

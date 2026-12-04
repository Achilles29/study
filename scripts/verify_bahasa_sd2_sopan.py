#!/usr/bin/env python3
"""Verify representative factual reasoning in difficult communication questions."""
import csv
import datetime as dt
from pathlib import Path

p = Path(__file__).resolve().parents[1] / 'docs/kurikulum/kelas-02-sd/bank-soal/bahasa-indonesia/02-berbicara-sopan-dan-bertanya-untuk-klarifikasi/draf.csv'
rows = list(csv.DictReader(p.open(encoding='utf-8-sig', newline='')))

def answer(number):
    row = rows[60 + number - 1]
    return row[row['kunci'].lower()]

# Only one small box can still contain the single nail collection.
boxes = {'A': {'small': True, 'nails': False}, 'B': {'small': True, 'nails': None}, 'C': {'small': False, 'nails': None}}
unknown_candidates = [name for name, box in boxes.items() if box['small'] and box['nails'] is None]
assert unknown_candidates == ['B']
assert answer(4) == f'Apakah kotak {unknown_candidates[0]} berisi paku?'

# Propagate an unchanged time across successive revisions to place and day.
meeting = {'day': 'Rabu', 'time': 'sembilan', 'room': 'A'}
meeting.update(room='B')
meeting.update(day='Kamis')
assert answer(12) == f"Rapat {meeting['day']} pukul {meeting['time']} di ruang {meeting['room']}."

schedule = {'membaca': 'delapan', 'menggambar': 'sembilan', 'bermain': 'sepuluh'}
schedule['menggambar'], schedule['bermain'] = schedule['bermain'], schedule['menggambar']
assert answer(26) == f"Ada perubahan: bermain pukul {schedule['bermain']} dan menggambar pukul {schedule['menggambar']}."

start = dt.datetime(2026, 1, 1, 9, 0)
arrival = start - dt.timedelta(minutes=15)
departure = dt.datetime(2026, 1, 1, 8, 35)
assert departure + dt.timedelta(minutes=10) == arrival
assert answer(32) == f"Jika tiba pukul {arrival.strftime('%H.%M')}, apakah aku sudah hadir lima belas menit sebelum lomba?"
print('Empat soal sulit: simpulan kotak, perubahan jadwal, dan waktu tiba sesuai kunci.')

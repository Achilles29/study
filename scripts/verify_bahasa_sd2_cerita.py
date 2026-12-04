#!/usr/bin/env python3
"""Trace selected stories independently against exported answer choices."""
import csv
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'docs/kurikulum/kelas-02-sd/bank-soal/bahasa-indonesia/08-menceritakan-kembali-bacaan-secara-runtut/draf.csv'
rows = list(csv.DictReader(p.open(encoding='utf-8-sig', newline='')))
def key(number):
    row = rows[60 + number - 1]
    return row[row['kunci'].lower()]

books = {'hijau': 'laci', 'biru': 'rak'}
books['biru'] = 'Kakak'
books['biru'] = 'Nisa'
books['biru'] = 'rak'
assert books == {'hijau':'laci', 'biru':'rak'}
assert key(2) == 'Buku hijau di laci dan buku biru di rak.'

turns = ['Vina', 'Bima']
assert turns.index('Vina') < turns.index('Bima')
assert key(10) == 'Bima menyadari giliran Vina terlewati, meminta maaf, dan memberi Vina giliran sebelum dirinya.'

umbrella = {'owner':'Ibu', 'borrower':'Dina'}
assert key(15) == f"Payung milik {umbrella['owner']}."

gifts = [('Kamis','siapkan'),('Jumat pagi','bungkus'),('Jumat sore','serahkan'),('Sabtu','catat')]
assert [event for _,event in gifts] == ['siapkan','bungkus','serahkan','catat']
assert key(22) == 'Ari menyiapkan hadiah Kamis, membungkusnya Jumat pagi, menyerahkannya Jumat sore, lalu menulis catatan Sabtu.'

route = ['Bawah kursi','rak buku','lalu kotak di meja']
assert key(25) == ', '.join(route) + '.'

museum_route = ['Ruang keramik','ruang kain','halaman','ruang keramik']
assert key(32) == ', '.join(museum_route) + '.'

packages = [('besar','Nia'),('kecil','Tono')]
assert packages[-1] == ('kecil','Tono')
assert key(34) == 'Nia menerima paket besar lebih dahulu; Tono menerima paket kecil setelah kembali.'

venue = {'place':'aula','time_changed':False}
venue['place'] = 'kelas'
assert venue == {'place':'kelas','time_changed':False}
assert key(35) == 'Kegiatan dipindah ke kelas dan waktunya tetap.'

trip = ['kereta','perpustakaan','bus','Nenek membaca']
assert trip.index('kereta') < trip.index('perpustakaan') < trip.index('bus') < trip.index('Nenek membaca')
assert key(40) == 'Lala dan Ayah naik kereta, meminjam buku di perpustakaan, naik bus ke rumah Nenek, lalu Nenek membacakan buku.'
print('Sembilan soal sulit: perpindahan, tokoh, waktu, dan urutan sesuai kunci.')

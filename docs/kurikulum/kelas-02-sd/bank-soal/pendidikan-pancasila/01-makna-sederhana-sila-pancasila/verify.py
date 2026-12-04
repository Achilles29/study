"""Pemeriksaan aspek terhingga; tidak menggantikan pembacaan makna soal."""
from itertools import permutations, product
checks = []
def check(number, actual, expected):
    assert actual == expected, (number, actual, expected)
    checks.append(number)
# 61: urutan sila, bukan urutan huruf kartu; bukan simbol hewan.
check(61, [s for s in range(1, 6) if 2 < s < 5 and s != 4], [3])
# 62: kebutuhan total dikurangi yang telah dipakai.
check(62, [3-1, 2-0], [2, 2])
# 64: ruang A baru tenang setelah TV kecil, B tenang, C tidak tenang.
plans = [('loud', 'A', 'B', 'C'), ('quiet', 'A', 'B', 'B'),
         ('quiet', 'B', 'C', 'A'), ('quiet', 'A', 'B', 'C')]
valid = []
for i, (tv, kakak, nenek, adik) in enumerate(plans):
    quiet = {'A': tv == 'quiet', 'B': True, 'C': False}
    if quiet[kakak] and quiet[nenek] and nenek != adik and adik == 'C':
        valid.append(i)
check(64, valid, [3])
# 66: satu tugas per anak dan setiap tugas terisi.
abilities = {'Niko': {'books','water'}, 'Lala': {'cloth','water'}, 'Ruri': {'books'}}
valid = [p for p in permutations(['books','water','cloth'])
         if all(t in abilities[n] for n,t in zip(abilities,p))]
check(66, valid, [('water','cloth','books')])
# 70: satu putaran alat hanya tiga pemain, putaran kedua menampung sisanya.
check(70, (4 <= 3, 3+1 == 4), (False, True))
# 71: total cukup pada kedua keluarga, distribusi Q membutuhkan perpindahan dua.
check(71, ([3-3,3-3], [5-3,1-3], sum([5,1]) == 6), ([0,0],[2,-2],True))
# 72: persetujuan hari ini dibanding pilihan awal, bukan perubahan hobi.
initial = {'Seno':'garden','Nara':'reading','ayah':'walk'}
check(72, sum(v != 'reading' for v in initial.values()), 2)
# 74: hanya satu putaran, tiga anak, kapasitas permainan tetap.
check(74, [name for name,capacity in [('A',2),('B',3)] if capacity >= 3], ['B'])
# 76: jadwal sebelum/sesudah batas8 tidak beririsan.
check(76, set(range(0,8)) & set(range(9,12)), set())
# 81: ukuran/waktu terpenuhi C, izin C masih belum dipastikan.
books = {'A': (25,True,True), 'B': (15,False,True), 'C': (15,True,None)}
check(81, [k for k,(t,big,permit) in books.items() if t<=20 and big], ['C'])
check(81, books['C'][2], None)
# 86: slot per menit; Ruri dua pertama, Niko tiga mulai paling cepat3.
names = ['Ruri','Niko','Lala']; durations = [2,3,1]
valid = []
for order in permutations(range(3)):
    cursor = 0; slots = {}
    for i in order:
        slots[names[i]] = (cursor,cursor+durations[i]); cursor += durations[i]
    if slots['Ruri'] == (0,2) and slots['Niko'][0]>=3:
        valid.append(tuple(names[i] for i in order))
check(86, valid, [('Ruri','Lala','Niko')])
# 87: pindah satu mainan milik bersama dari N ke M.
check(87, [1,0+1,2-1], [1,1,1])
# 93: identitas kartu pribadi layak boleh berbeda, kebutuhan cadangan tetap.
check(93, {(5-(sum(world)+3), 2-(5-(sum(world)+3)))
           for world in [(1,0),(0,1)]}, {(1,1)})
# 95: 9.50–9.53 mendahului selesai belajar9.55.
check(95, (50 < 55, 53 < 55), (True, True))
# 97: empat kartu utuh ditambah dua potong != enam sila.
check(97, (4+2, len({1,2,3,4,5})), (6,5))
# 99: persetujuan setiap orang memberi tepat dua susunan peran.
consent = {'Ayu':{'note'}, 'Damar':{'read','tools'}, 'Kirana':{'read','tools'}}
valid = [p for p in permutations(['note','read','tools'])
         if all(role in consent[n] for n,role in zip(consent,p))]
check(99, set(valid), {('note','read','tools'),('note','tools','read')})
print(f'{len(set(checks))} aspek soal terhingga lulus: '+','.join(map(str,sorted(set(checks)))))

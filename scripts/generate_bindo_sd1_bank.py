#!/usr/bin/env python3
"""Author and validate original Bahasa Indonesia SD1 import batches.

The generator creates reviewable CSV files; it never writes to the live DB.
"""
from __future__ import annotations

import csv
import hashlib
import json
import random
import re
from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs/kurikulum/kelas-01-sd/bank-soal/bahasa-indonesia"
TOPICS = [
    ("01-menyimak-cerita-dan-instruksi", "Menyimak cerita dan instruksi singkat", 1),
    ("02-berbicara-diri-dan-lingkungan", "Berbicara tentang diri dan lingkungan", 1),
    ("03-bunyi-huruf-dan-suku-kata", "Mengenal bunyi, huruf, dan suku kata", 1),
    ("04-membaca-kata-dan-kalimat", "Membaca kata serta kalimat sederhana", 1),
    ("05-menulis-huruf-dan-kata", "Menulis huruf dan kata terbaca", 2),
    ("06-informasi-gambar-dan-teks", "Memahami informasi pada gambar dan teks pendek", 2),
    ("07-urutan-peristiwa", "Menceritakan kembali urutan peristiwa", 2),
    ("08-kalimat-pengalaman", "Menulis kalimat tentang pengalaman", 2),
]
CP = "https://kurikulum.kemendikdasmen.go.id/file/1753929861_manage_file.pdf"
GUIDE = "https://repositori.kemendikdasmen.go.id/33598/1/4.%20Panduan%20Mata%20Pelajaran%20Bahasa%20Indonesia_16_09_2025_Revisi%203.pdf"
BOOK = "https://repositori.kemendikdasmen.go.id/35871/"
ASSESS = "https://kurikulum.kemendikdasmen.go.id/file/1755668120_manage_file.pdf"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

NAMES = "Nara Dito Lani Bima Rani Sita Dini Raka Mila Rafi Tika Juna Tia Nina Riko Lala Tono Sari Nino Dara Beni Fani Gita Hani Ika Joni Kiki Mita Niko Pita Rina Seno Tini Uli Vina Wati Yani Zaki Adit Bela".split()
OBJECTS = "buku pensil bola topi tas botol sapu payung piring gelas bunga pita kertas kotak sandal boneka payung krayon penghapus penggaris handuk jaket daun kartu lampu sendok roti apel pisang jeruk kunci sepatu jam bantal selimut mainan sikat ember kain gambar".split()
OBJECTS = list(dict.fromkeys(OBJECTS))
PLACES = "meja rak tas kursi teras kamar kelas dapur halaman lemari lantai bangku taman kotak laci keranjang".split()
HUMAN_PLACES = ["teras", "kamar", "kelas", "dapur", "halaman", "bangku", "taman", "perpustakaan", "ruang baca", "rumah", "aula"]
WORDS = "buku bola meja mata kaki paku sapu susu siku sapi lari roti nasi topi tali gigi gusi rusa kuda raja rasa dada dadu mama papa pipi pipa peta peti lima nama lama laba batu bata baca baju baru biru cuci cuka duka gula guru hari hati jari jala jeli kaca kaki kata kayu kiri kita kuku kuda laba laki lama lari lagu lele lima lusa madu maju malu mata meja mika mini muda nasi naga nama palu obat padi pagi paku paku peta pita pipi pipa raja rasa rata roda roti rusa saku sapi satu siku sini soda suka susu tali tamu tari tahu tebu tiga tisu toko topi tua ubi uji ular usap".split()
WORDS = list(dict.fromkeys(WORDS))
SYLLABLES = {w: (w[:2], w[2:]) for w in WORDS if len(w) == 4 and w[0] not in "aeiou" and w[1] in "aiueo" and w[2] not in "aeiou" and w[3] in "aiueo"}
SPELL_WORDS = "buku bola meja mata kaki paku sapu susu siku sapi roti nasi topi tali gigi gusi rusa kuda peta peti batu bata baju kayu kaca kuku madu gula jari daun jam pita dadu tas nasi buku bola botol piring gelas vas kado kain pot vas".split()
SPELL_WORDS = list(dict.fromkeys(SPELL_WORDS))


@dataclass
class Item:
    topic: int
    number: int
    band: str
    prompt: str
    options: list[str]
    key: str
    explanation: str
    images: list[str]
    rationale: str


items: list[Item] = []
used_prompts: set[str] = set()
image_records: dict[str, str] = {}


def pick(pool, i, shift=0):
    return pool[(i * 7 + shift) % len(pool)]


def alt(pool, correct, i, n=3):
    values = [x for x in pool if x != correct]
    start = (i * 3) % len(values)
    return [values[(start + j * 5) % len(values)] for j in range(n)]


def add(topic, number, prompt, correct, wrong, explanation, images=(), rationale=""):
    band = "mudah" if number <= 30 else "sedang" if number <= 60 else "sulit"
    prompt = prompt.strip()
    if not prompt.endswith(("?", ".")):
        prompt += "?"
    options = [correct] + list(wrong)
    if len(options) != 4 or len({re.sub(r"\s+", " ", x.strip()) for x in options}) != 4:
        raise ValueError((topic, number, "duplicate options", options))
    rotation = (number + topic * 3) % 4
    options = options[rotation:] + options[:rotation]
    key = "ABCD"[options.index(correct)]
    signature = re.sub(r"\W+", " ", prompt.lower()).strip()
    if signature in used_prompts:
        raise ValueError((topic, number, "duplicate prompt", prompt))
    used_prompts.add(signature)
    if len(prompt) > 1500 or len(explanation) > 1500 or len(explanation) < 18:
        raise ValueError((topic, number, "length", len(prompt), len(explanation)))
    if not rationale:
        rationale = "Kunci diturunkan dari informasi eksplisit atau aturan bahasa yang tertulis pada soal."
    items.append(Item(topic, number, band, prompt, options, key, explanation.strip(), list(images), rationale))


def card(path: Path, title: str, entries: list[tuple[str, str]], footer: str = ""):
    path.parent.mkdir(parents=True, exist_ok=True)
    w, h = 860, 170 + len(entries) * 88 + (45 if footer else 0)
    im = Image.new("RGB", (w, h), "#fffdf7")
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT, 29)
    fb = ImageFont.truetype(FONT_B, 31)
    fs = ImageFont.truetype(FONT, 22)
    d.rounded_rectangle((12, 12, w-12, h-12), radius=20, outline="#284b63", width=4)
    d.text((34, 31), title, fill="#14364a", font=fb)
    for j, (label, value) in enumerate(entries):
        y = 104 + j * 88
        d.rounded_rectangle((28, y, w-28, y+72), radius=12, fill=["#e8f4ec", "#e9efff", "#fff0dd", "#f6eafb"][j % 4])
        d.text((49, y+15), label, fill="#21435c", font=f)
        value_font = fb
        for size in range(30, 15, -1):
            candidate = ImageFont.truetype(FONT_B, size)
            if d.textbbox((0,0), value, font=candidate)[2] <= 402:
                value_font = candidate
                break
        d.text((420, y+15), value, fill="#173544", font=value_font)
    if footer:
        d.text((34, h-65), footer, fill="#384b58", font=fs)
    im.save(path, format="PNG", optimize=True)
    if path.stat().st_size > 2_000_000:
        raise ValueError((path, "image too large"))
    image_records[path.name] = hashlib.sha256(path.read_bytes()).hexdigest()


def image_for(topic, number, title, entries, footer=""):
    filename = f"{topic:02d}-{number:03d}.png"
    path = OUT / TOPICS[topic-1][0] / "gambar" / filename
    card(path, title, entries, footer)
    return filename


def topic1():
    routine = [
        ("mencuci tangan", "mengambil piring", "makan roti", "menaruh piring"),
        ("membuka tas", "mengambil buku", "membaca cerita", "menutup buku"),
        ("mengambil sapu", "menyapu lantai", "mengumpulkan debu", "menaruh sapu"),
        ("mengisi botol", "menutup botol", "memasukkan botol ke tas", "membawa tas"),
        ("mengambil bibit", "menggali tanah", "menaruh bibit", "menyiram tanah"),
        ("mengambil kertas", "melipat kertas", "menggambar di kertas", "menyimpan karya"),
        ("memakai sepatu", "mengikat tali", "berjalan ke pintu", "keluar rumah"),
        ("memilih buku", "membuka halaman", "membaca halaman", "mengembalikan buku"),
        ("membuka keran", "membasahi tangan", "memakai sabun", "membilas tangan"),
        ("menyiapkan gelas", "menuang air", "minum air", "mencuci gelas"),
    ]
    for n in range(1, 101):
        i = n-1; who = pick(NAMES, i); obj = pick(OBJECTS, i, 4); place = pick(PLACES, i, 8)
        if n <= 30:
            if i % 3 == 0:
                p = f'Dengarkan cerita ini: "{who} membawa {obj} ke {place}." Apa yang dibawa {who}?'
                c = obj; w = alt(OBJECTS, c, i); e = f'Cerita menyebut {who} membawa {obj}. Tempatnya {place}, tetapi benda yang ditanya adalah {obj}.'
            elif i % 3 == 1:
                p = f'Dengarkan petunjuk ini: "Letakkan {obj} di {place}." Di mana {obj} diletakkan?'
                c = place; w = alt(PLACES, c, i); e = f'Kata "di {place}" menyatakan tempat tujuan {obj}. Karena itu jawabannya {place}.'
            else:
                first, second = ("ambil " + obj, "taruh di " + place)
                p = f'Dengarkan petunjuk: "{first}, lalu {second}." Apa yang dilakukan lebih dahulu?'
                c = first; w = [second, "pergi ke halaman", "tidur siang"]
                e = f'Kata "lalu" menunjukkan urutan. {first.capitalize()} dilakukan sebelum {second}.'
            add(1,n,p,c,w,e)
        elif n <= 60:
            k = i % 10; first, second, third, fourth = routine[k]
            if i % 3 == 0:
                p=f'Dengarkan tiga petunjuk untuk {who}: {first}; {second}; {third}. Apa langkah tepat sesudah {second}?'
                c=third; w=[first,second,fourth]; e=f'Urutan petunjuk adalah {first}, {second}, lalu {third}. Jadi sesudah {second} ialah {third}.'
            elif i % 3 == 1:
                p=f'Dengarkan: {who} harus {first} sebelum {second}. Setelah itu ia {third}. Manakah tindakan pertama?'
                c=first; w=[second,third,fourth]; e=f'Kata "sebelum" menetapkan {first} sebagai tindakan yang mendahului {second} dan {third}.'
            else:
                p=f'Dengarkan: {who} sudah {first} dan {second}, tetapi belum {third}. Apa petunjuk berikutnya?'
                c=third; w=[first,second,fourth]; e=f'Dua langkah pertama sudah selesai. Langkah berikutnya yang belum dilakukan adalah {third}.'
            add(1,n,p,c,w,e)
        else:
            k=i%10; a,b,c,d=routine[k]
            p=(f'Dengarkan petunjuk acak untuk {who}. {c.capitalize()} dilakukan setelah {b}. '
               f'{a.capitalize()} dilakukan sebelum {b}. {d.capitalize()} paling akhir. Urutan mana yang memenuhi semua petunjuk?')
            correct=f'{a} → {b} → {c} → {d}'
            wrong=[f'{b} → {a} → {c} → {d}',f'{a} → {c} → {b} → {d}',f'{a} → {b} → {d} → {c}']
            e=f'{a.capitalize()} sebelum {b}; {c} setelah {b}; {d} terakhir. Satu-satunya urutan yang memenuhi ketiganya ialah {correct}.'
            add(1,n,p,correct,wrong,e,rationale="Tiga hubungan urutan membentuk satu urutan empat tindakan; tiga opsi lain melanggar satu hubungan.")


def topic2():
    for n in range(1,101):
        i=n-1; who=pick(NAMES,i); obj=pick(OBJECTS,i,3); place=pick(HUMAN_PLACES,i,5)
        mode=i%5
        if n<=30:
            if mode==0:
                p=f'{who} meminjamkan {obj} kepada temannya. Apa ucapan terima kasih yang tepat?'
                c='Terima kasih sudah meminjamkan '+obj+'.'; w=['Cepat berikan '+obj+' itu!','Aku tidak mau bicara.','Kenapa kamu di sini?']
                e=f'Ucapan "terima kasih" menunjukkan penghargaan setelah menerima pinjaman {obj}.'
            elif mode==1:
                p=f'{who} ingin meminjam {obj} milik teman. Apa yang sebaiknya ia katakan?'
                c='Bolehkah aku meminjam '+obj+'?'; w=['Aku ambil '+obj+' sekarang.','Berikan '+obj+'!','Aku tidak peduli.']
                e=f'{who} perlu meminta izin. Kalimat tanya "Bolehkah aku meminjam {obj}?" menyampaikan maksud dengan santun.'
            elif mode==2:
                p=f'{who} tidak sengaja menjatuhkan {obj} teman. Ucapan yang sesuai adalah ...'
                c='Maaf, aku tidak sengaja menjatuhkan '+obj+'.'; w=['Itu bukan urusanku.','Kamu yang salah.','Aku pergi saja.']
                e=f'Karena {who} tidak sengaja menjatuhkan {obj}, ia perlu mengakui kejadian dan meminta maaf.'
            elif mode==3:
                p=f'{who} bertemu tetangga pada pagi hari. Sapaan yang sesuai ialah ...'
                c='Selamat pagi.'; w=['Selamat tidur.','Aku tidak mau menyapa.','Berikan jalan!']
                e='Sapaan "Selamat pagi" sesuai dengan waktu pagi dan disampaikan dengan sopan.'
            else:
                p=f'{who} diminta menyebut tempat belajar. Ia belajar di {place}. Jawaban yang sesuai adalah ...'
                c='Aku belajar di '+place+'.'; w=['Aku membawa '+obj+'.','Aku tinggal di laut.','Aku tidak punya jawaban.']
                e=f'Pertanyaan meminta tempat belajar; informasi yang diberikan ialah {place}. Jadi jawabannya "Aku belajar di {place}."'
        elif n<=60:
            if mode==0:
                p=f'{who} bercerita, "Aku suka membaca di {place}." Pertanyaan yang masih sesuai dengan ceritanya adalah ...'
                c='Buku apa yang kamu suka baca?'; w=['Mengapa sepatumu hilang?','Siapa yang memenangkan lomba lari?','Berapa harga rumahmu?']
                e=f'Cerita {who} berkaitan dengan membaca. Menanyakan buku yang disukai tetap pada topik, sedangkan pilihan lain berpindah topik atau terlalu pribadi.'
            elif mode==1:
                p=f'Teman berkata kepada {who}, "Aku belum paham di mana {obj} harus diletakkan." Pertanyaan klarifikasi yang tepat adalah ...'
                c='Boleh jelaskan tempat untuk '+obj+'?'; w=['Mengapa kamu lambat?','Aku tidak akan mendengarkan.','Siapa yang membawa makanan?']
                e=f'Yang belum jelas adalah tempat {obj}. Pertanyaan yang tepat meminta penjelasan tentang tempat itu secara santun.'
            elif mode==2:
                p=f'{who} ingin bercerita bahwa ia senang bermain di {place}. Kalimat yang menyebut perasaan dan tempat adalah ...'
                c='Aku senang bermain di '+place+'.'; w=['Aku bermain di '+place+'.','Aku senang.','Aku menyimpan '+obj+' di tas.']
                e=f'Kalimat benar menyebut perasaan "senang" sekaligus tempat "{place}". Pilihan lain tidak memuat kedua informasi.'
            elif mode==3:
                p=f'{who} meminta giliran bicara ketika temannya belum selesai. Ucapan yang paling tepat adalah ...'
                c='Setelah kamu selesai, boleh aku bercerita?'; w=['Diam, sekarang giliranku!','Aku akan memotong ceritamu.','Ceritamu tidak penting.']
                e='Ucapan benar memberi kesempatan teman selesai dan meminta giliran secara santun.'
            else:
                p=f'{who} melihat {obj} tertinggal di {place}, tetapi tidak tahu milik siapa. Apa kalimat yang jujur?'
                c='Aku menemukan '+obj+' di '+place+'; aku belum tahu pemiliknya.'
                w=['Aku tahu pasti ini milik Rani.','Benda ini pasti milikku.','Tidak ada benda di '+place+'.']
                e=f'{who} hanya tahu lokasi {obj}, bukan pemiliknya. Jawaban benar membedakan hal yang dilihat dari hal yang belum diketahui.'
        else:
            if mode==0:
                p=f'{who} perlu meminjam {obj}. Ia harus menyapa, meminta izin, dan menyebut benda yang dimaksud. Kalimat mana memenuhi ketiganya?'
                c='Halo, bolehkah aku meminjam '+obj+'?'; w=['Halo, aku mengambil '+obj+'.','Bolehkah aku meminjam?','Berikan '+obj+' sekarang!']
                e=f'"Halo" adalah sapaan, "bolehkah" meminta izin, dan "{obj}" menyebut benda. Tiga syarat terpenuhi hanya pada jawaban itu.'
            elif mode==1:
                p=f'{who} melihat temannya sedih karena {obj} hilang. Ia ingin menunjukkan empati tanpa menuduh siapa pun. Ucapan mana tepat?'
                c='Aku ikut sedih. Mau kita cari '+obj+' bersama?'; w=['Kamu pasti ceroboh sekali.','Aku tahu siapa pencurinya, meski belum melihat.','Jangan bercerita kepadaku.']
                e=f'Jawaban benar mengakui perasaan teman dan menawarkan bantuan mencari {obj}, tanpa menuduh orang lain.'
            elif mode==2:
                p=f'Petunjuk untuk {who} hanya berbunyi "taruh {obj} di sana". Tempatnya belum jelas. Ia harus bertanya santun dan menyebut hal yang belum jelas. Pilih ucapannya.'
                c='Maaf, di mana tepatnya aku menaruh '+obj+'?'; w=['Aku tidak mau melakukannya.','Mengapa kamu berbicara?','Baik, aku tahu tempatnya.']
                e=f'Kata "di sana" belum menunjukkan tempat pasti. Pertanyaan benar meminta lokasi {obj} secara santun.'
            elif mode==3:
                p=f'{who} ingin bercerita tentang bermain di {place}, lalu memberi giliran temannya berbicara. Kalimat mana melakukan keduanya?'
                c='Aku bermain di '+place+'. Bagaimana pengalamanmu?'; w=['Aku bermain di '+place+'.','Kamu harus diam dan mendengarkanku.','Bagaimana pengalamanmu di rumah? Aku tak mau bercerita.']
                e=f'Jawaban benar menceritakan pengalaman di {place} dan mengundang teman berbicara kembali.'
            else:
                p=f'{who} menemukan {obj} di {place}. Ia belum tahu pemiliknya dan ingin meminta bantuan guru. Ucapan mana paling teliti dan santun?'
                c='Bu Guru, aku menemukan '+obj+' di '+place+'. Boleh bantu mencari pemiliknya?'
                w=['Bu Guru, '+obj+' ini pasti milik temanku.','Aku menemukan '+obj+', jadi boleh kuambil.','Ada benda hilang. Guru harus menebak sendiri.']
                e=f'Jawaban benar menyebut fakta {obj} di {place}, mengakui pemilik belum diketahui, dan meminta bantuan dengan sopan.'
        add(2,n,p,c,w,e,rationale="Satu opsi memenuhi seluruh syarat informasi dan kesantunan; tiga lainnya menghilangkan syarat atau menambah klaim tanpa bukti.")


def topic3():
    lex = list(SYLLABLES)
    safe = [w for w in lex if all(ch in "abcdefghijklmnopqrstuvwxyz" for ch in w)]
    for n in range(1,101):
        i=n-1; word=safe[(i*11)%len(safe)]; left,right=SYLLABLES[word]
        if n<=30:
            mode=i%3
            if mode==0:
                p=f'Huruf pertama pada kata "{word}" adalah ...'; c=word[0]; w=alt(list("bcdfghjklmnprst"),c,i)
                e=f'Kata {word} dibaca dari kiri ke kanan. Huruf paling kiri adalah {c}.'
            elif mode==1:
                p=f'Huruf terakhir pada kata "{word}" adalah ...'; c=word[-1]; w=alt(list("aiueo"),c,i)
                e=f'Huruf paling kanan pada kata {word} ialah {c}.'
            else:
                p=f'Pada kata "{word}", bunyi awal suku kata pertama "{left}" adalah huruf ...'; c=left[0]; w=alt(list("bcdfghjklmnprst"),c,i)
                e=f'Suku kata {left} dimulai dengan bunyi huruf {c}, lalu bunyi vokal {left[1]}.'
        elif n<=60:
            mode=i%3
            if mode==0:
                p=f'Gabungkan suku kata "{left}" dan "{right}". Kata apa yang terbentuk?'; c=word
                candidates=[right+left,left+alt(list("aiueo"),right[-1],i,1)[0]+right[0],right+right]+[x for x in safe if x!=word]
                w=list(dict.fromkeys(x for x in candidates if x!=word))[:3]
                e=f'Suku kata {left} dibaca dahulu, lalu {right}; keduanya membentuk kata {word}.'
            elif mode==1:
                p=f'Kata "{word}" dapat dibagi menjadi dua suku kata. Pembagian yang tepat adalah ...'; c=f'{left}-{right}'
                candidates=[f'{word[0]}-{word[1:]}',f'{word[:3]}-{word[3]}',f'{right}-{left}',f'{word[0]}-{word[1]}-{word[2:]}']
                candidates += [f'{SYLLABLES[x][0]}-{SYLLABLES[x][1]}' for x in safe if x!=word]
                w=list(dict.fromkeys(x for x in candidates if x!=c))[:3]
                e=f'Bunyi kata {word} dibagi setelah dua huruf pertama: {left}-{right}.'
            else:
                p=f'Pada kata "{word}", suku kata kedua adalah ...'; c=right; w=[left,word[:3],word[-1]]
                e=f'Kata {word} dapat dibaca {left}-{right}. Bagian setelah tanda pemisah ialah {right}.'
        else:
            # Select a target whose first consonant, first vowel and final
            # vowel can each be contradicted by at least one real word.
            candidates=[]
            for candidate in safe:
                a=[x for x in safe if x!=candidate and x[0]==candidate[0] and x[1]!=candidate[1]]
                b=[x for x in safe if x!=candidate and x[1]==candidate[1] and x[-1]!=candidate[-1]]
                cset=[x for x in safe if x!=candidate and x[-1]==candidate[-1] and x[0]!=candidate[0]]
                if a and b and cset: candidates.append((candidate,a,b,cset))
            word,a,b,cset=candidates[(i*7)%len(candidates)]
            wrong=[a[i%len(a)],b[(i//2)%len(b)],cset[(i//3)%len(cset)]]
            if len(set(wrong+[word]))!=4:
                merged=[x for x in dict.fromkeys(a+b+cset) if x!=word]
                wrong=merged[:3]
            p=f'Pilih kata dengan urutan huruf "{word[0]}-{word[1]}-{word[2]}-{word[-1]}".'
            c=word; w=wrong
            e=f'Kata {word} memiliki urutan huruf {word[0]}-{word[1]}-{word[2]}-{word[-1]}. Periksa posisi huruf pada setiap pilihan; hanya {word} yang cocok.'
        add(3,n,p,c,w,e,rationale="Kata dan pembagian suku kata dipilih dari daftar kata sederhana; posisi huruf diperiksa langsung terhadap empat opsi.")


def topic4():
    for n in range(1,101):
        i=n-1; who=pick(NAMES,i); other=pick(NAMES,i,11); obj=pick(OBJECTS,i,2)
        place=pick(HUMAN_PLACES,i,3); later=pick(HUMAN_PLACES,i,10)
        if later==place: later=HUMAN_PLACES[(HUMAN_PLACES.index(place)+1)%len(HUMAN_PLACES)]
        mode=i%4
        if n<=30:
            text=f'{who} membawa {obj} ke {place}.'
            if mode==0:
                p=f'Bacalah: "{text}" Siapa yang membawa {obj}?'; c=who; w=alt(NAMES,c,i)
                e=f'Nama yang disebut sebagai pembawa {obj} adalah {who}.'
            elif mode==1:
                p=f'Bacalah: "{text}" Apa yang dibawa {who}?'; c=obj; w=alt(OBJECTS,c,i)
                e=f'Kalimat menyebut {who} membawa {obj}, bukan benda pada pilihan lain.'
            else:
                p=f'Bacalah: "{text}" Ke mana {who} membawa {obj}?'; c=place; w=alt(PLACES,c,i)
                e=f'Kata "ke {place}" menunjukkan tempat tujuan {who}.'
        elif n<=60:
            if mode==0:
                text=f'{who} mengambil {obj}. Ia meletakkannya di {place}.'
                p=f'Bacalah: "{text}" Kata "Ia" menunjuk kepada siapa?'; c=who; w=[other,obj,place]
                e=f'Kata "Ia" menggantikan nama orang yang dibicarakan, yaitu {who}.'
            elif mode==1:
                text=f'{who} membawa {obj} ke {place}. {other} menunggu di {later}.'
                p=f'Bacalah: "{text}" Siapa yang berada di {later}?'; c=other; w=[who,obj,place]
                e=f'Kalimat kedua secara jelas menyebut {other} menunggu di {later}.'
            elif mode==2:
                text=f'{who} mengambil {obj} dari {place}. Setelah itu, {who} berjalan ke {later}.'
                p=f'Bacalah: "{text}" Dari mana {who} mengambil {obj}?'; c=place; w=[later,"sekolah","jalan"]
                e=f'Kata "dari {place}" menunjukkan tempat asal {obj}; {later} adalah tujuan setelahnya.'
            else:
                text=f'{who} menaruh {obj} di {place}. Sesudah itu, {who} menutup pintu.'
                p=f'Bacalah: "{text}" Apa yang dilakukan sesudah menaruh {obj}?'; c="menutup pintu"; w=["menaruh " + obj,"membuka buku","mencuci gelas"]
                e=f'Kata "sesudah itu" menghubungkan tindakan berikutnya, yaitu menutup pintu.'
        else:
            if mode==0:
                text=f'{who} menaruh {obj} di {place}. {other} memindahkan {obj} ke {later}. {who} kembali ke {place}.'
                p=f'Bacalah tiga kalimat ini: "{text}" Di mana {obj} berada pada akhir cerita?'
                c=later; w=[place,"di tangan " + who,"tidak disebutkan"]
                e=f'{obj.capitalize()} mula-mula di {place}, lalu dipindahkan {other} ke {later}. Kembalinya {who} ke {place} tidak memindahkan {obj}.'
            elif mode==1:
                text=f'{who} membawa {obj} ke {place}. {other} membawa buku ke {later}. Mereka bertemu sesudah itu.'
                p=f'Bacalah: "{text}" Pernyataan mana yang pasti benar dari bacaan?'
                c=f'{other} membawa buku ke {later}.'
                w=[f'{who} membawa buku ke {later}.',f'{other} membawa {obj} ke {place}.',f'Mereka bertemu di {place}.']
                e=f'Bacaan secara jelas menyebut {other} membawa buku ke {later}. Tempat pertemuan tidak disebut, jadi tidak boleh ditebak.'
            elif mode==2:
                text=f'{who} melihat {obj} di {place}. {other} mengambil {obj}. Tidak ada kalimat tentang warna {obj}.'
                p=f'Bacalah: "{text}" Pertanyaan mana yang belum bisa dijawab dari bacaan?'
                c=f'Apa warna {obj}?'; w=[f'Siapa melihat {obj}?',f'Di mana {obj} mula-mula?',f'Siapa mengambil {obj}?']
                e=f'Bacaan menyebut pengamat, tempat awal, dan orang yang mengambil {obj}. Warna {obj} tidak disebutkan.'
            else:
                text=f'{who} membawa {obj} dari {place} ke {later}. {other} menunggu di {place}. Lalu {who} kembali tanpa {obj}.'
                p=f'Bacalah: "{text}" Pasangan orang dan tempat pada akhir cerita yang pasti benar adalah ...'
                c=f'{other} di {place}'; w=[f'{other} di {later}',f'{who} di {later}',f'{other} membawa {obj}']
                e=f'{other} menunggu di {place} dan tidak diceritakan berpindah. {who} kembali, jadi bukan tetap di {later}.'
        images=[]
        if n%10==0:
            filename=image_for(4,n,"Kartu bacaan",[("TOKOH",who),("BENDA",obj),("TEMPAT",place)],"Gambar membantu membaca; teks soal tetap lengkap.")
            p=f'[GAMBAR: {filename}]\n'+p; images=[filename]
        add(4,n,p,c,w,e,images,rationale="Jawaban ditelusuri dari tokoh, benda, lokasi, atau informasi yang secara eksplisit ada/tidak ada pada bacaan.")


def misspell(word):
    # A plausible but unmistakably different letter sequence.
    if len(word)<4: return word+"a"
    return word[0]+word[2]+word[1]+word[3:]


def topic5():
    simple=list(SYLLABLES)
    for n in range(1,101):
        i=n-1; who=pick(NAMES,i); word=SPELL_WORDS[(i*11)%len(SPELL_WORDS)]; place=pick(PLACES,i,4)
        mode=i%3
        if n<=30:
            if mode==0:
                p=f'Pilih tulisan kata yang tepat untuk bunyi "{word}".'; c=word
                w=[misspell(word),word[:-1]+alt(list("aiueo"),word[-1],i,1)[0],word[0]+alt(list("aiueo"),word[1],i,1)[0]+word[2:]]
                e=f'Kata {word} terdiri dari huruf {", ".join(word)} secara berurutan. Pilihan lain menukar atau mengganti huruf.'
            elif mode==1:
                p=f'{who} menulis nama sendiri. Bentuk awal huruf yang tepat untuk nama orang adalah ...'; c=who
                w=[who.lower(),who.upper(),who[0].lower()+who[1:].upper()]
                e=f'Nama orang diawali huruf kapital dan diikuti huruf kecil, sehingga ditulis {who}.'
            else:
                p=f'Pilih kata yang mempunyai spasi tepat dalam frasa "{word} {place}".'; c=f'{word} {place}'
                w=[f'{word}{place}',f'{word},{place}',f'{word}-{place}']
                e=f'Kedua kata berbeda ditulis dengan satu spasi: {word} {place}.'
        elif n<=60:
            sentence=f'{who} membawa {word}.'
            if mode==0:
                p=f'Pilih tulisan untuk berita bahwa {who} membawa {word} dengan huruf kapital dan tanda akhir yang tepat.'; c=sentence
                w=[sentence[0].lower()+sentence[1:],sentence[:-1],sentence[:-1]+'?']
                e=f'Kalimat berita dimulai huruf kapital pada {who} dan diakhiri tanda titik.'
            elif mode==1:
                p=f'{who} ingin menanyakan letak {word}. Manakah kalimat tanya yang ditulis tepat?'; c=f'Di mana {word}?'
                w=[f'di mana {word}?',f'Di mana {word}.',f'Dimana{word}?']
                e=f'Kalimat tanya dimulai huruf kapital, memakai spasi antarkata, dan diakhiri tanda tanya: "Di mana {word}?"'
            else:
                p=f'Tiga kartu kata bertuliskan "{who}", "membawa", dan "{word}". Susunan kalimat berita yang tepat adalah ...'; c=sentence
                w=[f'{word} {who} membawa.',f'{who} {word} membawa.',f'membawa {who} {word}.']
                e=f'Urutan pelaku, kegiatan, dan benda adalah {who} membawa {word}. Tanda titik menutup kalimat berita.'
        else:
            good=f'{who} menyalin kata {word} di buku. Ia membaca kembali kata {word}.'
            p=f'{who} menyalin kata "{word}" di buku, lalu membacanya kembali. Pilih dua kalimat yang ejaannya tepat dan urutannya sesuai cerita.'
            c=good
            w=[f'{who.lower()} menyalin kata {word} di buku. Ia membaca kembali kata {word}.',
               f'{who} menyalin kata {word} di buku. Ia membaca kembali kata {misspell(word)}.',
               f'{who} membaca kembali kata {word}. Ia menyalin kata {word} di buku.']
            e=f'Cerita dimulai saat {who} menyalin kata {word}, lalu membacanya kembali. Nama diawali kapital, ejaan kata {word} tetap sama, dan tiap kalimat diakhiri titik.'
        add(5,n,p,c,w,e,rationale="Hanya satu pilihan memenuhi ejaan kata, kapitalisasi, spasi/tanda akhir, dan urutan cerita yang dinyatakan.")


def topic6():
    for n in range(1,101):
        i=n-1
        people=[NAMES[(i*7+j*9)%len(NAMES)] for j in range(3)]
        things=[OBJECTS[(i*5+j*7)%len(OBJECTS)] for j in range(3)]
        if len(set(people))<3 or len(set(things))<3: raise ValueError((n,people,things))
        filename=image_for(6,n,"Siapa membawa apa?",list(zip(people,things)),"Baca dari atas ke bawah.")
        image=[filename]
        fact='; '.join(f'{p} membawa {o}' for p,o in zip(people,things))
        if n<=30:
            target=i%3
            if i%2==0:
                p=f'[GAMBAR: {filename}]\nKartu menunjukkan: {fact}. Apa yang dibawa {people[target]}?'
                c=things[target]; w=[things[(target+1)%3],things[(target+2)%3],next(o for o in OBJECTS if o not in things)]
                e=f'Pada kartu, baris {people[target]} berpasangan dengan {things[target]}. Jadi {people[target]} membawa {things[target]}.'
            else:
                p=f'[GAMBAR: {filename}]\nKartu menunjukkan: {fact}. Siapa yang membawa {things[target]}?'
                c=people[target]; w=[people[(target+1)%3],people[(target+2)%3],next(x for x in NAMES if x not in people)]
                e=f'Cari {things[target]} pada kartu. Benda itu berada pada baris {people[target]}.'
        elif n<=60:
            target=i%3; where=pick(PLACES,i,2)
            if i%2==0:
                p=f'[GAMBAR: {filename}]\nKartu menunjukkan: {fact}. Teks: "{things[target].capitalize()} diletakkan di {where}." Benda siapa yang kini di {where}?'
                c=people[target]; w=[people[(target+1)%3],people[(target+2)%3],"tidak diketahui"]
                e=f'Benda yang diletakkan di {where} ialah {things[target]}. Pada gambar, {things[target]} dibawa {people[target]}.'
            else:
                p=f'[GAMBAR: {filename}]\nKartu menunjukkan: {fact}. Teks: "Benda {people[target]} dibawa ke {where}." Benda apa yang dibawa ke {where}?'
                c=things[target]; w=[things[(target+1)%3],things[(target+2)%3],"tidak disebutkan"]
                e=f'Teks menunjuk benda milik {people[target]}; pada gambar benda itu {things[target]}. Jadi {things[target]} dibawa ke {where}.'
        else:
            target=i%3; other=(target+1)%3; remain=(target+2)%3
            departure_places=[x for x in HUMAN_PLACES if x!="kelas"]
            place_a=pick(departure_places,i,3); place_b=pick(departure_places,i,10)
            if place_b==place_a: place_b=next(x for x in departure_places if x!=place_a)
            p=(f'[GAMBAR: {filename}]\nKartu menunjukkan: {fact}. '
               f'Teks: "Anak yang membawa {things[target]} pergi ke {place_a}. '
               f'Anak yang membawa {things[other]} pergi ke {place_b}. Anak ketiga tetap di kelas." Siapa yang tetap di kelas?')
            c=people[remain]; w=[people[target],people[other],"tidak dapat diketahui"]
            e=(f'{people[target]} membawa {things[target]} dan pergi ke {place_a}. '
               f'{people[other]} membawa {things[other]} dan pergi ke {place_b}. '
               f'Satu-satunya anak yang tersisa ialah {people[remain]}.')
        add(6,n,p,c,w,e,image,rationale="Peta pasangan orang-benda pada gambar dan informasi teks digabung; soal sulit diselesaikan dengan eliminasi dua dari tiga orang.")


STORIES = [
    ("menemukan biji", "menanam biji", "menyiram tanah", "melihat tunas"),
    ("mencari buku", "menemukan buku", "membaca buku", "mengembalikan buku"),
    ("mengambil kertas", "menggambar bunga", "mewarnai gambar", "menempel gambar"),
    ("memakai jas hujan", "keluar rumah", "berjalan di bawah hujan", "menjemur jas hujan"),
    ("menyiapkan gelas", "menuang air", "minum air", "mencuci gelas"),
    ("membuka kotak", "mengambil pita", "mengikat kado", "memberi kado"),
    ("mengambil sapu", "menyapu kamar", "mengumpulkan sampah", "membuang sampah"),
    ("membuka tas", "mengambil buku", "membaca cerita", "menyimpan buku"),
    ("mencuci tangan", "mengambil piring", "makan bersama", "mencuci piring"),
    ("memilih bunga", "menaruh bunga di vas", "mengisi vas dengan air", "meletakkan vas di meja"),
    ("memilih bibit", "menyiapkan pot", "menanam bibit", "menyiram pot"),
    ("mencari sepatu", "menemukan sepatu", "memakai sepatu", "berjalan ke taman"),
    ("membawa buku", "meminjamkan buku", "menunggu teman membaca", "menerima buku kembali"),
    ("menemukan botol", "mengisi botol", "menutup botol", "menyimpan botol"),
    ("memilih kain", "melipat kain", "menaruh kain di lemari", "menutup lemari"),
    ("membuka jendela", "melihat burung", "menggambar burung", "menutup jendela"),
    ("mengambil krayon", "membuat garis", "menggambar rumah", "merapikan krayon"),
    ("melihat daun kering", "mengumpulkan daun", "menaruh daun di keranjang", "membuang daun"),
    ("mendengar bel", "merapikan meja", "berbaris di pintu", "masuk kelas"),
    ("membuka buku resep", "menyiapkan buah", "mencuci buah", "makan buah"),
]


def topic7():
    for n in range(1,101):
        i=n-1; who=pick(NAMES,i); a,b,c,d=STORIES[(i*7)%len(STORIES)]
        if n<=30:
            p=f'Cerita: {who} {a}, lalu {b}. Apa yang dilakukan lebih dahulu?'
            good=a; wrong=[b,c,d]; e=f'Kata "lalu" menunjukkan bahwa {a} terjadi sebelum {b}.'
        elif n<=60:
            if i%2==0:
                p=f'Cerita: {who} {a}. Sesudah itu ia {b}. Akhirnya ia {c}. Apa yang terjadi tepat sebelum {c}?'
                good=b; wrong=[a,c,d]; e=f'Urutannya {a}, {b}, kemudian {c}. Tepat sebelum {c} adalah {b}.'
            else:
                p=f'Cerita: Mula-mula {who} {a}. Ia lalu {b} dan {c}. Kalimat mana menceritakan kembali bagian awal?'
                good=f'{who} {a}.'; wrong=[f'{who} {b}.',f'{who} {c}.',f'{who} {d}.']
                e=f'Bagian awal dimulai dengan kata "mula-mula", yaitu saat {who} {a}.'
        else:
            p=f'Cerita: {who} {a}. Lalu ia {b}. Sesudah itu ia {c}. Terakhir ia {d}. Ringkasan mana menjaga semua peristiwa dan urutannya?'
            good=f'{who} {a}, {b}, {c}, lalu {d}.'
            wrong=[f'{who} {b}, {a}, {c}, lalu {d}.',f'{who} {a}, {c}, {b}, lalu {d}.',f'{who} {a}, {b}, {d}, lalu {c}.']
            e=f'Cerita bergerak dari {a} ke {b}, lalu {c}, dan berakhir pada {d}. Hanya satu ringkasan mempertahankan keempat urutan itu.'
        images=[]
        if n%10==0:
            filename=image_for(7,n,"Empat peristiwa",[("AWAL",a),("LALU",b),("KEMUDIAN",c),("AKHIR",d)],"Kartu membantu mengingat urutan cerita.")
            p=f'[GAMBAR: {filename}]\n'+p; images=[filename]
        add(7,n,p,good,wrong,e,images,rationale="Urutan jawaban dibandingkan dengan penanda waktu awal, lalu, sesudah itu, dan terakhir.")


def topic8():
    actions=[("bermain bola","di halaman"),("membaca buku","di teras"),("menggambar bunga","di kelas"),("menyiram tanaman","di taman"),("membantu ibu","di dapur"),("mencuci tangan","di rumah"),("berjalan pagi","di jalan"),("menata buku","di kamar"),("menanam biji","di kebun"),("membuat kartu","di kelas")]
    feelings=["senang","bangga","tenang","gembira","puas"]
    for n in range(1,101):
        i=n-1; who=pick(NAMES,i); action,where=actions[(i*7)%len(actions)]; feeling=feelings[i%len(feelings)]
        other_action,other_where=actions[((i*7)+3)%len(actions)]
        if other_where==where: other_where="di rumah" if where!="di rumah" else "di taman"
        if n<=30:
            p=f'{who} bercerita tentang dirinya: ia {action} {where}. Kalimat pengalaman yang sesuai adalah ...'
            good=f'Aku {action} {where}.'
            wrong=[f'Aku {other_action} {where}.',f'Aku {action} {other_where}.',f'Dia {action} {where}.']
            e=f'Cerita pengalaman diri memakai "Aku" dan menyebut kegiatan {action} serta tempat {where} dengan tepat.'
        elif n<=60:
            p=f'{who} menulis: "Aku {action} {where}." Sesudah itu ia pulang. Pilih kalimat kedua yang membuat cerita tetap runtut.'
            good='Sesudah itu, aku pulang.'
            wrong=['Sebelum itu, aku pulang.','Besok aku belum pergi.','Aku tidak pernah '+action+'.']
            e=f'Kata "sesudah itu" menunjukkan pulang terjadi setelah {action} {where}, sesuai cerita awal.'
        else:
            p=f'{who} bercerita: pertama aku {action} {where}; lalu aku {other_action} {other_where}; aku merasa {feeling}. Pilih tulisan tiga kalimat yang sesuai dan rapi.'
            good=f'Aku {action} {where}. Lalu aku {other_action} {other_where}. Aku merasa {feeling}.'
            wrong=[f'Aku {other_action} {other_where}. Lalu aku {action} {where}. Aku merasa {feeling}.',
                   f'aku {action} {where}. Lalu aku {other_action} {other_where}. Aku merasa {feeling}.',
                   f'Aku {action} {where}. Lalu aku {other_action} {other_where}. Aku merasa sedih.']
            e=f'Urutan yang benar ialah {action} {where}, lalu {other_action} {other_where}. Tulisan harus dimulai kapital, diakhiri titik, dan menyebut perasaan {feeling}.'
        images=[]
        if n%10==0:
            filename=image_for(8,n,"Kartu pengalaman",[("PERTAMA",action),("TEMPAT",where),("PERASAAN",feeling)],"Gunakan kartu untuk mengingat pengalaman.")
            p=f'[GAMBAR: {filename}]\n'+p; images=[filename]
        add(8,n,p,good,wrong,e,images,rationale="Kunci mempertahankan sudut pandang aku, kegiatan, tempat, urutan, perasaan, dan tanda baca yang dinyatakan.")


def generate():
    for fn in (topic1,topic2,topic3,topic4,topic5,topic6,topic7,topic8): fn()
    if len(items)!=800: raise ValueError(f"expected 800 items, got {len(items)}")
    OUT.mkdir(parents=True,exist_ok=True)
    for topic,(slug,title,semester) in enumerate(TOPICS,1):
        folder=OUT/slug; folder.mkdir(parents=True,exist_ok=True)
        rows=[x for x in items if x.topic==topic]
        if len(rows)!=100: raise ValueError((title,len(rows)))
        for band,expected in (("mudah",30),("sedang",30),("sulit",40)):
            if sum(x.band==band for x in rows)!=expected: raise ValueError((title,band))
        with (folder/"impor.csv").open("w",encoding="utf-8-sig",newline="") as f:
            w=csv.writer(f,lineterminator="\n")
            w.writerow(["mapel","kelas","tingkat","soal","a","b","c","d","kunci","bahasan","gambar","kesulitan"])
            for q in rows:
                w.writerow(["bahasa-indonesia","sd_1","advanced" if q.band=="sulit" else "basic",q.prompt,*q.options,q.key,q.explanation," | ".join(q.images),{"mudah":"mudah","sedang":"sedang","sulit":"susah"}[q.band]])
        report={"mapel":title,"kelas":"1 SD","semester":semester,"total":len(rows),
                "tingkat":{"mudah":sum(x.band=="mudah" for x in rows),"sedang":sum(x.band=="sedang" for x in rows),"sulit":sum(x.band=="sulit" for x in rows)},
                "gambar":sorted({name for x in rows for name in x.images}),"checks":{"unique_prompt":len({re.sub(r"\W+"," ",x.prompt.lower()).strip() for x in rows})==100,
                "four_distinct_options":all(len(set(x.options))==4 for x in rows),"valid_key":all(x.key in "ABCD" for x in rows)}}
        (folder/"audit.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        readme=f"""# {title} — Kelas 1 SD

Semester {semester}. Berkas `impor.csv` memuat 100 soal pilihan ganda: mudah 30, sedang 30, sulit 40. Kolom kesulitan dan kode mapel/kelas sudah mengikuti format impor Project Pintar.

## Isi folder

1. `impor.csv` — soal, empat pilihan, kunci, pembahasan, tingkat, dan nama gambar.
2. `gambar/` — ilustrasi PNG yang dirujuk kolom `gambar` dan penanda `[GAMBAR: nama.png]`.
3. `audit.json` — ringkasan jumlah serta pemeriksaan struktur.

## Catatan mutu

1. Soal ditulis khusus untuk bank ini dan disesuaikan dengan lingkup CP Fase A serta materi kelas 1. Naskah tidak menyalin soal buku.
2. Tingkat sulit memakai penalaran beberapa langkah dengan kosakata tetap dekat dengan pengalaman kelas 1. Label ini adalah tingkat tantangan internal, bukan pengesahan atau klaim setara lomba tertentu.
3. Pilihan ganda hanya mengukur pengenalan/pemahaman. Keterampilan menyimak, berbicara, dan menulis tetap perlu diamati lewat praktik lisan atau tulisan oleh pendamping/guru.
4. Pembahasan menyatakan alasan kunci. Penanda gambar muncul di soal; teks juga menyertakan informasi penting agar soal tetap dapat dibacakan.

## Rujukan

1. [CP Fase A, Keputusan BSKAP 046/H/KR/2025]({CP}).
2. [Panduan Mata Pelajaran Bahasa Indonesia 2025, bagian Fase A]({GUIDE}).
3. [Buku Bahasa Indonesia kelas I edisi revisi, sebagai inspirasi tingkat bahasa]({BOOK}).
4. [Panduan Pembelajaran dan Asesmen 2025]({ASSESS}).
"""
        (folder/"README.md").write_text(readme,encoding="utf-8")
    index=["# Bank Soal Bahasa Indonesia — Kelas 1 SD","",
           "Delapan materi, masing-masing 100 soal (mudah 30, sedang 30, sulit 40). Semua berkas berupa CSV untuk diimpor satu materi per batch. Gambar berada di subfolder `gambar/` pada folder materi masing-masing.","",
           "## Materi",""]
    for n,(slug,title,semester) in enumerate(TOPICS,1):
        index.append(f"{n}. [Semester {semester}: {title}]({slug}/README.md) — [impor.csv]({slug}/impor.csv).")
    index += ["","## Catatan penggunaan","",
              "1. Pilih Bahasa Indonesia, kelas SD 1, hak penggunaan, dan sumber pada halaman impor. `impor.csv` sudah mengisi kode `bahasa-indonesia` dan `sd_1`; sesuaikan bila antarmuka meminta pilihan manual.",
              "2. Unggah CSV bersama semua PNG dari folder `gambar/` materi itu. Nama gambar harus sama persis dengan isi kolom gambar.",
              "3. Periksa pratinjau seluruh soal dan gambar saat melakukan impor ulang. Status data bank diperiksa di aplikasi.",
              "4. Pembagian topik mengikuti peta kurikulum kelas 1 Project Pintar dan ruang lingkup CP Fase A. Panduan resmi menegaskan perkembangan Fase A berlangsung pada kelas 1–2; susunan per semester di sini adalah pemetaan untuk kelas 1.",
              "5. Soal sulit dirancang sebagai penalaran berlapis untuk kelas 1. Tidak ada standar nasional yang mengesahkan level olimpiade Bahasa Indonesia kelas 1; label sulit tidak mengklaim sertifikasi lomba.",
              "6. Pilihan ganda tidak menggantikan asesmen praktik berbicara, menyimak, dan menulis.","",
              "## Sumber resmi","",
              f"1. [Capaian Pembelajaran Fase A]({CP}).",
              f"2. [Panduan Mata Pelajaran Bahasa Indonesia 2025]({GUIDE}).",
              f"3. [Buku siswa Bahasa Indonesia kelas I]({BOOK}).",
              f"4. [Panduan Pembelajaran dan Asesmen 2025]({ASSESS}).","",
              f"Jumlah gambar unik: {len(image_records)}. Total soal: {len(items)}.",""]
    (OUT/"README.md").write_text("\n".join(index),encoding="utf-8")
    print(json.dumps({"questions":len(items),"topics":8,"images":len(image_records),"output":str(OUT)},ensure_ascii=False))


if __name__=="__main__":
    generate()

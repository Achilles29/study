#!/usr/bin/env python3
"""Create the reviewable Grade 1 mathematics question bank and illustrations."""
from __future__ import annotations

import csv
import hashlib
import json
import random
import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs/kurikulum/kelas-01-sd/bank-soal/matematika"
TOPICS = [
    ("01-bilangan-0-sampai-10", "Bilangan 0–10 dan banyak benda", 1),
    ("02-bilangan-sampai-20", "Bilangan sampai 20", 1),
    ("03-penjumlahan-sampai-20", "Penjumlahan sampai 20", 1),
    ("04-pengurangan-sampai-20", "Pengurangan sampai 20", 1),
    ("05-pola-gambar-dan-bilangan", "Pola gambar dan bilangan", 2),
    ("06-bangun-datar-dan-benda-ruang", "Bangun datar dan benda ruang", 2),
    ("07-panjang-berat-dan-waktu", "Panjang, berat, dan waktu awal", 2),
    ("08-data-gambar-sederhana", "Data gambar sederhana", 2),
]
CP = "https://kurikulum.kemendikdasmen.go.id/file/1753929861_manage_file.pdf"
GUIDE = "https://repositori.kemendikdasmen.go.id/33608/1/5.%20Final%20Panduan%20Mata%20Pelajaran%20Matematika_12_09_2025_Revisi%203.pdf"
BOOK = "https://repositori.kemendikdasmen.go.id/35868/1/Matematika-BS-KLS-I.pdf"
TEACHER = "https://repositori.kemendikdasmen.go.id/35861/"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
COLORS = ["#e85d75", "#2878b5", "#f2a900", "#38a169", "#815ac0", "#e17c24"]
SHAPE_NAMES = ["lingkaran", "segitiga", "segi empat"]

items: list[dict] = []
used_prompts: set[str] = set()
image_hashes: dict[str, str] = {}


def image_base(topic: int) -> Path:
    return OUT / TOPICS[topic - 1][0] / "gambar"


def new_canvas(title: str, height: int = 230):
    im = Image.new("RGB", (920, height), "#fffdf7")
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((10, 10, 910, height - 10), radius=22, outline="#284b63", width=4)
    d.text((34, 24), title, fill="#14364a", font=ImageFont.truetype(FONT_B, 30))
    return im, d


def save_image(topic: int, number: int, im: Image.Image) -> str:
    folder = image_base(topic)
    folder.mkdir(parents=True, exist_ok=True)
    name = f"{topic:02d}-{number:03d}.png"
    path = folder / name
    im.save(path, "PNG", optimize=True)
    if path.stat().st_size > 2_000_000:
        raise ValueError((name, "image exceeds 2 MB"))
    image_hashes[name] = hashlib.sha256(path.read_bytes()).hexdigest()
    return name


def dot_image(topic: int, number: int, groups: list[tuple[str, int]], title="Hitung dan bandingkan") -> str:
    height = 190 + len(groups) * 105
    im, d = new_canvas(title, height)
    font = ImageFont.truetype(FONT_B, 25)
    dot_r = 17
    for row, (label, count) in enumerate(groups):
        y = 118 + row * 100
        d.text((36, y + 8), label, fill="#243b53", font=font)
        cols = 10
        for k in range(count):
            x = 260 + (k % cols) * 58
            yy = y + (k // cols) * 48
            d.ellipse((x-dot_r, yy-dot_r, x+dot_r, yy+dot_r), fill=COLORS[row % len(COLORS)], outline="#173544", width=2)
    return save_image(topic, number, im)


def numberline_image(topic: int, number: int, low: int, high: int, marks=(), title="Garis bilangan") -> str:
    im, d = new_canvas(title, 230)
    y, left, right = 146, 72, 850
    d.line((left, y, right, y), fill="#284b63", width=5)
    f = ImageFont.truetype(FONT, 20)
    for value in range(low, high + 1):
        x = left + (right-left) * (value-low) / max(1, high-low)
        d.line((x, y-14, x, y+14), fill="#284b63", width=3)
        box = d.textbbox((0, 0), str(value), font=f)
        d.text((x-(box[2]-box[0])/2, y+24), str(value), fill="#243b53", font=f)
        if value in marks:
            d.ellipse((x-12, y-12, x+12, y+12), fill="#e85d75", outline="#173544", width=2)
    return save_image(topic, number, im)


def pattern_image(topic: int, number: int, sequence: list[str], title="Lihat susunan bentuk") -> str:
    im, d = new_canvas(title, 220)
    f = ImageFont.truetype(FONT_B, 24)
    for i, shape in enumerate(sequence):
        x = 70 + i * (780 / max(1, len(sequence) - 1))
        color = COLORS[i % len(COLORS)]
        if shape == "lingkaran":
            d.ellipse((x-32, 100, x+32, 164), fill=color, outline="#173544", width=3)
        elif shape == "segitiga":
            d.polygon([(x, 91), (x-39, 164), (x+39, 164)], fill=color, outline="#173544")
        elif shape == "segi empat":
            d.rectangle((x-32, 100, x+32, 164), fill=color, outline="#173544", width=3)
        else:
            d.text((x-10, 107), shape, fill=color, font=f)
    return save_image(topic, number, im)


def bar_image(topic: int, number: int, bars: list[tuple[str, int]], title="Panjang dengan satuan kubus") -> str:
    height = 180 + len(bars) * 82
    im, d = new_canvas(title, height)
    f = ImageFont.truetype(FONT_B, 23)
    cell = 50
    for row, (label, length) in enumerate(bars):
        y = 105 + row * 76
        d.text((34, y+8), label, fill="#243b53", font=f)
        for k in range(length):
            x = 235 + k * cell
            d.rectangle((x, y, x+cell, y+50), fill=COLORS[row % len(COLORS)], outline="#173544", width=2)
    return save_image(topic, number, im)


def chart_image(topic: int, number: int, rows: list[tuple[str, int]], title="Pilihan di kelas") -> str:
    height = 170 + len(rows) * 72
    im, d = new_canvas(title, height)
    label_font = ImageFont.truetype(FONT_B, 23)
    for row, (label, count) in enumerate(rows):
        y = 96 + row * 66
        d.text((32, y+8), label, fill="#243b53", font=label_font)
        for k in range(count):
            x = 245 + k * 52
            color = COLORS[row % len(COLORS)]
            d.ellipse((x, y, x+38, y+38), fill=color, outline="#173544", width=2)
    d.text((32, height-54), "● = satu pilihan", fill="#243b53", font=ImageFont.truetype(FONT, 19))
    return save_image(topic, number, im)


def num_options(correct: int, seed: int, ceiling: int = 30, floor: int = 0) -> list[str]:
    candidates = [correct-1, correct+1, correct+2, correct-2, correct+3, correct-3, correct+4, correct-4]
    wrong = []
    for value in candidates:
        if floor <= value <= ceiling and value != correct and str(value) not in wrong:
            wrong.append(str(value))
        if len(wrong) == 3:
            break
    if len(wrong) < 3:
        for value in range(floor, ceiling+1):
            if value != correct and str(value) not in wrong:
                wrong.append(str(value))
            if len(wrong) == 3:
                break
    return wrong


def add(topic: int, local: int, band: str, prompt: str, correct, wrong, explanation: str, image: str = "", why: str = ""):
    prompt = prompt.strip()
    if image:
        prompt = f"[GAMBAR: {image}]\n{prompt}"
    signature = str(topic) + ":" + re.sub(r"\W+", " ", prompt.lower()).strip()
    if signature in used_prompts:
        raise ValueError((topic, local, "duplicate prompt", prompt))
    used_prompts.add(signature)
    opts = [str(correct)] + [str(x) for x in wrong]
    norms = [re.sub(r"\s+", " ", x.strip()).casefold() for x in opts]
    if len(opts) != 4 or len(set(norms)) != 4:
        raise ValueError((topic, local, "duplicate choices", opts))
    rot = (local * 5 + topic * 3) % 4
    opts = opts[rot:] + opts[:rot]
    key = "ABCD"[opts.index(str(correct))]
    if not explanation:
        raise ValueError((topic, local, "missing explanation"))
    if len(explanation.strip()) < 20:
        explanation = explanation.strip() + " Periksa aturan pada tiap langkah."
    items.append({"topic":topic,"local":local,"band":band,"prompt":prompt,"options":opts,"key":key,
                  "explanation":explanation.strip(),"image":image,
                  "why":why or "Jawaban diperiksa kembali dengan menghitung, membandingkan, atau mengikuti aturan yang diberikan."})


def add_num(topic, n, band, prompt, answer, explanation, ceiling=30, floor=0, image="", wrong=None, why=""):
    add(topic,n,band,prompt,str(answer),wrong if wrong is not None else num_options(int(answer), n+topic*13, ceiling, floor),explanation,image,why)


def phrase_num(n: int) -> str:
    return {0:"nol",1:"satu",2:"dua",3:"tiga",4:"empat",5:"lima",6:"enam",7:"tujuh",8:"delapan",9:"sembilan",10:"sepuluh",11:"sebelas",12:"dua belas",13:"tiga belas",14:"empat belas",15:"lima belas",16:"enam belas",17:"tujuh belas",18:"delapan belas",19:"sembilan belas",20:"dua puluh"}[n]


def topic1():
    # Counting, comparing, composing and placing quantities within 0–10.
    for n in range(1,31):
        i=n-1; mode=i%6; a=(i*3+1)%10; b=(i*5+2)%11
        if mode==0:
            img=dot_image(1,n,[("Titik",a)],"Kartu titik")
            add_num(1,n,"mudah", "Berapa banyak titik pada kartu?", a, f"Setiap titik dihitung satu kali. Jumlah seluruhnya {a}.",10,0,img,why="Membilang objek satu per satu tanpa melewatkan atau menghitung ulang.")
        elif mode==1:
            img=dot_image(1,n,[("Merah",a),("Biru",b)],"Dua kumpulan")
            ans="kumpulan merah" if a>b else "kumpulan biru" if b>a else "sama banyak"
            add(1,n,"mudah", "Pada gambar, kumpulan mana yang lebih banyak?", ans,
                ["kumpulan biru" if ans!="kumpulan biru" else "kumpulan merah","kumpulan merah dan biru sama banyak" if ans!="sama banyak" else "kumpulan merah", "tidak dapat dibandingkan"],
                f"Kumpulan merah berisi {a} titik dan kumpulan biru {b}. Karena {a} {'lebih besar' if a>b else 'lebih kecil' if a<b else 'sama dengan'} {b}, jawabannya {ans}.", img)
        elif mode==2:
            p=f"Angka yang dibaca ‘{phrase_num(a)}’ adalah ..."
            add_num(1,n,"mudah",p,a,f"Kata bilangan {phrase_num(a)} menyatakan lambang {a}.",10,0)
        elif mode==3:
            p=f"Di rak tersisa {a} kotak. Satu kotak ditambahkan. Banyak kotak sekarang ..."
            ans=a+1
            add_num(1,n,"mudah",p,ans,f"Satu kotak ditambahkan ke {a}; jadi {a}+1={ans}.",10,0)
        elif mode==4:
            p=f"Urutkan bilangan {a}, {b}, dan {min(10,(a+b)%11)} dari yang paling kecil. Bilangan pertama adalah ..."
            vals=[a,b,min(10,(a+b)%11)]; ans=min(vals)
            add_num(1,n,"mudah",p,ans,f"Nilainya dibandingkan pada urutan bilangan. Yang paling kecil dari {vals[0]}, {vals[1]}, dan {vals[2]} adalah {ans}.",10,0)
        else:
            start=min(9,a); nxt=start+1
            add_num(1,n,"mudah",f"Pada garis bilangan, setelah {start} datang bilangan ...",nxt,f"Bilangan setelah {start} satu langkah ke kanan ialah {nxt}.",10,0)
    for n in range(31,61):
        i=n-31; mode=i%6; total=5+(i//6)%6; first=(i//6)%(total+1); second=total-first
        if mode==0:
            add_num(1,n,"sedang",f"Lengkapi pasangan bilangan: {first} + □ = {total}.",second,f"Dari {total}, ambil {first}; sisanya {total}-{first}={second}.",10,0)
        elif mode==1:
            a=2+(i//6); b=10-a
            add_num(1,n,"sedang",f"Di piring ada {a} potong buah. Berapa lagi yang diperlukan agar jumlahnya 10?",10-a,f"Sepuluh tersusun dari {a} dan {10-a}; jadi perlu {10-a} potong lagi.",10,0)
        elif mode==2:
            x=(i//6)%6; y=(i//6+1)%6; z=x+y
            add_num(1,n,"sedang",f"Sebuah kotak berisi {z} kancing. {x} berwarna hijau. Berapa yang bukan hijau?",y,f"Jumlah seluruh kancing {z}; setelah {x} hijau dipisahkan, tersisa {z}-{x}={y}.",10,0)
        elif mode==3:
            step=1+(i//6%2); start=(i//6); miss=start+step
            add_num(1,n,"sedang",f"Pada urutan {start}, {start+step}, □, {start+3*step}, bilangan yang hilang adalah ...",start+2*step,f"Setiap suku bertambah {step}. Sesudah {start+step} adalah {start+2*step}.",10,0)
        elif mode==4:
            a=(i//6)%5+1; b=(i//6+2)%5+1; c=min(10,a+b)
            add_num(1,n,"sedang",f"Ada {a} kelereng di kantong kiri dan {b} di kantong kanan. Jika keduanya digabung, jumlahnya ...",c,f"Menggabungkan dua kelompok berarti menjumlahkan: {a}+{b}={c}.",10,0)
        else:
            a=i//6; b=a+2
            add_num(1,n,"sedang",f"Bilangan manakah yang tepat di tengah antara {a} dan {b}, jika jarak keduanya dua langkah?",a+1,f"Bilangan di tengah berjarak satu langkah dari masing-masing ujung: {a}, {a+1}, {b}.",10,0)
    for n in range(61,101):
        i=n-61; mode=i%8
        if mode==0:
            a=(i*3)%5+1; b=10-a
            prompt=f"Dua anak mengumpulkan {a} dan {b} kerang. Mereka ingin membagi semua kerang ke dua cangkir sama banyak. Berapa isi tiap cangkir?"
            # even total is ensured by selecting an even whole and its half.
            whole=2*((i*3)%5+1); a=whole//2; b=whole-a
            prompt=f"Ada {whole} kerang. Setelah dibagi sama rata ke dua cangkir, berapa kerang di tiap cangkir?"
            ans=whole//2
            add_num(1,n,"sulit",prompt,ans,f"Dua bagian sama besar harus berjumlah {whole}. Karena {ans}+{ans}={whole}, tiap cangkir berisi {ans}.",10,0,why="Mencari dua kelompok yang sama besar dari total benda; penjumlahan memeriksa hasil bagi tanpa menggunakan notasi pembagian.")
        elif mode==1:
            a=(i*2)%5+1; b=2+(i*3)%4; c=a+b
            add_num(1,n,"sulit",f"Kotak A berisi {a} batu. Kotak B berisi {b}. Dua batu dipindahkan dari B ke A. Berapa isi kotak A sekarang?",a+2,f"Kotak A menerima dua batu: {a}+2={a+2}. Banyak awal kotak B tidak mengubah hitungan kotak A.",10,0,why="Memilah informasi yang berpengaruh pada kotak A dari informasi yang tidak diperlukan.")
        elif mode==2:
            total=6+(i%5); small=1+(i%max(1,(total-1)//2)); large=total-small
            add_num(1,n,"sulit",f"Dua angka berbeda jumlahnya {total}. Angka yang lebih kecil adalah {small}. Berapa angka yang lebih besar?",large,f"Pasangannya harus memenuhi {small}+□={total}; maka kotak berisi {total}-{small}={large}, dan memang lebih besar.",10,0,why="Menggunakan jumlah dan syarat perbandingan sekaligus untuk menentukan satu pasangan bilangan.")
        elif mode==3:
            k=i//8; target=8+(k%3); second=1+(k%2); third=second+1; a=target-second-third
            add_num(1,n,"sulit",f"Tiga kartu angka berjumlah {target}. Dua kartu yang terlihat adalah {a} dan {second}. Angka pada kartu ketiga satu lebih besar daripada kartu kedua. Berapa angka ketiga?",third,f"Kartu kedua bernilai {second}, sehingga kartu ketiga {third}. Periksa: {a}+{second}+{third}={target}.",10,0,why="Menggabungkan syarat hubungan dua kartu dengan jumlah tiga kartu.")
        elif mode==4:
            k=i//8; b=1+(k%4); total=2*b+1; places=["dahan","sarang","pagar","kawat","rak"]
            add_num(1,n,"sulit",f"Ada {total} burung di dua {places[k]}. Setelah satu burung terbang dari sisi pertama, kedua sisi sama-sama berisi {b} burung. Berapa burung mula-mula di sisi pertama?",b+1,f"Sesudah satu burung pergi, sisi pertama berisi {b}; mula-mula ada {b}+1={b+1} burung.",10,0,why="Membalik perubahan satu langkah sebelum memakai kondisi kesamaan dua kelompok.")
        elif mode==5:
            total=6+(i//8); shown=(i*2)%total
            add_num(1,n,"sulit",f"Rani memiliki {total} stiker. Ia memberi beberapa stiker, lalu tinggal {shown}. Berapa stiker yang ia berikan?",total-shown,f"Jumlah yang diberikan adalah jumlah awal dikurangi sisa: {total}-{shown}={total-shown}.",10,0,why="Memahami hubungan bagian-awal-sisa dan menentukan nilai yang tidak disebut langsung.")
        elif mode==6:
            a=1+(i//8); b=1+(i//8%3); total=a+b
            answer=b+1
            add_num(1,n,"sulit",f"Pilih bilangan yang membuat pernyataan ini benar: {a}+□ lebih besar daripada {total}, tetapi kurang dari {total+2}.",answer,f"Hasil penjumlahan harus tepat {total+1}. Karena {a}+{answer}={total+1}, angka dalam kotak adalah {answer}.",10,0,why="Menyaring kemungkinan memakai dua batas sekaligus, bukan sekadar menghitung satu operasi.")
        else:
            k=i//8
            if k==0:
                prompt="Tiga kartu berisi bilangan berurutan. Jumlahnya 6 dan angka terkecil 1. Berapa angka terbesar?"
                answer=3; explanation="Tiga bilangan berurutan itu 1, 2, dan 3; jumlahnya 6, sehingga yang terbesar 3."
            elif k==1:
                prompt="Tiga bilangan berurutan dimulai dari 2. Bilangan yang paling besar adalah ..."
                answer=4; explanation="Sesudah 2 datang 3 lalu 4. Jadi bilangan terbesar adalah 4."
            elif k==2:
                prompt="Pada tiga bilangan berurutan, angka tengahnya 6. Angka terbesar adalah ..."
                answer=7; explanation="Bilangan sebelum dan sesudah 6 adalah 5 dan 7; yang terbesar 7."
            elif k==3:
                prompt="Tiga angka genap berurutan meloncat dua-dua mulai dari 2. Angka ketiganya adalah ..."
                answer=6; explanation="Urutannya 2, 4, 6; angka ketiga 6."
            else:
                prompt="Dua kartu bernilai berurutan. Jumlah keduanya 9. Berapa nilai kartu yang lebih besar?"
                answer=5; explanation="Pasangan bilangan berurutan yang jumlahnya 9 adalah 4 dan 5; kartu lebih besar bernilai 5."
            add_num(1,n,"sulit",prompt,answer,explanation,10,0,why="Menautkan pola bilangan sederhana dengan informasi jumlah atau posisi.")


def topic2():
    # Reading, composing, comparing and placing numbers through 20.
    for n in range(1,31):
        i=n-1; mode=i%6; value=10+(i*3)%10
        if mode==0:
            add_num(2,n,"mudah",f"Angka {value} tersusun dari satu puluhan dan berapa satuan?",value-10,f"{value}=10+{value-10}; setelah satu puluhan, tersisa {value-10} satuan.",10,0)
        elif mode==1:
            img=numberline_image(2,n,10,20,[value],"Posisi pada garis bilangan")
            add_num(2,n,"mudah","Angka yang diberi tanda pada garis bilangan adalah ...",value,f"Tanda tepat berada pada {value}; setiap garis kecil maju satu bilangan.",20,10,img)
        elif mode==2:
            add_num(2,n,"mudah",f"Bilangan sesudah {value} adalah ...",min(20,value+1),f"Sesudah {value} bertambah satu: {value}+1={min(20,value+1)}.",20,10)
        elif mode==3:
            add_num(2,n,"mudah",f"Kartu bertuliskan ‘{phrase_num(value)}’. Lambang bilangan pada kartu itu ...",value,f"Kata {phrase_num(value)} dibaca sebagai bilangan {value}.",20,10)
        elif mode==4:
            tens=1; ones=value-10
            add_num(2,n,"mudah",f"Satu ikat berisi 10 sedotan. Di sampingnya ada {ones} sedotan lepas. Jumlah sedotan seluruhnya ...",10+ones,f"Satu ikat bernilai 10; tambah {ones} satuan menghasilkan {10+ones}.",20,10)
        else:
            value=10+(i*3)%10; a=value; b=10+(i*7+1)%11; relation="lebih besar" if a>b else "lebih kecil" if a<b else "sama dengan"
            correct=f"{a} {relation} {b}"
            wrong=[f"{a} lebih kecil dari {b}" if a>b else f"{a} lebih besar dari {b}",f"{b} lebih besar dari {a}" if a>b else f"{b} lebih kecil dari {a}","keduanya sama" if a!=b else f"{a} tidak sama dengan {b}"]
            add(2,n,"mudah",f"Bandingkan {a} dan {b}.",correct,wrong,f"Bandingkan puluhan lebih dahulu, lalu satuan. Pernyataan yang benar: {correct}.")
    for n in range(31,61):
        i=n-31; mode=i%6; a=10+(i*3)%11; b=10+(i*5+2)%11
        if mode==0:
            vals=[a,b,10+(i*7+1)%11]; vals.sort()
            add_num(2,n,"sedang",f"Susun {vals[2]}, {vals[0]}, dan {vals[1]} dari yang paling kecil. Angka pertama adalah ...",vals[0],f"Urut terkecil: {vals[0]}, {vals[1]}, {vals[2]}. Jadi angka pertama {vals[0]}.",20,10)
        elif mode==1:
            start=10+(i%5); step=1; missing=start+2*step
            add_num(2,n,"sedang",f"Urutan ini melompat dengan jarak sama: {start}, {start+step}, __, {start+3*step}. Isian yang tepat ...",missing,f"Setiap langkah bertambah {step}. Setelah {start+step} datang {missing}.",20,10)
        elif mode==2:
            a=10+(i%8); ones=(i*3)%10
            if a+ones>20: ones=20-a
            val=a+ones
            add_num(2,n,"sedang",f"Lengkapi uraian nilai tempat: {a} + {ones} = □.",val,f"Jumlahkan puluhan dan satuan: {a}+{ones}={val}.",20,10)
        elif mode==3:
            gap=1+(i//6%4); low=10+(i//6); high=low+gap
            add_num(2,n,"sedang",f"Berapa jarak langkah dari {low} ke {high} pada garis bilangan?",gap,f"Hitung lompatan satu-satu: dari {low} ke {high} ada {high-low} langkah.",10,0)
        elif mode==4:
            a=10+(i%10); b=10+((i*3+4)%11); hi=max(a,b); lo=min(a,b)
            add_num(2,n,"sedang",f"Berapa selisih antara {hi} dan {lo}?",hi-lo,f"Selisih diperoleh dengan mengurangkan bilangan kecil dari yang besar: {hi}-{lo}={hi-lo}.",20,0)
        else:
            candidate=10+(i*7)%11; prev=candidate-1; nxt=candidate+1
            add_num(2,n,"sedang",f"Bilangan yang satu langkah setelah {prev} dan satu langkah sebelum {nxt} ialah ...",candidate,f"Bilangan itu berada di tengah dua tetangga berurutan {prev} dan {nxt}: {candidate}.",20,10)
    for n in range(61,101):
        i=n-61; mode=i%8
        if mode==0:
            delta=1+(i//8); value=11+delta
            add_num(2,n,"sulit",f"Aku bilangan antara 10 dan 20. Angka satuanku {delta} lebih banyak daripada angka puluhanku yang bernilai 1. Bilangan apakah aku?",value,f"Satuannya 1+{delta}={delta+1}. Dengan satu puluhan, bilangannya {value}.",20,10,why="Menggabungkan nilai tempat, petunjuk tentang satuan, dan batas bilangan belasan.")
        elif mode==1:
            lo=11+(i//8)
            add_num(2,n,"sulit",f"Tiga bilangan berurutan dimulai dari {lo}. Bilangan tengahnya {lo+1}. Berapa bilangan terakhir?",lo+2,f"Sesudah {lo} datang {lo+1}, lalu {lo+2}. Bilangan terakhir adalah {lo+2}.",20,10,why="Menghubungkan informasi urutan dan nilai awal untuk menentukan suku terakhir.")
        elif mode==2:
            first=10+(i%5); step=2; seq=[first,first+step,first+2*step]
            add_num(2,n,"sulit",f"Tika melompat dari {seq[0]} ke {seq[1]}, lalu melompat sejauh sama lagi. Ia tiba di ...",seq[2],f"Lompatan pertama {seq[1]}-{seq[0]}={step}. Ulangi jarak itu: {seq[1]}+{step}={seq[2]}.",20,10,why="Mengenali jarak lompatan yang tetap lalu menerapkannya sekali lagi.")
        elif mode==3:
            tens=1; ones=3+(i//8); val=10+ones
            add_num(2,n,"sulit",f"Angka belasan memiliki angka satuan {ones}. Bilangan itu juga kurang dari 18. Angka yang dimaksud ...",val,f"Satu puluhan dengan {ones} satuan membentuk {val}; nilainya kurang dari 18 sesuai petunjuk.",20,10,why="Menerjemahkan uraian nilai tempat menjadi lambang bilangan lalu menguji batasnya.")
        elif mode==4:
            a=1+(i//8); b=a+1; c=b+1; answer=a+(b+1)+c
            add_num(2,n,"sulit",f"Tiga kartu berisi {a}, {b}, dan {c}. Nilai kartu tengah dinaikkan satu. Berapa jumlah nilai ketiga kartu sekarang?",answer,f"Kartu tengah berubah dari {b} menjadi {b+1}. Jumlah baru {a}+{b+1}+{c}={answer}.",20,0,why="Memperbarui jumlah setelah satu nilai berubah, sambil mempertahankan dua nilai lain.")
        elif mode==5:
            a=10+(i%5); gap=1+(i//8)%3; mid=a+gap; b=a+2*gap
            add_num(2,n,"sulit",f"{mid} tepat di tengah antara {a} dan {b}. Berapa jarak langkah dari tengah ke angka terbesar?",b-mid,f"Titik tengah membagi jarak menjadi dua bagian sama: {mid}-{a}={b-mid}. Jadi jarak ke {b} adalah {b-mid} langkah.",10,0,why="Menggunakan simetri posisi tengah untuk menemukan jarak, bukan membaca angka tengah sebagai jawaban.")
        elif mode==6:
            a=11+(i%5); ones=a%10; answer=20-a
            add_num(2,n,"sulit",f"Bilangan ini harus mencapai 20. Ia sudah memiliki {a}. Berapa tambahan paling sedikit yang dibutuhkan?",answer,f"Lengkapi menuju 20: {a}+□=20, sehingga □=20-{a}={answer}.",10,0,why="Menentukan komplemen ke 20 dengan membalik operasi penjumlahan.")
        else:
            value=12+(i%7); tens=1; ones=value-10
            add_num(2,n,"sulit",f"Bilangan A memiliki satu puluhan dan {ones} satuan. Bilangan B adalah satu langkah sebelum A. Berapa nilai B?",value-1,f"A=10+{ones}={value}. Satu langkah sebelumnya ialah {value}-1={value-1}.",20,10,why="Menghubungkan nilai tempat dan posisi bilangan bertetangga.")


def topic3():
    # Addition through 20: joining, composing, missing parts and reasoning.
    objects=["biji bunga matahari","manik-manik","kartu pos","kelereng","daun kecil","kerang","krayon","kancing"]
    for n in range(1,31):
        i=n-1; mode=i%6; a=(i*3)%11; b=(i*5+2)%(21-a); total=a+b
        if mode==0:
            add_num(3,n,"mudah",f"{a} + {b} = ...",total,f"Gabungkan kedua bilangan: {a}+{b}={total}.",20,0)
        elif mode==1:
            img=dot_image(3,n,[("Kelompok A",a),("Kelompok B",b)],"Dua kelompok benda")
            add_num(3,n,"mudah","Semua titik pada kedua baris digabung. Berapa banyak titiknya?",total,f"Baris pertama berisi {a} titik dan baris kedua {b}; semuanya {a}+{b}={total}.",20,0,img)
        elif mode==2:
            x=(i*7)%11
            add_num(3,n,"mudah",f"Sepuluh ditambah {x} sama dengan ...",10+x,f"Mulai dari 10, lanjut {x} langkah: hasilnya {10+x}.",20,0)
        elif mode==3:
            x=1+(i//6); y=2+(i//6); ans=x+y
            add_num(3,n,"mudah",f"Di meja ada {x} {objects[i%len(objects)]}. Ibu meletakkan {y} lagi. Sekarang ada ...",ans,f"Benda yang datang digabung dengan yang sudah ada: {x}+{y}={ans}.",20,0)
        elif mode==4:
            start=3+(i%8); jump=1+(i%4); ans=start+jump
            img=numberline_image(3,n,start,start+jump,[start],"Mulai dan lompat ke kanan")
            add_num(3,n,"mudah",f"Mulai di {start}, lalu maju {jump} langkah. Berhenti di angka ...",ans,f"Lompatan maju berarti menambah: {start}+{jump}={ans}.",20,0,img)
        else:
            x=1+(i//6); ans=x+3
            add_num(3,n,"mudah",f"Isilah kotak agar benar: □ + 3 = {ans}.",x,f"Bilangan yang jika ditambah 3 menjadi {ans} adalah {ans}-3={x}.",20,0)
    for n in range(31,61):
        i=n-31; mode=i%6
        if mode==0:
            a=i//6; b=1+i//6; total=a+b
            add_num(3,n,"sedang",f"{a} + □ = {total}. Angka di dalam kotak adalah ...",b,f"Kurangi jumlah {total} dengan bagian {a}: {total}-{a}={b}.",20,0)
        elif mode==1:
            a=(i%6)+1; b=(i*2%5)+1; c=(i*3%4)+1; total=a+b+c
            add_num(3,n,"sedang",f"Tiga kantong berisi {a}, {b}, dan {c} kancing. Berapa semua kancing?",total,f"Hitung dua kantong lebih dahulu: {a}+{b}={a+b}; lalu tambah {c}, hasilnya {total}.",20,0)
        elif mode==2:
            a=4+(i%7); b=3+(i%6); total=a+b
            add_num(3,n,"sedang",f"Perhatikan cara ini: {a}+{b} = {a}+{b-1}+1. Hasil akhirnya ...",total,f"Pisahkan {b} menjadi {b-1} dan 1. Hitung {a}+{b-1}={a+b-1}, lalu tambah 1 sehingga hasilnya {total}.",20,0)
        elif mode==3:
            a=(i*2)%7+2; b=(i*3)%7+1; c=(i*5)%7+2; d=(i*4)%7+1
            left=a+b; right=c+d
            answer="jumlah kiri" if left>right else "jumlah kanan" if right>left else "kedua jumlah sama"
            add(3,n,"sedang",f"Bandingkan dua hasil: {a}+{b} dan {c}+{d}. Mana yang lebih besar?",answer,
                ["jumlah kanan" if answer!="jumlah kanan" else "jumlah kiri","kedua jumlah sama" if answer!="kedua jumlah sama" else "jumlah kiri","belum bisa ditentukan"],
                f"Jumlah kiri {a}+{b}={left}; jumlah kanan {c}+{d}={right}. Jadi {answer}.")
        elif mode==4:
            a=(i%5)+2; b=(i*3%6)+2; c=(i*2%5)+1; total=a+b+c
            if total>20: c=20-a-b; total=a+b+c
            add_num(3,n,"sedang",f"Pagi terkumpul {a} botol. Siang datang {b}, lalu sore {c} lagi. Berapa botol terkumpul seluruhnya?",total,f"Pagi dan siang berjumlah {a}+{b}={a+b}. Tambah {c} botol pada sore hari, sehingga hasilnya {total}.",20,0)
        else:
            a=2+(i//6); b=1+(i//6); total=a+b
            add_num(3,n,"sedang",f"Nilai dua kotak sama dengan {total}. Kotak pertama bernilai {a}. Berapa nilai kotak kedua?",b,f"Kedua kotak jika dijumlah menjadi {total}; jadi isi kotak kedua {total}-{a}={b}.",20,0)
    for n in range(61,101):
        i=n-61; mode=i%8
        if mode==0:
            a=2+(i//8); b=2+(i%5); total=2*a+2
            add_num(3,n,"sulit",f"Dua bilangan berjumlah {total}. Bilangan pertama {a}. Bilangan kedua dua lebih besar daripada bilangan pertama. Berapa bilangan kedua?",a+2,f"Bilangan kedua ditentukan langsung oleh selisihnya: {a}+2={a+2}. Pemeriksaan: {a}+{a+2}={total}.",20,0,why="Menyatukan petunjuk jumlah dan selisih untuk memastikan pasangan yang benar.")
        elif mode==1:
            x=2+(i%5); y=2+(i//8%4); base=1+i//8; total=base+x+y
            add_num(3,n,"sulit",f"Sebuah bilangan {base} ditambah {x}, lalu ditambah {y}, menghasilkan {total}. Berapa hasil jika urutannya dibalik: {base} ditambah {y}, lalu ditambah {x}?",total,f"Mengubah urutan dua tambahan tidak mengubah jumlah: {base}+{y}+{x}={total}.",20,0,why="Memahami bahwa urutan penambahan tidak mengubah hasil, dengan tetap membawa bilangan awal.")
        elif mode==2:
            a=1+(i%5); b=2+(i%4); c=3+(i%3); total=a+b+c
            add_num(3,n,"sulit",f"Tiga kartu berjumlah {total}. Kartu tengah bernilai {b}; kartu pertama {a}. Berapa nilai kartu ketiga?",c,f"Jumlah dua kartu yang diketahui {a}+{b}={a+b}. Sisanya {total}-{a+b}={c}.",20,0,why="Menemukan bagian yang belum diketahui setelah menggabungkan dua bagian lain.")
        elif mode==3:
            a=2+(i%6); b=2+(i%5); total=a+b
            img=dot_image(3,n,[("Sudah ada",a),("Ditambahkan",b)],"Isi dua baki")
            add_num(3,n,"sulit",f"Semua benda dari dua baki pada gambar dipindah ke satu wadah. Berapa benda di dalam wadah?",total,f"Benda dari kedua baki tidak hilang saat dipindah: {a}+{b}={total}.",20,0,img,why="Menginterpretasikan gambar sebagai dua bagian dari satu keseluruhan, bukan menghitung baki.")
        elif mode==4:
            total=10+(i%8); first=3+(i%5); last=total-first-2
            if last<0: last=0; total=first+2
            add_num(3,n,"sulit",f"Tiga bilangan dijumlahkan menjadi {total}. Bilangan tengah 2, bilangan pertama {first}. Berapa bilangan terakhir?",last,f"Kurangi jumlah dengan dua bilangan yang diketahui: {total}-{first}-2={last}.",20,0,why="Memecah jumlah menjadi tiga bagian dan menjaga nilai yang belum diketahui tetap sesuai batas bilangan.")
        elif mode==5:
            a=2+(i%6); b=2+(i//8%5); target=a+b+1
            add_num(3,n,"sulit",f"Dari {a}+{b}, kita ingin memperoleh {target}. Berapa satuan yang harus ditambahkan pada bilangan kedua saja?",1,f"Jumlah awal {a}+{b}={a+b}. Agar menjadi {target}, perlu {target}-{a+b}=1 tambahan pada suku kedua.",20,0,why="Membandingkan hasil awal dengan hasil tujuan dan mengaitkan perubahan pada satu suku.")
        elif mode==6:
            a=1+(i//8); b=a+1; c=a+2; total=a+b+c
            add_num(3,n,"sulit",f"Tiga bilangan berurutan berjumlah {total}. Berapa bilangan yang berada di tengah?",b,f"Tiga bilangan berurutan yang cocok adalah {a}, {b}, {c}; jumlahnya {total}. Bilangan tengah {b}.",20,0,why="Menggunakan sekaligus pola berurutan dan jumlah untuk mengidentifikasi suku tengah.")
        else:
            a=2+(i%5); b=1+(i//8%4); total=2*a+b
            add_num(3,n,"sulit",f"Dua kelompok sama besar masing-masing berisi sejumlah benda yang sama. Setelah ditambah {b} benda tunggal, jumlahnya {total}. Berapa isi tiap kelompok?",a,f"Kurangi benda tunggal: {total}-{b}={2*a}. Bagian yang tersisa terbagi sama menjadi dua kelompok, masing-masing {a}.",20,0,why="Mengurangi bagian tunggal lebih dahulu, lalu mencari dua kelompok sama besar dengan penjumlahan sebagai pemeriksaan.")


def topic4():
    # Subtraction to 20 and the inverse link with addition.
    contexts=["apel","kelereng","pensil","kerang","kartu","balok","stiker","buku"]
    for n in range(1,31):
        i=n-1; mode=i%6; a=1+(i*3)%20; b=(i*5+2)%(a+1); answer=a-b
        if mode==0:
            add_num(4,n,"mudah",f"{a} − {b} = ...",answer,f"Ambil {b} dari {a}; sisanya {a}-{b}={answer}.",20,0)
        elif mode==1:
            img=dot_image(4,n,[("Semula",a),("Diambil",b)],"Jumlah awal dan yang dipindahkan")
            add_num(4,n,"mudah",f"Pada gambar, {b} benda dari kelompok awal {a} dipindahkan. Berapa yang tertinggal?",answer,f"Kurangi benda yang dipindahkan dari jumlah awal: {a}-{b}={answer}.",20,0,img)
        elif mode==2:
            left=(i*2)%10+1; removed=(i*3)%(left+1)
            add_num(4,n,"mudah",f"Di keranjang ada {left} {contexts[i%len(contexts)]}. Sebanyak {removed} diambil. Sisanya ...",left-removed,f"Jumlah sisa adalah {left}-{removed}={left-removed}.",20,0)
        elif mode==3:
            start=10+(i%10); jump=1+(i%5); ans=start-jump
            add_num(4,n,"mudah",f"Dari {start} mundur {jump} langkah. Berhenti di ...",ans,f"Mundur berarti mengurangi: {start}-{jump}={ans}.",20,0)
        elif mode==4:
            total=7+(i%10); part=(i*3)% (total+1)
            add_num(4,n,"mudah",f"Ada {total} bintang di kartu. {part} sudah diberi warna. Berapa yang belum diwarnai?",total-part,f"Bagian yang belum diwarnai melengkapi jumlah: {total}-{part}={total-part}.",20,0)
        else:
            total=10+(i%10); removed=i%6
            add_num(4,n,"mudah",f"Lengkapi: {total} dikurangi {removed} menjadi ...",total-removed,f"Kurangi {removed} dari {total}: hasilnya {total-removed}.",20,0)
    for n in range(31,61):
        i=n-31; mode=i%6
        if mode==0:
            start=11+(i%9); result=2+(i%8); removed=start-result
            add_num(4,n,"sedang",f"□ − {removed} = {result}. Bilangan di dalam kotak adalah ...",start,f"Bilangan awal harus menutup bagian yang diambil dan sisa: {removed}+{result}={start}.",20,0)
        elif mode==1:
            a=10+(i//6); b=1+(i//6); total=a-b
            add_num(4,n,"sedang",f"Ada {a} buku. Setelah beberapa dipinjam, tersisa {total}. Berapa buku yang dipinjam?",b,f"Yang dipinjam ialah jumlah awal dikurangi sisa: {a}-{total}={b}.",20,0)
        elif mode==2:
            whole=10+(i%11); part=(i*3)%(whole+1); other=whole-part
            add_num(4,n,"sedang",f"Lengkapi pasangan: {part}+□={whole}. Ini sama dengan {whole}−{part}=...",other,f"Penjumlahan dan pengurangan saling berhubungan: {whole}-{part}={other}; karena {part}+{other}={whole}.",20,0)
        elif mode==3:
            a=12+(i%7); b=1+(i%5); c=1+(i%4); result=a-b-c
            if result<0: c=0; result=a-b
            add_num(4,n,"sedang",f"Dari {a} manik-manik, {b} dipakai lebih dahulu, lalu {c} lagi. Berapa yang belum dipakai?",result,f"Kurangi dua kali: {a}-{b}={a-b}; lalu {a-b}-{c}={result}.",20,0)
        elif mode==4:
            a=10+(i//6); b=a+1+(i//6%3); hi=max(a,b); lo=min(a,b)
            add_num(4,n,"sedang",f"Berapa selisih antara {hi} dan {lo}?",hi-lo,f"Jarak kedua nilai ialah {hi}-{lo}={hi-lo}.",20,0)
        else:
            total=14+(i%7); gone=3+(i%5); left=total-gone
            add_num(4,n,"sedang",f"Kereta mainan memiliki {total} gerbong. {gone} dilepas. Berapa gerbong yang masih terangkai?",left,f"Gerbong yang dilepas dikurangi dari jumlah semula: {total}-{gone}={left}.",20,0)
    for n in range(61,101):
        i=n-61; mode=i%8
        if mode==0:
            initial=14+(i%6); gone=3+(i//8%5); remain=initial-gone
            add_num(4,n,"sulit",f"Ada {initial} biji di mangkuk. Sebagian dipindah. Setelah itu jumlah biji yang tertinggal {remain}. Berapa biji yang dipindahkan?",gone,f"Jumlah yang dipindahkan adalah {initial}-{remain}={gone}.",20,0,why="Merekonstruksi bagian yang hilang dari jumlah awal dan sisa.")
        elif mode==1:
            a=12+(i%5); b=(a-10)+(i//8%4); result=a-b
            add_num(4,n,"sulit",f"Hitung dengan cara yang paling mudah: {a} − {b}. Pecah {b} agar terlebih dahulu mencapai 10.",result,f"Dari {a} kurangi {a-10} untuk mencapai 10. Sisa pengurangan {b-(a-10)}; jadi 10-{b-(a-10)}={result}.",20,0,why="Memecah pengurang di sekitar 10 lalu menyelesaikan sisa langkah.")
        elif mode==2:
            total=15+(i%6); first=4+(i%5); second=2+(i%4); remaining=total-first-second
            if remaining<0: second=1; remaining=total-first-second
            add_num(4,n,"sulit",f"Dari {total} kartu, {first} merah dan {second} biru. Sisanya putih. Berapa kartu putih?",remaining,f"Kartu bukan putih berjumlah {first}+{second}={first+second}; sisanya {total}-{first+second}={remaining}.",20,0,why="Menghitung dua bagian yang diketahui sebelum menemukan bagian ketiga.")
        elif mode==3:
            a=2+(i//8); b=1+(i//8); total=2*a+b
            add_num(4,n,"sulit",f"Dari {total} benda, dua kelompok masing-masing berisi {a}. Berapa benda yang tersisa di luar kedua kelompok?",b,f"Dua kelompok berisi {a}+{a}={2*a}. Sisa di luar kelompok ialah {total}-{2*a}={b}.",20,0,why="Menggabungkan dua kelompok sama besar sebelum mengurangkannya dari total.")
        elif mode==4:
            start=10+(i%7); step=1+(i//8%4); first=start-step; second=first-step
            add_num(4,n,"sulit",f"Pada garis bilangan mulai dari {start}, mundur dua lompatan yang masing-masing sepanjang {step}. Di mana berhenti?",second,f"Dua lompatan ke belakang mengurangi {step} dua kali: {start}-{step}-{step}={second}.",20,0,why="Memahami bahwa dua lompatan berukuran sama berarti mengurangi dua kali, bukan sekali.")
        elif mode==5:
            start=16+(i%5); after=start-2; final=after-3
            add_num(4,n,"sulit",f"Dari {start}, sebuah angka dikurangi 2. Hasilnya kemudian dikurangi 3 dan menjadi ...",final,f"Langkah pertama {start}-2={after}; langkah berikutnya {after}-3={final}.",20,0,why="Menelusuri dua perubahan secara berurutan dan mempertahankan hasil antara.")
        elif mode==6:
            a=4+(i%5); b=2+(i//8%4); total=a+b; diff=a-b
            if diff<0: a,b=b,a; diff=a-b
            add_num(4,n,"sulit",f"Dua bilangan berjumlah {total}. Bilangan yang lebih besar {diff} lebih banyak daripada yang kecil. Jika bilangan kecil {b}, berapa bilangan besar?",a,f"Tambahkan selisih ke bilangan kecil: {b}+{diff}={a}. Jumlahnya {a}+{b}={total}, sesuai petunjuk.",20,0,why="Memakai jumlah, selisih, dan nilai salah satu bagian sebagai pemeriksaan silang.")
        else:
            remain=1+(i%5); difference=2+(i//8); removed=remain+difference; total=remain+removed
            add_num(4,n,"sulit",f"Di baki tersisa {remain} kancing. Kancing yang sudah dipindahkan berjumlah {difference} lebih banyak daripada yang tersisa. Berapa kancing semula?",total,f"Yang dipindahkan {remain}+{difference}={removed}. Semula ada {remain}+{removed}={total} kancing.",20,0,why="Menyusun jumlah awal dari sisa dan hubungan antara bagian yang dipindahkan dengan sisa.")



def topic5():
    shapes=["lingkaran","segitiga","segi empat"]
    for n in range(1,101):
        i=n-1; band="mudah" if n<=30 else "sedang" if n<=60 else "sulit"
        k=i//6 if n<=30 else (n-31)//6 if n<=60 else (n-61)//8
        mode=i%6 if band!="sulit" else (n-61)%8
        d=1+k%3; a=1+k; seq=[a,a+d,a+2*d,a+3*d]
        if band=="mudah":
            if mode==0:
                x=shapes[k%3]; y=shapes[(k+1)%3]; img=pattern_image(5,n,[x,y,x,y],"Bentuk berselang-seling")
                add(5,n,band,"Bentuk apakah yang melanjutkan gambar?",x,[z for z in shapes if z!=x]+["bintang"],f"Urutannya bergantian {x}, {y}; sesudah {y} kembali ke {x}.",img)
            elif mode==1: add_num(5,n,band,f"Teruskan urutan {a}, {a+1}, {a+2}.",a+3,f"Setiap bilangan naik satu; sesudah {a+2} adalah {a+3}.",20,0)
            elif mode==2:
                x=shapes[k%3]; y=shapes[(k+1)%3]; img=pattern_image(5,n,[x,y,y,x,y,y],"Kelompok bentuk")
                add(5,n,band,"Bentuk pertama pada kelompok berikutnya adalah ...",x,[z for z in shapes if z!=x]+["bintang"],f"Pola mengulang satu {x}, lalu dua {y}. Sesudah dua {y}, kembali ke {x}.",img)
            elif mode==3: add_num(5,n,band,f"Hitung maju dua-dua: {a}, {a+2}, {a+4}, ...",a+6,f"Setiap lompatan bernilai 2, jadi {a+4}+2={a+6}.",20,0)
            elif mode==4:
                x=["merah","biru","kuning"][k%3]; y=["biru","kuning","merah"][k%3]; img=pattern_image(5,n,[x,y,x,y,x],"Dua warna berulang")
                add(5,n,band,"Warna pada tempat berikutnya adalah ...",y,[z for z in ["merah","biru","kuning"] if z!=y]+["hijau"],f"Warna bergantian {x} dan {y}; sesudah {x} datang {y}.",img)
            else: add_num(5,n,band,f"Di barisan {a}, {a+1}, __, {a+3}, angka yang hilang adalah ...",a+2,f"Barisan maju satu-satu: {a+1}+1={a+2}.",20,0)
        elif band=="sedang":
            if mode==0: add_num(5,n,band,f"Urutan {seq[0]}, {seq[1]}, {seq[2]}, {seq[3]} memiliki jarak tetap. Bilangan selanjutnya?",seq[3]+d,f"Selisihnya {d}; maka {seq[3]}+{d}={seq[3]+d}.",20,0)
            elif mode==1:
                x=shapes[k%3]; y=shapes[(k+1)%3]; img=pattern_image(5,n,[x,y,y,x,y,y],"Kelompok berulang")
                add(5,n,band,"Jika setiap kelompok berisi satu bentuk lalu dua bentuk lain, bentuk pertama kelompok berikutnya adalah ...",x,[z for z in shapes if z!=x]+["bintang"],f"Setiap kelompok dimulai dengan {x}, diikuti dua {y}.",img)
            elif mode==2: add_num(5,n,band,f"Pada pola {a}, __, {a+2*d}, jarak kedua lompatan sama. Isian tengahnya ...",a+d,f"Jarak ujung {2*d} dibagi dua: tiap lompatan {d}; suku tengah {a}+{d}={a+d}.",20,0)
            elif mode==3: add_num(5,n,band,f"Nomor pot {a}, {a+1}, {a+2}, __ mengikuti aturan yang sama.",a+3,f"Nomor pot bertambah satu, jadi berikutnya {a+3}.",20,0)
            elif mode==4:
                x=["merah","biru","kuning"][k%3]; y=["biru","kuning","merah"][k%3]; img=pattern_image(5,n,[x,y,x,y,x],"Selang-seling")
                add(5,n,band,"Tempat keenam pada gambar diisi warna ...",y,[z for z in ["merah","biru","kuning"] if z!=y]+["hijau"],f"Tempat genap memakai warna {y}.",img)
            else: add_num(5,n,band,f"Kartu bernilai {a+3*d} adalah kartu keempat. Pola mundur tiga lompatan, tiap lompatan {d}. Nilai kartu pertama?",a,f"{a+3*d}-{d}-{d}-{d}={a}.",20,0)
        else:
            if mode==0: add_num(5,n,band,f"Batu loncatan bernomor {seq[0]}, {seq[1]}, {seq[2]}, {seq[3]}. Angka pada batu kelima?",seq[3]+d,f"Jarak tetap {d}; batu kelima bernomor {seq[3]}+{d}={seq[3]+d}.",20,0,why="Menyimpulkan selisih tetap dari beberapa suku lalu memperpanjang pola.")
            elif mode==1:
                x=shapes[k%3]; y=shapes[(k+1)%3]; z=shapes[(k+2)%3]; img=pattern_image(5,n,[x,y,z,x,y,z,x,y],"Pola tiga bentuk")
                add(5,n,band,"Pola berulang setiap tiga bentuk. Bentuk kesembilan adalah ...",z,[q for q in shapes if q!=z]+["bintang"],f"Kelompok {x}, {y}, {z} berulang; posisi kesembilan adalah bentuk ketiga, {z}.",img,why="Memetakan posisi yang jauh ke kelompok pola berulang.")
            elif mode==2: add_num(5,n,band,f"Urutan berjarak tetap dimulai {a} dan suku keempatnya {a+3*d}. Ada dua suku di antaranya. Suku ketiga?",a+2*d,f"Tiga lompatan membentang {3*d}; satu lompatan {d}. Suku ketiga {a}+2×{d}={a+2*d}.",20,0,why="Menemukan ukuran lompatan dari kedua ujung dan menentukan suku tengah yang diminta.")
            elif mode==3: add_num(5,n,band,f"Pola dimulai dari {a} dan setiap suku naik satu. Berapa jumlah suku keempat dan kelima?",(a+3)+(a+4),f"Suku keempat {a+3}, kelima {a+4}; jumlahnya {2*a+7}.",20,0,why="Meneruskan pola beberapa langkah lalu menggabungkan dua suku.")
            elif mode==4:
                groups=([1,2,3],[1,2],[2,3])[k%3]
                seq=[shape for count in groups for shape in ["lingkaran"]+["segitiga"]*count]
                img=pattern_image(5,n,seq,"Kelompok satu lalu segitiga")
                add_num(5,n,band,"Setiap kelompok dimulai dengan satu lingkaran, lalu memiliki segitiga sebanyak nomor kelompoknya. Berapa segitiga pada kelompok keempat?",4,"Kelompok keempat memiliki empat segitiga karena jumlah segitiganya sama dengan nomor kelompok: 4.",10,0,img,why="Menghubungkan nomor kelompok dengan banyak bentuk yang mengikuti pola.")
            elif mode==5: add_num(5,n,band,f"Dalam pola dengan lompatan {d}, suku pertama {a}. Berapa jumlah suku pertama dan keempat?",a+(a+3*d),f"Suku keempat {a}+3×{d}={a+3*d}; jumlahnya {2*a+3*d}.",20,0,why="Menghitung suku berjauhan sebelum mencari jumlah.")
            elif mode==6: add_num(5,n,band,f"Angka tepat di tengah antara {a} dan {a+2*d} melengkapi pola. Berapa angka itu?",a+d,f"Jarak kedua ujung {2*d}; titik tengah berjarak {d} dari awal: {a}+{d}={a+d}.",20,0,why="Menggunakan jarak sama ke kedua ujung untuk menemukan nilai tengah.")
            else:
                img=pattern_image(5,n,["lingkaran","segitiga","segitiga","lingkaran","segitiga","segitiga","lingkaran"],"Satu lalu dua")
                add(5,n,band,"Pada pola satu lingkaran lalu dua segitiga, bentuk kedelapan adalah ...","segitiga",["lingkaran","segi empat","bintang"],"Tempat ketujuh memulai kelompok baru dengan lingkaran; tempat kedelapan adalah segitiga.",img,why="Menentukan posisi dalam kelompok tiga bentuk yang berulang.")

def topic6():
    shapes=["lingkaran","segitiga","segi empat"]
    solids=["kubus","balok","tabung","bola"]
    for n in range(1,101):
        i=n-1; band="mudah" if n<=30 else "sedang" if n<=60 else "sulit"
        k=i//6 if n<=30 else (n-31)//6 if n<=60 else (n-61)//8
        mode=i%6 if band!="sulit" else (n-61)%8
        s=shapes[k%3]
        if band=="mudah":
            if mode==0:
                img=pattern_image(6,n,[s],"Kenali bentuk")
                add(6,n,band,"Nama bentuk pada gambar adalah ...",s,[x for x in shapes if x!=s]+["bintang"],f"Bentuk pada kartu tersebut adalah {s}.",img)
            elif mode==1:
                sides=3+k%2; ans="segitiga" if sides==3 else "segi empat"
                obj=["bendera kecil","hiasan kelas","potongan kertas","rambu","pola mosaik"][(n-1)//6]
                add(6,n,band,f"Bentuk tertutup pada {obj} memiliki {sides} sisi lurus. Namanya ...",ans,["lingkaran","bintang","garis"],f"Bentuk dengan {sides} sisi lurus disebut {ans}.")
            elif mode==2:
                obj=["roda","rambu peringatan","papan catur","piring bundar","hiasan segitiga"][k%5]; ans=["lingkaran","segitiga","segi empat","lingkaran","segitiga"][k%5]
                add(6,n,band,f"Bentuk bidang yang paling mirip muka {obj} adalah ...",ans,[x for x in shapes if x!=ans]+["bintang"],f"Muka {obj} paling dekat dengan bentuk {ans}.")
            elif mode==3:
                obj=["ubin","jendela","kartu","buku","papan tulis"][(n-1)//6]
                add_num(6,n,band,f"Sebuah {obj} berbentuk segi empat. Berapa sudut yang dimiliki bentuk itu?",4,"Segi empat mempunyai empat pojok atau sudut.",5,0)
            elif mode==4:
                img=pattern_image(6,n,[s,shapes[(k+1)%3]],"Bentuk kiri dan kanan")
                add(6,n,band,"Bentuk yang berada paling kiri pada gambar adalah ...",s,[x for x in shapes if x!=s]+["bintang"],f"Dari kiri ke kanan, bentuk pertama adalah {s}.",img)
            else:
                obj=["dadu","kotak sepatu","kaleng","bola","kerucut mainan","kelereng"][k%6]; form=["kubus","balok","tabung","bola","kerucut","bola"][k%6]
                add(6,n,band,f"Benda berupa {obj} paling menyerupai bangun ruang ...",form,[x for x in solids if x!=form][:3],f"Bentuk ruang yang mendekati {obj} adalah {form}.")
        elif band=="sedang":
            if mode==0:
                img=pattern_image(6,n,[s,s],"Kartu bentuk")
                sides={"lingkaran":0,"segitiga":3,"segi empat":4}[s]
                add(6,n,band,f"Bentuk pada gambar mempunyai berapa sisi lurus?",str(sides),[str((sides+1)%5),str((sides+2)%5),str((sides+3)%5)],f"Bentuk {s} mempunyai {sides} sisi lurus.",img)
            elif mode==1:
                ans=["kubus","balok","tabung","bola","kubus"][k%5]; obj=["dadu","kotak sepatu","kaleng","bola","balok mainan"][k%5]
                add(6,n,band,f"Benda seperti {obj} paling dekat dengan bangun ruang ...",ans,[x for x in solids if x!=ans],f"{obj.capitalize()} menyerupai bangun {ans}.")
            elif mode==2:
                count=1+k; total=4*count
                add_num(6,n,band,f"Ada {count} segi empat terpisah. Berapa seluruh sisinya jika tidak ada sisi berhimpit?",total,f"Setiap segi empat memiliki 4 sisi; {count} kelompok memberi {count}×4={total}.",20,0)
            elif mode==3:
                t=shapes[(k+1)%3]; img=pattern_image(6,n,[s,t],"Urutan bentuk")
                add(6,n,band,f"Bentuk di sebelah kanan {s} pada gambar adalah ...",t,[x for x in shapes if x!=t]+["bintang"],f"Bentuk sesudah {s} dari kiri ke kanan ialah {t}.",img)
            elif mode==4:
                ans=["bola","tabung","kubus","balok","kerucut","bola"][k%6]; obj=["kelereng","kaleng","dadu","buku","topi pesta","bola"][k%6]
                add(6,n,band,f"Benda {obj} paling menyerupai bangun ruang ...",ans,[x for x in ["kubus","balok","tabung","bola","kerucut"] if x!=ans][:3],f"Benda {obj} menyerupai bangun ruang {ans}.")
            else: add_num(6,n,band,f"Ada {1+k} lingkaran dan {2+k} segitiga di meja. Berapa seluruh bentuknya?",3+2*k,f"Jumlah bentuk adalah {1+k}+{2+k}={3+2*k}.",20,0)
        else:
            if mode==0:
                a=1+k; total=a+2
                add_num(6,n,band,f"Ada {a} lingkaran dan dua segitiga. Satu bentuk ditutup. Berapa yang masih terlihat?",total-1,f"Seluruhnya {a}+2={total}; setelah satu ditutup, terlihat {total}-1={total-1}.",20,0,why="Membedakan jumlah seluruh bentuk dengan yang tertutup.")
            elif mode==1:
                img=pattern_image(6,n,[s,shapes[(k+1)%3],s],"Bentuk berulang")
                add(6,n,band,f"Bentuk pertama muncul lagi pada posisi ketiga. Bentuk yang sama seperti posisi kedua adalah ...",shapes[(k+1)%3],[x for x in shapes if x!=shapes[(k+1)%3]]+["bintang"],"Susunan bergantian dua bentuk; setelah bentuk pertama, bentuk kedua yang lain muncul lagi.",img,why="Mengenali pergantian dua bentuk melalui posisi.")
            elif mode==2:
                count=1+k; total=4*count
                add_num(6,n,band,f"Jumlah sisi dari beberapa segi empat terpisah adalah {total}. Berapa banyak segi empatnya?",count,f"Setiap segi empat memiliki 4 sisi. {total} sisi membentuk {count} kelompok empat.",10,1,why="Mengelompokkan sisi menjadi kelompok empat untuk menentukan banyak bangun.")
            elif mode==3:
                ans=["kubus","balok","tabung","bola","kerucut"][k%5]; obj=["dadu","kotak sepatu","kaleng","bola","corong"][k%5]
                add(6,n,band,f"Bangun ruang yang paling cocok untuk model {obj} adalah ...",ans,[x for x in ["kubus","balok","tabung","bola","kerucut"] if x!=ans][:3],f"Benda {obj} paling mendekati bentuk {ans}.",why="Memilih model dengan membandingkan bentuk benda yang dikenal.")
            elif mode==4:
                x=shapes[k%3]; y=shapes[(k+1)%3]; z=shapes[(k+2)%3]; img=pattern_image(6,n,[x,y,z],"Urutan dari kiri ke kanan")
                add(6,n,band,"Jika urutan gambar dibaca dari kanan ke kiri, bentuk paling kiri adalah ...",z,[q for q in shapes if q!=z]+["bintang"],f"Urutan semula {x}, {y}, {z}; saat dibalik bentuk paling kiri menjadi {z}.",img,why="Menafsirkan perubahan posisi saat arah baca dibalik.")
            elif mode==5:
                small=1+k; big=small+1; total=small+big
                add_num(6,n,band,f"Segitiga satu lebih banyak daripada lingkaran. Jumlah kedua bentuk {total}. Berapa lingkarannya?",small,f"Jika lingkaran {small}, segitiga {big}; jumlahnya {small}+{big}={total}.",20,0,why="Menggunakan hubungan satu lebih banyak bersama jumlah keseluruhan.")
            elif mode==6:
                count=1+k; total=count*4
                add_num(6,n,band,f"{count} segi empat tidak bertumpuk. Berapa sisi yang tampak seluruhnya?",total,f"Tiap segi empat punya empat sisi; {count}×4={total}.",20,0,why="Menghitung sisi dari beberapa bangun yang terpisah.")
            else:
                form=["kubus","balok","tabung","bola","kerucut"][k%5]; obj=["dadu","kotak","kaleng","bola","corong"][k%5]
                add(6,n,band,f"Benda {obj} paling cocok dimodelkan dengan bangun ruang ...",form,[x for x in ["kubus","balok","tabung","bola","kerucut"] if x!=form][:3],f"{obj.capitalize()} paling dekat dengan bangun {form}.",why="Mencocokkan bentuk benda sehari-hari dengan model bangun ruang." )

def topic7():
    units=["klip","balok kecil","jengkal","sedotan"]
    for n in range(1,101):
        i=n-1; band="mudah" if n<=30 else "sedang" if n<=60 else "sulit"
        k=i//6 if n<=30 else (n-31)//6 if n<=60 else (n-61)//8
        mode=i%6 if band!="sulit" else (n-61)%8
        if band=="mudah":
            if mode==0:
                a=2+k; b=1+k%4; img=bar_image(7,n,[("Pensil",a),("Kapur",b)],"Panjang dalam satuan")
                ans="pensil" if a>b else "kapur" if b>a else "sama panjang"
                add(7,n,band,"Benda mana yang lebih panjang pada gambar?",ans,["pensil" if ans!="pensil" else "kapur","sama panjang" if ans!="sama panjang" else "pensil","tidak bisa ditentukan"],f"Panjang pensil {a} satuan, kapur {b}; maka {ans}.",img)
            elif mode==1: add_num(7,n,band,f"Pita diukur sepanjang {2+k} {units[k%4]}. Berapa satuan panjangnya?",2+k,f"Pita menempati {2+k} satuan {units[k%4]}.",10,0)
            elif mode==2:
                a=["pagi","siang","sore","malam","subuh"][k%5]; b={"pagi":"siang","siang":"sore","sore":"malam","malam":"subuh","subuh":"pagi"}[a]
                wrong=[x for x in ["subuh","pagi","siang","sore","malam"] if x!=b][:3]
                add(7,n,band,f"Setelah waktu {a}, biasanya datang waktu ...",b,wrong,f"Urutan sehari adalah subuh, pagi, siang, sore, lalu malam. Setelah {a} adalah {b}.")
            elif mode==3: add(7,n,band,f"Papan A sepanjang {2+k} balok satuan, papan B {3+k} balok. Mana lebih panjang?","papan B",["papan A","sama panjang","tidak diketahui"],f"{3+k} lebih besar dari {2+k}, jadi papan B lebih panjang.")
            elif mode==4: add_num(7,n,band,f"Jam menunjukkan pukul {1+k} tepat. Satu jam kemudian pukul ...",2+k,f"Tambah satu jam: {1+k}+1={2+k}.",12,1)
            else: add(7,n,band,f"Kantong A berisi {3+k} batu kecil yang sama. Kantong B berisi {2+k}. Mana lebih berat?","kantong A",["kantong B","sama berat","tidak cukup informasi"],f"Isinya sejenis dan {3+k}>{2+k}, jadi A lebih berat.")
        elif band=="sedang":
            if mode==0:
                a=3+k; b=1+k%4; img=bar_image(7,n,[("Papan merah",a),("Papan biru",b)],"Bandingkan panjang")
                add_num(7,n,band,f"Berapa satuan lebih panjang papan merah daripada biru?",a-b,f"Selisih ukuran {a}-{b}={a-b}.",10,0,img)
            elif mode==1: add_num(7,n,band,f"Tiga tali berukuran {2+k}, {3+k}, dan {4+k} jengkal. Berapa ukuran tali paling pendek?",2+k,f"Ukuran terkecil ialah {2+k} jengkal.",20,0)
            elif mode==2:
                a=["pagi","siang","sore","malam","subuh"][k%5]; b={"pagi":"siang","siang":"sore","sore":"malam","malam":"subuh","subuh":"pagi"}[a]
                wrong=[x for x in ["subuh","pagi","siang","sore","malam"] if x!=b][:3]
                add(7,n,band,f"Sesudah {a}, waktu berikutnya dalam urutan sehari adalah ...",b,wrong,f"Urutan subuh, pagi, siang, sore, malam berlanjut ke {b} sesudah {a}.")
            elif mode==3: add_num(7,n,band,f"Pita B panjang {4+k} klip, sedangkan A {2+k}. Berapa klip selisih panjangnya?",2,f"{4+k}-{2+k}=2 klip.",10,0)
            elif mode==4: add_num(7,n,band,f"Jam menunjukkan pukul {1+k}. Dua jam kemudian pukul ...",3+k,f"Majukan dua angka jam: {1+k}+2={3+k}.",12,1)
            else:
                a=2+k; b=a+2
                add(7,n,band,f"Neraca diberi {a} batu yang sama berat di kiri dan {b} batu yang sama berat di kanan. Bisakah neraca seimbang?","tidak",["ya, batu tidak memiliki berat","ya, walau jumlah batunya berbeda","tidak dapat diketahui"],f"Semua batu sama berat. Sisi kanan berisi {b} batu, lebih banyak daripada kiri yang berisi {a}. Jadi neraca tidak seimbang.")
        else:
            if mode==0:
                a=3+k; d=1+k%3
                add_num(7,n,band,f"Papan A panjangnya {a} satuan. Papan B {d} satuan lebih panjang. Panjang B?",a+d,f"Papan B: {a}+{d}={a+d} satuan.",20,0,why="Memakai informasi selisih ukuran untuk menemukan ukuran sebenarnya.")
            elif mode==1:
                mid=3+k; add_num(7,n,band,f"Tiga batang berjarak sama ukurannya. Batang tengah {mid} satuan; batang pendek satu satuan lebih pendek. Berapa jumlah batang pendek dan panjang?",2*mid,f"Ukurannya {mid}-1, {mid}, {mid}+1. Ujung-ujungnya berjumlah {mid-1}+{mid+1}={2*mid}.",20,0,why="Merekonstruksi ukuran di kedua sisi nilai tengah.")
            elif mode==2:
                start=1+k; h1=1+k%3; h2=1+(k+1)%3
                add_num(7,n,band,f"Jam menunjukkan pukul {start}. Berlalu {h1} jam, lalu {h2} jam lagi. Pukul berapa?",start+h1+h2,f"Total waktu {h1}+{h2} jam; {start}+{h1}+{h2}={start+h1+h2}.",12,1,why="Menggabungkan dua selang waktu sebelum memperbarui jam.")
            elif mode==3:
                a=4+k; b=2+k%3
                add_num(7,n,band,f"Dua pita sama-sama membentuk panjang {a+b} satuan. Pita pertama {a} satuan. Pita kedua?",b,f"Panjang kedua {a+b}-{a}={b}.",20,0,why="Menentukan bagian yang hilang dari ukuran gabungan.")
            elif mode==4:
                a=1+k; c=a+4
                add_num(7,n,band,f"Benda ringan berbobot {a} batu, benda berat {c}. Berat benda tengah tepat di antara keduanya adalah ...",a+2,f"Titik tengah antara {a} dan {c} berjarak 2 dari masing-masing: {a}+2={a+2}.",20,0,why="Menemukan ukuran tengah dengan jarak yang sama ke kedua nilai.")
            elif mode==5:
                end=5+k; span=1+k%3
                add_num(7,n,band,f"Jam sekarang pukul {end}. Mundur {span} jam untuk mengetahui waktu sebelumnya.",end-span,f"Mundur {span}: {end}-{span}={end-span}.",12,1,why="Membalik perjalanan waktu dengan mengurangkan selang yang berlalu.")
            elif mode==6:
                a=2+k; d=1+k%3
                add_num(7,n,band,f"Kotak berat berisi {d} batu lebih banyak daripada kotak ringan yang memuat {a}. Berapa isi kotak berat?",a+d,f"{a}+{d}={a+d} batu.",20,0,why="Menggabungkan ukuran awal dan selisih berat.")
            else:
                whole=5+k; short=1+k%4
                add_num(7,n,band,f"Tali sepanjang {whole} sedotan dipotong. Satu potongan {short} sedotan. Panjang potongan lainnya?",whole-short,f"Bagian lain {whole}-{short}={whole-short} sedotan.",20,0,why="Menggunakan ukuran keseluruhan untuk mencari panjang bagian yang belum diketahui.")


def topic8():
    labels=["apel","pisang","jeruk","anggur"]
    for n in range(1,101):
        i=n-1; band="mudah" if n<=30 else "sedang" if n<=60 else "sulit"
        k=i//6 if n<=30 else (n-31)//6 if n<=60 else (n-61)//8
        mode=i%6 if band!="sulit" else (n-61)%8
        counts=[1+k%4,2+(k+1)%3,1+(k+2)%4,1+k%3]
        if counts.count(max(counts))>1 or counts.count(min(counts))>1:
            counts=([1,2,3,4][k%4:]+[1,2,3,4][:k%4])
        img=chart_image(8,n,list(zip(labels,counts)),"Pilihan buah di kelas")
        if band=="mudah":
            if mode==0:
                ans=labels[counts.index(max(counts))]
                add(8,n,band,"Buah apa yang paling banyak dipilih menurut diagram?",ans,[x for x in labels if x!=ans][:3],f"Baris {ans} memiliki {max(counts)} gambar, paling banyak.",img)
            elif mode==1:
                ans=sum(counts)
                add_num(8,n,band,"Berapa anak yang mengisi survei buah ini?",ans,f"Jumlah semua baris: {counts[0]}+{counts[1]}+{counts[2]}+{counts[3]}={ans}.",20,0,img)
            elif mode==2:
                idx=k%4; ans=counts[idx]
                add_num(8,n,band,f"Hitung gambar pada baris {labels[idx]}.",ans,f"Pada baris {labels[idx]} terdapat {ans} gambar.",10,0,img)
            elif mode==3:
                idx=(k+1)%4; ans=counts[idx]+1
                add_num(8,n,band,f"Satu anak baru memilih {labels[idx]}. Berapa gambar yang akan ada pada baris itu?",ans,f"Baris itu memiliki {counts[idx]} gambar; tambah satu menjadi {ans}.",10,0,img)
            elif mode==4:
                a=labels[k%4]; b=labels[(k+1)%4]; va=counts[labels.index(a)]; vb=counts[labels.index(b)]
                ans=a if va>vb else b if vb>va else "sama banyak"
                wrong=[x for x in labels if x not in [a,b]][:2]+["jumlahnya berubah"]
                add(8,n,band,f"Bandingkan baris {a} dan {b}. Mana yang mempunyai lebih banyak gambar?",ans,wrong,f"{a} memiliki {va} gambar dan {b} memiliki {vb}; hasil perbandingannya {ans}.",img)
            else:
                a=counts[0]; b=counts[1]
                add_num(8,n,band,f"Apel dan pisang digabung. Berapa banyak anak yang memilih salah satunya?",a+b,f"Gabungkan kedua baris: {a}+{b}={a+b}.",20,0,img)
        elif band=="sedang":
            if mode==0:
                idx=k%4; ans=counts[idx]
                add_num(8,n,band,f"Pada diagram pilihan buah, berapa siswa memilih {labels[idx]}?",ans,f"Setiap gambar mewakili satu siswa. Baris {labels[idx]} berisi {ans} gambar.",20,0,img)
            elif mode==1:
                a=counts[0]; b=counts[2]
                add_num(8,n,band,"Berapa siswa memilih apel atau jeruk jika kedua kelompok dihitung bersama?",a+b,f"Apel {a} dan jeruk {b}; jumlahnya {a}+{b}={a+b}.",20,0,img)
            elif mode==2:
                a=counts[1]; b=counts[3]
                add_num(8,n,band,"Berapa selisih anak yang memilih pisang dan anggur?",abs(a-b),f"Selisih kedua baris adalah |{a}-{b}|={abs(a-b)}.",10,0,img)
            elif mode==3:
                ans=labels[counts.index(max(counts))]
                add(8,n,band,"Buah yang paling sedikit dipilih adalah ...",labels[counts.index(min(counts))],[x for x in labels if x!=labels[counts.index(min(counts))]][:3],f"Baris terpendek berisi {min(counts)} gambar, yaitu {labels[counts.index(min(counts))]}.",img)
            elif mode==4:
                total=sum(counts); ans=total-counts[0]
                add_num(8,n,band,"Jika anak yang memilih apel tidak dihitung, berapa jumlah pilihan pada tiga baris lainnya?",ans,f"Semua pilihan {total}; kurangi apel {counts[0]}: {total}-{counts[0]}={ans}.",20,0,img)
            else:
                a=counts[0]; b=counts[1]
                add_num(8,n,band,"Berapa jumlah gambar pada baris apel dan pisang?",a+b,f"Apel memiliki {a} gambar dan pisang {b}; jumlah kedua baris {a}+{b}={a+b}.",20,0,img)
        else:
            total=sum(counts)
            if mode==0:
                add_num(8,n,band,"Berapa jumlah semua anak yang menjawab survei?",total,f"Jumlahkan setiap kategori satu kali: {counts[0]}+{counts[1]}+{counts[2]}+{counts[3]}={total}.",20,0,img,why="Menjumlahkan seluruh kategori dan memastikan tidak ada baris terlewat.")
            elif mode==1:
                a=counts[0]; b=counts[1]
                add_num(8,n,band,f"Jeruk dipilih {counts[2]} anak. Berapa anak memilih apel atau pisang?",a+b,f"Apel dan pisang berjumlah {a}+{b}={a+b}; data jeruk tidak diperlukan.",20,0,img,why="Memilih dua kategori yang diminta dan mengabaikan data pengalih.")
            elif mode==2:
                a=sum(counts[:3]); b=counts[3]
                add_num(8,n,band,"Berapa lebih banyak anak memilih tiga buah pertama daripada anggur?",a-b,f"Tiga buah pertama berjumlah {counts[0]}+{counts[1]}+{counts[2]}={a}; selisih dengan anggur {b} adalah {a}-{b}={a-b}.",20,0,img,why="Menggabungkan beberapa kategori lalu membandingkan hasilnya dengan kategori lain.")
            elif mode==3:
                ans=labels[counts.index(min(counts))]
                add(8,n,band,"Kategori yang paling sedikit dipilih adalah ...",ans,[x for x in labels if x!=ans][:3],f"Nilai terkecil pada diagram adalah {min(counts)}, di baris {ans}.",img,why="Membandingkan semua kategori untuk menemukan nilai minimum.")
            elif mode==4:
                a=counts[0]; b=counts[2]
                add_num(8,n,band,"Satu anak tambahan memilih apel dan satu lagi memilih jeruk. Berapa pilihan kedua buah itu sekarang?",a+b+2,f"Awalnya {a}+{b}={a+b}; dua anak baru menambah 2, menjadi {a+b+2}.",20,0,img,why="Memperbarui dua kategori setelah masing-masing mendapat satu data baru.")
            elif mode==5:
                diff=max(counts)-min(counts)
                add_num(8,n,band,"Berapa selisih baris terpanjang dan baris terpendek?",diff,f"Terbanyak {max(counts)}, tersedikit {min(counts)}; selisih {max(counts)}-{min(counts)}={diff}.",20,0,img,why="Menentukan nilai tertinggi dan terendah sebelum mencari selisih.")
            elif mode==6:
                a=sum(counts[:3])
                add_num(8,n,band,f"Anggur dipilih {counts[3]} anak. Berapa anak memilih tiga buah lainnya?",a,f"Jumlah tiga baris selain anggur: {counts[0]}+{counts[1]}+{counts[2]}={a}.",20,0,img,why="Menjumlah hanya kategori yang diminta.")
            else:
                a=counts[0]+counts[1]; ans=total-a
                add_num(8,n,band,f"Seluruhnya ada {total} jawaban. Apel dan pisang mendapat {counts[0]} dan {counts[1]} suara. Berapa suara untuk jeruk dan anggur?",ans,f"Apel dan pisang berjumlah {a}; sisa untuk dua buah lain adalah {total}-{a}={ans}.",20,0,img,why="Menemukan gabungan kategori yang belum disebut dengan mengurangkan bagian yang diketahui dari keseluruhan.")

def render():
    if len(items)!=800: raise ValueError(f"expected 800 items, got {len(items)}")
    for t in range(1,9):
        rows=[x for x in items if x["topic"]==t]
        bands=[sum(x["band"]==b for x in rows) for b in ["mudah","sedang","sulit"]]
        if len(rows)!=100 or bands!=[30,30,40]: raise ValueError((t,len(rows),bands))
    for row in items:
        if len(row["explanation"].strip())<15: raise ValueError(("missing explanation",row))
        if row["image"]:
            path=OUT/TOPICS[row["topic"]-1][0]/"gambar"/row["image"]
            if not path.exists(): raise ValueError(("missing image",path))
    images=list(OUT.glob("**/gambar/*.png"))
    if sum(p.stat().st_size for p in images)>32*1024*1024: raise ValueError("image batch too large")
    for topic,(folder,title,semester) in enumerate(TOPICS,1):
        target=OUT/folder; target.mkdir(parents=True,exist_ok=True)
        with (target/"impor.csv").open("w",encoding="utf-8-sig",newline="") as f:
            w=csv.writer(f)
            w.writerow(["mapel","kelas","tingkat","soal","a","b","c","d","kunci","bahasan","gambar","kesulitan"])
            for row in [x for x in items if x["topic"]==topic]:
                w.writerow(["matematika","sd_1","advanced" if row["band"]=="sulit" else "basic",row["prompt"],*row["options"],row["key"],row["explanation"],row["image"],"susah" if row["band"]=="sulit" else row["band"]])
        audit={"materi":title,"semester":semester,"jumlah_soal":100,"tingkat":{"mudah":30,"sedang":30,"sulit":40},"sumber":[CP,GUIDE,BOOK,TEACHER],"gambar":[x["image"] for x in items if x["topic"]==topic and x["image"]]}
        (target/"audit.json").write_text(json.dumps(audit,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        (target/"README.md").write_text(f"""# {title}

Semester {semester}. CSV memuat 100 soal dengan 30 mudah, 30 sedang, dan 40 sulit. Soal sulit adalah tantangan penalaran bergaya lomba dalam cakupan konsep kelas 1, bukan label sertifikasi resmi olimpiade.

Gambar tersimpan pada folder gambar/. Penanda [GAMBAR: nama.png] dalam soal merujuk ke PNG yang disertakan.

## Rujukan
- [Capaian Pembelajaran Matematika 2025]({CP})
- [Panduan Mata Pelajaran Matematika 2025]({GUIDE})
- [Buku siswa Matematika kelas I]({BOOK})
- [Panduan guru Matematika kelas I]({TEACHER})
""",encoding="utf-8")
    (OUT/"README.md").write_text(f"""# Bank Soal Matematika Kelas 1 SD

Naskah sumber untuk bank soal aplikasi. Total 800 baris soal pada delapan materi, masing-masing 100 baris dengan pembagian 30 mudah, 30 sedang, dan 40 sulit. Baris identik dapat memakai ulang satu ID saat diimpor. Topik mengikuti peta belajar tahunan kelas 1 dan unit buku resmi siswa kelas I. Capaian pemerintah ditetapkan per Fase A yang mencakup kelas I–II; pembagian ke semester kelas 1 mengikuti peta tahunan lokal.

## Materi
1. Bilangan 0–10 dan banyak benda — 01-bilangan-0-sampai-10/
2. Bilangan sampai 20 — 02-bilangan-sampai-20/
3. Penjumlahan sampai 20 — 03-penjumlahan-sampai-20/
4. Pengurangan sampai 20 — 04-pengurangan-sampai-20/
5. Pola gambar dan bilangan — 05-pola-gambar-dan-bilangan/
6. Bangun datar dan benda ruang — 06-bangun-datar-dan-benda-ruang/
7. Panjang, berat, dan waktu awal — 07-panjang-berat-dan-waktu/
8. Data gambar sederhana — 08-data-gambar-sederhana/

CSV: mapel, kelas, tingkat, soal, a, b, c, d, kunci, bahasan, gambar, kesulitan. Ilustrasi tersedia lokal di folder gambar tiap materi.

## Rujukan resmi
- [Capaian Pembelajaran Matematika 2025]({CP})
- [Panduan Mata Pelajaran Matematika 2025]({GUIDE})
- [Buku siswa Matematika kelas I]({BOOK})
- [Panduan guru Matematika kelas I]({TEACHER})
""",encoding="utf-8")

def main():
    topic1(); topic2(); topic3(); topic4(); topic5(); topic6(); topic7(); topic8(); render()
    print(f"Wrote {len(items)} questions to {OUT}; illustrations: {len(list(OUT.glob('**/gambar/*.png')))}")

if __name__=="__main__": main()


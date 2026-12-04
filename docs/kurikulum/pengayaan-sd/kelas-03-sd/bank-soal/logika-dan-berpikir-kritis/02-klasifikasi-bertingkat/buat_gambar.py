from pathlib import Path
p=Path(__file__).resolve().parent/'gambar'
styles='<style>text{font-family:Arial,sans-serif;fill:#173048}.title{font-size:30px;font-weight:bold}.sub{font-size:22px}.label{font-size:24px;font-weight:bold}.note{font-size:20px}</style>'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="670" viewBox="0 0 1200 670">',styles,'<rect width="1200" height="670" fill="#f4f8fc"/>','<text x="38" y="48" class="title">Delapan kartu dengan tiga ciri</text>','<text x="38" y="82" class="sub">Baca warna, bentuk, dan label ukuran pada setiap kartu.</text>']
for i,letter in enumerate('ABCDEFGH'):
 x=30+(i%4)*293;y=110+(i//4)*237
 red=i<4;round=(i%4)<2;big=i%2==1
 color='#c43b44' if red else '#2776bb';cx=x+132;cy=y+100;radius=51 if big else 33
 s += [f'<rect x="{x}" y="{y}" width="270" height="217" rx="16" fill="white" stroke="#b5cadb" stroke-width="2"/>',f'<text x="{x+18}" y="{y+32}" class="label">{letter}</text>']
 if round:s += [f'<circle cx="{cx}" cy="{cy}" r="{radius}" fill="{color}"/>']
 else:s += [f'<path d="M {cx} {cy-radius} L {cx-radius} {cy+radius} L {cx+radius} {cy+radius} Z" fill="{color}"/>']
 s += [f'<text x="{cx}" y="{y+181}" text-anchor="middle" class="note">{"merah" if red else "biru"} · {"bulat" if round else "segitiga"}</text>',f'<text x="{cx}" y="{y+207}" text-anchor="middle" class="note">ukuran: {"besar" if big else "kecil"}</text>']
s += ['<text x="38" y="615" class="note">Setiap huruf menandai satu kartu berbeda. Tidak ada kartu selain A–H pada koleksi ini.</text>','<text x="38" y="646" class="note">Label ukuran adalah acuan: kecil atau besar, bukan panjang gambar pada layar.</text>','</svg>']
(p/'02-delapan-kartu.svg').write_text('\n'.join(s))
# A disjoint hierarchical tree, with root universe explicit, empty leaves still meaningful.
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="690" viewBox="0 0 1200 690">',styles,'<rect width="1200" height="690" fill="#f4f8fc"/>','<text x="38" y="48" class="title">Pohon pengelompokan keping</text>','<text x="38" y="84" class="sub">Semua keping: merah atau biru; berlubang atau tanpa lubang.</text>']
# lines first
for x1,y1,x2,y2 in [(600,166,315,245),(600,166,885,245),(315,320,168,415),(315,320,452,415),(885,320,748,415),(885,320,1032,415)]:
 s.append(f'<path d="M{x1},{y1} L{x2},{y2}" stroke="#718ca2" stroke-width="3"/>')
def box(x,y,w,h,texts,fill='#fff'):
 s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="15" fill="{fill}" stroke="#9ebace" stroke-width="2"/>')
 for j,t in enumerate(texts):s.append(f'<text x="{x+w/2}" y="{y+34+j*30}" text-anchor="middle" class="label">{t}</text>')
box(420,112,360,63,['Semua keping'],'#e2edf7')
box(145,245,340,85,['Berlubang'],'#e2f1e8');box(715,245,340,85,['Tanpa lubang'],'#e8eafa')
for x,lab,txt in [(38,'L','Merah + berlubang'),(322,'M','Biru + berlubang'),(618,'N','Merah + tanpa lubang'),(902,'O','Biru + tanpa lubang')]:
 box(x,415,260,120,[lab], '#fff');s.append(f'<text x="{x+130}" y="492" text-anchor="middle" class="note">{txt}</text>')
s+=['<text x="38" y="589" class="note">Setiap keping turun melalui tepat satu cabang pada tiap tingkat.</text>','<text x="38" y="624" class="note">Kotak L/M/N/O adalah kategori; adanya kotak belum berarti sudah ada isinya.</text>','<text x="38" y="659" class="note">Pohon ini menetapkan aturan masuk, bukan menghitung jumlah keping.</text>','</svg>']
(p/'02-pohon-keping.svg').write_text('\n'.join(s))

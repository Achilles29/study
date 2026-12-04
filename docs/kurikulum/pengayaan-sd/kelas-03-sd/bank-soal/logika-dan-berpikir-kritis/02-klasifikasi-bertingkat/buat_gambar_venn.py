from pathlib import Path
p=Path(__file__).resolve().parent/'gambar'
s='''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="650" viewBox="0 0 1200 650">
<style>text{font-family:Arial,sans-serif;fill:#173048}.title{font-size:32px;font-weight:bold}.label{font-size:28px;font-weight:bold}.note{font-size:23px}</style>
<rect width="1200" height="650" fill="#f4f8fc"/>
<text x="40" y="50" class="title">Dua kelompok dalam satu koleksi</text>
<rect x="50" y="100" width="1100" height="450" rx="15" fill="white" stroke="#577890" stroke-width="3"/>
<text x="80" y="140" class="label">Bingkai: seluruh koleksi</text>
<circle cx="490" cy="340" r="160" fill="#cee9f0" fill-opacity="0.7" stroke="#398ca1" stroke-width="3"/>
<circle cx="730" cy="340" r="160" fill="#f7ddae" fill-opacity="0.65" stroke="#bb8738" stroke-width="3"/>
<text x="435" y="250" class="label">P</text><text x="775" y="250" class="label">Q</text>
<circle cx="160" cy="440" r="11" fill="#173048"/><text x="180" y="450" class="label">X</text>
<text x="40" y="598" class="note">Titik X mewakili satu benda. Letaknya terhadap bingkai dan lingkaran menjadi petunjuk.</text>
<text x="40" y="633" class="note">Diagram tidak menyatakan berapa anggota lain di P, Q, atau irisannya.</text>
</svg>'''
(p/'02-diagram-kelompok.svg').write_text(s)

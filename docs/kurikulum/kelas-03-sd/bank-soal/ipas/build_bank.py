"""Serialize individually authored questions; does not generate question content."""
import csv,hashlib,json,random,re,sys,unicodedata
from collections import Counter
from pathlib import Path
folder=Path(sys.argv[1]); subject=sys.argv[2]; title=sys.argv[3]; semester=int(sys.argv[4])
rows=[]
for number,line in enumerate((folder/'naskah.txt').read_text().splitlines(),1):
    parts=line.split('|')
    if len(parts)!=7:raise ValueError((number,len(parts)))
    level,prompt,correct,w1,w2,w3,explanation=parts
    if len(set(x.casefold().strip() for x in (correct,w1,w2,w3)))!=4:raise ValueError(('options',number))
    if level not in ('mudah','sedang','sulit'):raise ValueError(('level',number))
    rows.append((level,prompt,correct,[w1,w2,w3],explanation))
assert len(rows)==100
assert Counter(r[0] for r in rows)=={'mudah':30,'sedang':30,'sulit':40}
norm=lambda x:' '.join(unicodedata.normalize('NFC',x).casefold().split())
assert len(set(norm(r[1]) for r in rows))==100
rng=random.Random(subject+'/'+folder.name)
positions=list(range(4))*25;rng.shuffle(positions)
with (folder/'impor.csv').open('w',encoding='utf-8-sig',newline='') as out:
    writer=csv.writer(out);writer.writerow(['mapel','kelas','tingkat','soal','a','b','c','d','kunci','bahasan','gambar','kesulitan'])
    for i,(level,prompt,correct,wrong,explanation) in enumerate(rows):
        rng.shuffle(wrong);choices=list(wrong);choices.insert(positions[i],correct)
        writer.writerow([subject,'sd_3','advanced' if level=='sulit' else 'basic',prompt,*choices,'ABCD'[positions[i]],explanation,'',level])
digest=hashlib.sha256((folder/'impor.csv').read_bytes()).hexdigest()
report={'kelas':'sd_3','mapel':subject,'materi':title,'semester':semester,'jumlah_soal':100,'kesulitan':{'mudah':30,'sedang':30,'sulit':40},'checksum_csv':digest,'opsi':'empat opsi berbeda; tepat satu kunci per butir','sebaran_kunci':dict(Counter('ABCD'[x] for x in positions)),'gambar':'Tidak ada; semua informasi tersedia di teks.','review_status':'Menunggu audit silang pengelola utama sebelum impor.'}
(folder/'audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'folder':str(folder),'rows':100,'sha256_csv':digest},ensure_ascii=False))

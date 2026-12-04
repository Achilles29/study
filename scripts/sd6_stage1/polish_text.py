"""Apply recorded readability edits only to new drafts, before publication."""
from pathlib import Path
import re,json,hashlib
HERE=Path(__file__).resolve().parent
assert not any((HERE.parents[1]/'docs/kurikulum/kelas-06-sd/bank-soal').rglob('import-receipt.json')), 'Published grade6 packages are frozen; use a recorded revision.'
files=[p for p in HERE.glob('*.txt')if '-foundation-review'not in p.name]
records=[]
def clean(s):
 s=re.sub(r'(?<=[A-Za-z])(?=\d)|(?<=\d)(?=[A-Za-z])',' ',s)
 s=re.sub(r'(?<=[²³])(?=[A-Za-z])',' ',s)
 words='adalah|berada|berisi|beralih|berjarak|bernilai|berbanding|berharga|bertambah|berkurang|berselang|berubah|bukan|dengan|dari|dan|diizinkan|ditambah|ditetapkan|dipilih|dikurangi|dibanding|hanya|harus|ialah|jadi|keduanya|kecil|kini|lain|lebih|masing|memilih|menjadi|memerlukan|mempunyai|mengangkat|menghadap|mengisi|mengubah|merupakan|perlu|saja|selalu|sebesar|selisih|sehingga|setara|setelah|setiap|sudah|tak|tanpa|tepat|terbuka|tertutup|terisi|tetap|tidak|untuk|yang'
 s=re.sub(r'\b([ABCDPQRSTXYZabcdnpqxy])(?=(?:'+words+r')\b)',r'\1 ',s)
 s=re.sub(r'\b([ABCDPQRSTXYZ])ke([ABCDPQRSTXYZ])\b',r'\1 ke \2',s)
 s=re.sub(r'\b([ABCDPQRSTXYZ])dan([ABCDPQRSTXYZ])\b',r'\1 dan \2',s)
 for a,b in{'FPBapa pun':'FPB berapa pun','char a=':'a=','ada4susunan':'ada 4 susunan','Qdua':'Q dua','Rberalih':'R beralih','ytetap':'y tetap','xtetap':'x tetap','ydan':'y dan','xdan':'x dan','adan':'a dan','dmasing':'d masing','xpertama':'x pertama','xpositif':'x positif','ynegatif':'y negatif'}.items():s=s.replace(a,b)
 return s
for p in files:
 before=p.read_text();after=clean(before)
 after=after.replace('Dua bagian tak bertumpuk berluas 8×5 cm²dan 4×3 cm². Luas gabungannya?','Dua persegi panjang berukuran 8 cm × 5 cm dan 4 cm × 3 cm digabung tanpa tumpang tindih. Luas gabungannya?')
 after=after.replace('Dua bagian tak bertumpuk berluas 8×5 cm² dan 4×3 cm². Luas gabungannya?','Dua persegi panjang berukuran 8 cm × 5 cm dan 4 cm × 3 cm digabung tanpa tumpang tindih. Luas gabungannya?')
 if after!=before:
  p.write_text(after);records.append({'file':p.name,'before_sha256':hashlib.sha256(before.encode()).hexdigest(),'after_sha256':hashlib.sha256(after.encode()).hexdigest(),'changed_lines':sum(a!=b for a,b in zip(before.splitlines(),after.splitlines()))})
(HERE/'TEXT-POLISH.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
print('Readability edits:',len(records),'files')

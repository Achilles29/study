"""Presentation-only: show a shared reading once in the review Markdown, CSV unchanged."""
from core import *
import re
def media(t):return re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'\n\n![Ilustrasi data](gambar/'+m[1].strip()+')\n\n',t)
for r in SCOPE:
 p=destination(r['mapel'],int(r['nomor_materi']))
 if not(p/'impor.csv').exists():continue
 rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));author=json.loads((p/'AUTHORING.json').read_text());sha=digest(p/'impor.csv')
 text=[f"# {r['materi']} — kelas 9 SMP",'',
 'Bacaan bersama ditampilkan sekali untuk pertanyaan di bawahnya. Di CSV dan aplikasi, setiap soal tetap menyertakan bacaan lengkap.','']
 previous=None;contexts={};testlet_count=0
 for i,(row,item)in enumerate(zip(rows,author),1):
  prompt=row['soal'];tid=item.get('testlet')
  if tid:
   context,prompt=prompt.rsplit('\n\n',1)
   if tid in contexts:assert contexts[tid]==context
   else:contexts[tid]=context
   if tid!=previous:
    testlet_count+=1;text.extend(['---','',f'**Bacaan {testlet_count}**','',media(context),''])
  text.extend([f"## {i}. {row['kesulitan'].capitalize()}",'',media(prompt),''])
  text.extend(f'- **{k.upper()}.** {media(row[k])}'for k in'abcd')
  text.extend(['',f"**Kunci: {row['kunci']}.** {row['bahasan']}",'']);previous=tid
 output='\n'.join(text);assert len(re.findall(r'^## \d+\. ',output,re.M))==100
 (p/'SOAL-DAN-PEMBAHASAN.md').write_text(output);assert digest(p/'impor.csv')==sha
print('Rendered all existing review files; CSV content unchanged')

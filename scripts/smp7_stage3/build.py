from pathlib import Path
from collections import Counter
import json,hashlib
from package import export,destination,ROOT
HERE=Path(__file__).resolve().parent;SUBJECTS=['pjok','informatika','koding-dan-kecerdasan-artifisial']
FOUND=json.loads((HERE/'FOUNDATIONS.json').read_text())
def raw(s,n):
 p=HERE/f'{s}-{n:02}.txt'
 if not p.exists():return []
 lines=p.read_text().splitlines();context=[];case=0;items=[];digest=hashlib.sha256(p.read_bytes()).hexdigest()
 for i,line in enumerate(lines,1):
  if not line or line.startswith('#'):continue
  if line.startswith('@ '):context=[line[2:]];case+=1;continue
  if not line.startswith(('e|','m|','h|')):context.append(line);continue
  parts=line.split('|');assert len(parts)==7,(p,i,len(parts));level,prompt,ans,w1,w2,w3,why=parts;assert len(set([ans,w1,w2,w3]))==4,(p,i)
  items.append({'difficulty':{'e':'mudah','m':'sedang','h':'sulit'}[level],'prompt':('\n'.join(context)+'\n\n'if context else'')+prompt,'answer':ans,'wrong':[w1,w2,w3],'explanation':why,'source':{'kind':'baru','subject':s,'grade':'smp_7','material':n,'skill':f'{s} kelas7 materi {n}','authoring_file':str(p.relative_to(ROOT)),'authoring_file_sha256':digest,'case':case,'line':i}})
 return items

def merged(s,n):
 a=FOUND.get(s,{}).get(str(n),[]).copy()+raw(s,n)+[q for q in json.loads((HERE/'QUANT-AUTHORING.json').read_text())if q['source']['subject']==s and q['source']['material']==n]
 assert Counter(q['difficulty']for q in a)=={'mudah':30,'sedang':30,'sulit':40},(s,n,Counter(q['difficulty']for q in a))
 assert len({q.get('prompt',q.get('existing',{}).get('prompt'))for q in a})==100,(s,n)
 return sorted(a,key=lambda q:['mudah','sedang','sulit'].index(q['difficulty']))
def build(s,n):
 a=merged(s,n)
 from images import decorate
 decorate(s,n,a)
 p=export(s,n,a,[f'Kurikulum satu tahun kelas7; semester {1 if n<=4 else 2}; CP Fase D.','30 mudah/30 sedang/40 sulit. Asal butir dan penggunaan prasyarat dari SD dinyatakan, versi/ID dasar tetap.','Beberapa pertanyaan berbagi bacaan atau kasus; jumlah soal bukan jumlah konteks independen.','Kesulitan editorial belum dikalibrasi peserta olimpiade. Pilihan ganda tidak menggantikan praktik bahasa, partisipasi, atau penyelidikan lapangan.'])
 (p/'AUTHORING.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n');return p
if __name__=='__main__':
 for s in SUBJECTS:
  for n in range(1,9):build(s,n)

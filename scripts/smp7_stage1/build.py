from pathlib import Path
from collections import Counter
import json,hashlib,re
from package import export,destination,ROOT
HERE=Path(__file__).resolve().parent
SUBJECTS=['matematika','bahasa-indonesia','ipa']
FOUND=json.loads((HERE/'FOUNDATIONS.json').read_text())
RAW_MATH=json.loads((HERE/'MATH-AUTHORING.json').read_text());RAW_IPA=json.loads((HERE/'IPA-QUANT-AUTHORING.json').read_text())
def raw(subject,n):
 p=HERE/f'{subject}-{n:02}.txt'
 if not p.exists():return []
 lines=p.read_text().splitlines();context=[];case=0;items=[];digest=hashlib.sha256(p.read_bytes()).hexdigest()
 for i,line in enumerate(lines,1):
  if not line or line.startswith('#'):continue
  if line.startswith('@ '):context=[line[2:]];case+=1;continue
  if not line.startswith(('e|','m|','h|')):context.append(line);continue
  parts=line.split('|');assert len(parts)==7,(p,i)
  level,prompt,ans,*rest=parts;wrong=rest[:3];why=rest[3]
  assert len(set([ans]+wrong))==4,(p,i)
  items.append({'difficulty':{'e':'mudah','m':'sedang','h':'sulit'}[level],'prompt':('\n'.join(context)+'\n\n'if context else'')+prompt,'answer':ans,'wrong':wrong,'explanation':why,'source':{'kind':'baru','subject':subject,'grade':'smp_7','material':n,'skill':f'Kurikulum kelas7 {subject} materi{n}','authoring_file':str(p.relative_to(ROOT)),'authoring_file_sha256':digest,'line':i,'case':case}})
 return items
# Unlike SD source wording, the target explains exact reuse and avoids pretending foundation items are new.
def merged(s,n):
 a=FOUND.get(s,{}).get(str(n),[]).copy()
 gen=RAW_MATH.get(str(n),[])if s=='matematika'else RAW_IPA.get(str(n),[])if s=='ipa'else[]
 gen=json.loads(json.dumps(gen))
 if gen:
  p=HERE/('math_bank.py'if s=='matematika'else'ipa_quant.py');digest=hashlib.sha256(p.read_bytes()).hexdigest()
  for index,q in enumerate(gen):q['source'].update(authoring_file=str(p.relative_to(ROOT)),authoring_file_sha256=digest,design_variant=index//(20 if s=='matematika'or n in[6,7]else 13)+1)
 a+=gen+raw(s,n)
 assert Counter(q['difficulty']for q in a)=={'mudah':30,'sedang':30,'sulit':40},(s,n,Counter(q['difficulty']for q in a))
 assert len({q.get('prompt',q.get('existing',{}).get('prompt'))for q in a})==100,(s,n)
 return sorted(a,key=lambda q:['mudah','sedang','sulit'].index(q['difficulty']))
def build(s,n):
 a=merged(s,n)
 from images import decorate
 decorate(s,n,a)
 p=export(s,n,a,[f'Rancangan satu tahun kelas7, semester {1 if n<=4 else 2}, CP Fase D.','30 mudah/30 sedang/40 sulit. Butir dasar bersama mempertahankan versi dan ID; tidak dihitung sebagai karya baru.','Ragam tugas dan kasus dicatat dalam ASAL-BUTIR.json; soal kuantitatif mempunyai variasi angka pada desain kompetensi yang dinyatakan.','Kesulitan merupakan label editorial, belum dikalibrasi peserta atau seleksi olimpiade. Pilihan ganda tidak menggantikan praktik, diskusi atau karya.'])
 (p/'AUTHORING.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n')
 return p
if __name__=='__main__':
 for s in SUBJECTS:
  for n in range(1,9):build(s,n)

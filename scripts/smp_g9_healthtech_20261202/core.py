from pathlib import Path
import csv,json,hashlib
ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
BACK=Path('/root/backups/smp-g9-healthtech-20261202')
SCOPE=json.loads((HERE/'SCOPE.json').read_text())
SUBJECTS=['pjok', 'informatika', 'koding-dan-kecerdasan-artifisial']
def save(p,x):
 p.parent.mkdir(parents=True,exist_ok=True)
 p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def revision(s,n):
 p=HERE/'REVISIONS.json'
 return json.loads(p.read_text()).get(f'{s}:{n}',{})if p.exists()else{}
def destination(s,n):return ROOT/(revision(s,n).get('folder')or next(r['folder']for r in SCOPE if r['mapel']==s and int(r['nomor_materi'])==n))
def draft_path(s,n):return ROOT/revision(s,n)['draft']if revision(s,n)else HERE/'drafts'/f'{s}-{n:02}.txt'
def read_draft(s,n):
 p=draft_path(s,n);items=[];context='';testlet=None
 for line_number,line in enumerate(p.read_text().splitlines(),1):
  if not line.strip()or line.startswith('#'):continue
  if line.startswith('@ '):
   testlet,context=line[2:].split('|',1);context=context.replace('\\n','\n');continue
  if line=='@':context='';testlet=None;continue
  v=line.split('|');assert len(v)==5,(p.name,line_number,len(v))
  level,prompt,answer,wrong,why=v;opts=wrong.split('~');assert level in ['E','M','H'] and len(opts)==3
  items.append(dict(difficulty={'E':'mudah','M':'sedang','H':'sulit'}[level],prompt=(context+'\n\n'if context else'')+prompt.replace('\\n','\n'),answer=answer,wrong=opts,explanation=why,source_line=line_number,testlet=testlet))
 return items

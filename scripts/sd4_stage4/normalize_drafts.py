"""Repair accidental missing spaces in unpublished text, recording every proposal for review."""
from pathlib import Path
from collections import Counter
from functools import lru_cache
import re,csv,math,json,sys
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
if '--apply' in sys.argv:
 raise SystemExit('Draft normalization is frozen after manual correction; do not reapply heuristic splits.')
counts=Counter()
for p in (ROOT/'docs/kurikulum').glob('**/kelas-03-sd/bank-soal/*/*/impor.csv'):
 for r in csv.DictReader(p.open(encoding='utf-8-sig')):
  for field in ['soal','a','b','c','d','bahasan']:
   counts.update(w.lower()for w in re.findall(r'[A-Za-z]+',r[field]))
# Core Grade3 is not under an extra path segment in all glob implementations.
for p in (ROOT/'docs/kurikulum/kelas-03-sd/bank-soal').glob('*/*/impor.csv'):
 for r in csv.DictReader(p.open(encoding='utf-8-sig')):
  for field in ['soal','a','b','c','d','bahasan']:counts.update(w.lower()for w in re.findall(r'[A-Za-z]+',r[field]))
vocab={w for w,c in counts.items()if len(w)>=2 and c>=2}
vocab.update({'reset','amatan','sitasi','anatomi','parafrasa','nonrespons','infiltrasi','transpirasi','omnivor','tekstual','akurasi','terkonfirmasi','percepatan','kesopanan','dilebihkan','dekomposisi'})
changes=[]
@lru_cache(None)
def split(word):
 if word.lower()in vocab or len(word)<5:return word
 n=len(word);best={n:(0,0,[])}
 for i in range(n-1,-1,-1):
  opts=[]
  for j in range(i+1,n+1):
   piece=word[i:j]
   valid=piece.lower()in vocab or(len(piece)==1 and piece.isupper())
   if valid and j in best:
    k,score,parts=best[j];opts.append((k+1,score-math.log1p(counts[piece.lower()]),[piece]+parts))
  if opts:best[i]=min(opts,key=lambda x:(x[0],x[1]))
 if 0 not in best or best[0][0]<2:return word
 parts=best[0][2]
 if all(x.lower()in {'nya','lah','kah','kan','an','ku','mu'}for x in parts[1:]):return word
 if parts[0].lower()in {'di','ke','per','pe','ber','ter'}and len(parts)<=3 and parts[-1].lower()in {'nya','kan','an'}:return word
 combined=[]
 for part in parts:
  if combined and part.lower()in {'nya','lah','kah','ku','mu'}:combined[-1]+=part
  else:combined.append(part)
 parts=combined
 if any(len(x)==1 and not x.isupper()for x in parts):return word
 return ' '.join(parts)
for p in HERE.glob('*.txt'):
 before=p.read_text();text=before
 text=re.sub(r'(?<=[A-Za-z])(?=\d)|(?<=\d)(?=[A-Za-z])',' ',text)
 text=re.sub(r'(?<=[a-z])(?=[A-Z])',' ',text)
 def replace(m):
  old=m[0];new=split(old)
  if new!=old:changes.append({'file':p.name,'old':old,'new':new})
  return new
 text=re.sub(r'[A-Za-z]+',replace,text)
 if '--apply'in sys.argv:p.write_text(text)
(HERE/'SPACING-REVIEW.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'proposals':len(changes),'unique':len({(c['old'],c['new'])for c in changes}),'applied':'--apply'in sys.argv}))

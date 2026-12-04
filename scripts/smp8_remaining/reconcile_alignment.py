from core import *
from collections import Counter
path=HERE/'FOUNDATIONS.json';backup=HERE/'FOUNDATIONS-BEFORE-ALIGNMENT.json'
assert not backup.exists(),'Reconciliation already run; never reselect after publication'
backup.write_bytes(path.read_bytes());f=json.loads(path.read_text());removed=[]
replacements={('informatika',3):{'mudah':30,'sedang':30,'sulit':40},('informatika',2):{'mudah':30},('sains-olimpiade-ipa',6):{'sulit':40},('sosial-olimpiade-ips',5):{'sulit':40},('matematika-olimpiade',6):{'sulit':20},('matematika-olimpiade',4):{'sulit':20},('matematika-olimpiade',8):{'sulit':20},('logika-dan-riset',1):{'sulit':40},('seni-rupa',2):{'sulit':20},('pendidikan-pancasila',3):{'sulit':20}}
for(s,n),counts in replacements.items():
 keep=[];done=Counter()
 for q in f[s][str(n)]:
  d=q['difficulty']
  if done[d]<counts.get(d,0):done[d]+=1;removed.append(dict(subject=s,material=n,difficulty=d,question_id=int(q['existing']['id']),reason='Diganti butir baru yang lebih langsung menilai judul materi; sumber lama tidak diubah.'))
  else:keep.append(q)
 assert dict(done)==counts;f[s][str(n)]=keep
save(path,f);save(HERE/'ALIGNMENT-REPLACEMENTS.json',removed);print('Replaced source candidates',len(removed))

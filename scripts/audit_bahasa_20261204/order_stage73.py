"""Map authored difficulty tiers onto shuffled published rows, preserving original ID and tag."""
from pathlib import Path
import csv,json
H=Path(__file__).resolve().parent;R=H.parents[1];S=H/'stage-73'
assert not(S/'RECEIPT.json').exists()
folder=R/'docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/informatika-dan-literasi-digital/01-teknologi-sebagai-alat-bantu'
rows=list(csv.DictReader((folder/'impor.csv').open(encoding='utf-8-sig')))
draft={int(x.split('|',1)[0]):x for x in (H/'id1-01.txt').read_text().splitlines()}
levels={i:('mudah' if i<=30 else 'sedang' if i<=60 else 'susah') for i in draft}
images={i for i,t in draft.items()if '[GAMBAR:1]' in t}
mapping={6:6,30:64};avail=set(draft)-{6,64};targets=set(draft)-{6,30}
# Keep same image slot where the authored level matches, then use remaining original slots of same level.
for i in sorted(images&avail):
 if i in targets and rows[i-1]['gambar'] and rows[i-1]['kesulitan']==levels[i]:
  mapping[i]=i;targets.remove(i);avail.remove(i)
for i in sorted(images&avail):
 candidates=[j for j in sorted(targets)if rows[j-1]['gambar'] and rows[j-1]['kesulitan']==levels[i]]
 if not candidates:candidates=[j for j in sorted(targets)if rows[j-1]['kesulitan']==levels[i]]
 j=candidates[0];mapping[j]=i;targets.remove(j);avail.remove(i)
for level in ['mudah','sedang','susah']:
 aa=[i for i in sorted(avail)if levels[i]==level];bb=[j for j in sorted(targets)if rows[j-1]['kesulitan']==level]
 assert len(aa)==len(bb)
 for j,i in zip(bb,aa):mapping[j]=i;targets.remove(j);avail.remove(i)
assert not avail and not targets and len(mapping)==100 and len(set(mapping.values()))==100
out=[]
for j,i in sorted(mapping.items()):
 assert rows[j-1]['kesulitan']==levels[i]
 out.append(str(j)+'|'+draft[i].split('|',1)[1])
(H/'id1-01-ordered.txt').write_text('\n'.join(out)+'\n')
(S/'ORDERING.json').write_text(json.dumps(dict(note='Draft numbering sorted by difficulty; source tags shuffled; all IDs retain original difficulty and key position.',slots=[dict(number=j,authored_number=i,difficulty=levels[i],old_image=bool(rows[j-1]['gambar']),authored_image=i in images)for j,i in sorted(mapping.items())]),ensure_ascii=False,indent=2)+'\n')
print('visual slots',[(j,i,levels[i])for j,i in sorted(mapping.items())if i in images])

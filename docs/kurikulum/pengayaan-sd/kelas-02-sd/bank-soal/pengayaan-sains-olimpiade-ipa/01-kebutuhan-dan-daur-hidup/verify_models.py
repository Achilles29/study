"""Sebelas pemeriksaan hitungan/alternatif terarah; bukan audit seluruh konsep biologis."""
from itertools import product,combinations
from collections import deque
checks=[]
def ck(n,condition,detail):
 assert condition,(n,detail)
 checks.append((n,detail))
start='BCAD';goal='BDCA';queue=deque([(start,0)]);seen={start};distance=None
while queue:
 s,d=queue.popleft()
 if s==goal:distance=d;break
 for i,j in combinations(range(4),2):
  v=list(s);v[i],v[j]=v[j],v[i];v=''.join(v)
  if v not in seen:seen.add(v);queue.append((v,d+1))
ck(61,distance==2,'Dua pertukaran minimum, ditemukan BFS.')
state=(14-9,9-4,4-2,2)
ck(62,state==(5,5,2,2) and sum(state)==14,'Telur5/ulat5/pupa2/dewasa2, total14.')
finalA=20-8-6;gains=(finalA-2,8-4,6-1)
ck(68,finalA==6 and gains==(4,4,5),'TinggiA6, pertambahanA/B/C4/4/5.')
ck(69,2*3==6 and 6>5,'Perbandingan dari10biji: X6/Y5.')
paths=[(3,3,())]
for day in range(1,8):
 nxt=[]
 for p,q,hist in paths:
  if 1<=day<=3 and p:nxt.append((p-1,q,hist+('P',)))
  if 3<=day<=5 and q:nxt.append((p,q-1,hist+('Q',)))
 if not nxt:break
 paths=nxt
ck(74,day-1==5 and len(paths)==2 and {p+q for p,q,_ in paths}=={1},'Dua rencana optimal memberi5hari dan1jatah tidak terpakai.')
onlyroot=5-3;onlyleaf=4-3;neither=8-(onlyroot+onlyleaf+3)
ck(78,(onlyroot,onlyleaf,neither)==(2,1,2),'Terlihat akar saja2/daun saja1/keduanya3/tidak satu pun2.')
relations={('earlier' if k<l else 'later' if k>l else 'same') for k,l in product([4.5,5,5.5,6,6.5,7],[6.5,7,7.5,8])}
ck(79,relations=={'earlier','later','same'},'Selang foto membolehkan tiga urutan; waktu bukan hari bulat yang diwajibkan.')
retained=(10-6,8-2)
ck(92,retained==(4,6) and retained[1]-retained[0]==2,'Dua media awal kering: tertahan4/6, selisih2.')
choices={hatch+4 for hatch in (2,3)}
ck(94,choices=={6,7},'Kpupa awal6atau7, L7: lebih dahulu atau bersamaan.')
possible=[d for d in range(1,10) if 2<d<4]
ck(95,possible==[3],'Tanggal daun hanya3 di antara akar2 dan bunga4.')
neworiginal={9-extra-6 for extra in (1,2) if 0<=9-extra-6<=4}
ck(99,neworiginal=={1,2},'Tambahan sudahberakar1atau2 memberi asalawal baru2atau1.')
for n,detail in checks:print(f'{n}: PASS — {detail}')
print(f'{len(checks)}/{len(checks)} pemeriksaan terarah lulus.')

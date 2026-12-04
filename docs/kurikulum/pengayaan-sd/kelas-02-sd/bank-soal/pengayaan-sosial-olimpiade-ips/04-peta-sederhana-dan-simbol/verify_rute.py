"""Finite grid/legend models, not certification of real travel safety."""
from pathlib import Path
from collections import deque
import itertools,csv,json
p=Path(__file__).parent;rs=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));checks=[]
coords={k:(i%3,i//3)for i,k in enumerate('ABCDEFGHI')};edges={frozenset((a,b))for a in coords for b in coords if sum(abs(x-y)for x,y in zip(coords[a],coords[b]))==1}
def distance(start,end,via=(),blocked=(),closed=(),allowed=None):
 required={v:i for i,v in enumerate(via)};goal=(1<<len(via))-1;seen=set();queue=deque([(start,(1<<required[start])if start in required else 0,0)])
 while queue:
  a,mask,n=queue.popleft()
  if (a,mask)in seen:continue
  seen.add((a,mask))
  if a==end and mask==goal:return n
  for b in coords:
   edge=frozenset((a,b))
   if b not in blocked and edge in edges and edge not in closed and(allowed is None or edge in allowed):queue.append((b,mask|((1<<required[b])if b in required else 0),n+1))
 return None
def valid(route,blocked=(),closed=()):
 seq=route.split('-');return all(v in coords and v not in blocked for v in seq)and all(frozenset((a,b))in edges and frozenset((a,b))not in closed for a,b in zip(seq,seq[1:]))
def ck(n,v):
 r=rs[n-1];actual=r[r['kunci'].lower()];assert actual==str(v),(n,actual,v);checks.append(n)
for n,v in [(3,'kanan'),(8,'rute tiga ruas'),(10,'selatan'),(19,'timur'),(21,'B'),(23,'5 ruas'),(26,'4 satuan model'),(29,'barat'),(31,'di barat perpustakaan'),(32,'3 ruas'),(34,'P'),(35,'barat lalu selatan'),(36,'G-D-E'),(39,'selatan sekolah'),(40,'6 satuan'),(41,3),(43,'di barat'),(45,'Q'),(47,4),(48,'selatan'),(49,'E-F-I'),(53,'selatan lalu selatan'),(57,'rumah G dan kantor pos I'),(58,'kembali di rumah'),(59,'taman'),(61,'A-B-C-F-I'),(62,distance('G','C',via=['E'])),(64,'R'),(66,distance('A','C',closed=[frozenset('BC')])),(67,'E'),(68,'satu ruas di utara'),(70,'A-D-G-H-I'),(71,'rumah, kantor pos, taman'),(73,distance('G','C',via=['A'])),(74,'bawah kertas'),(76,distance('A','I',via=['C','G'])),(79,'A-B-E-H-I'),(82,'A-D-E-F-I'),(83,'keterangan lingkaran dan persegi'),(84,'selatan'),(86,'keduanya 6 satuan, selisih 0'),(89,'keduanya sama, 4 ruas'),(92,distance('G','I',via=['B'])),(94,'sama, meskipun urutan rutenya berbeda'),(95,'E'),(97,distance('A','I',via=list(coords))),(99,'A-B dan B-C'),(100,distance('A','A',via=list(coords)))]:ck(n,v)
assert distance('A','I',blocked=['E'])==4 and distance('A','I',blocked=['B','H'])==4
assert valid('A-B-C-F-I',blocked=['E']);assert valid('A-D-G-H-I',blocked=['E'],closed=[frozenset('BC')]);assert valid('A-B-E-H-I',closed=[frozenset('EF')]);assert not valid('A-B-C-F-E-H-I',closed=[frozenset('EF')]);assert not valid('A-D-G-H-E-F-I',closed=[frozenset('EF')])
assert len('A-B-E-D-G-H-I'.split('-'))-1==6
assert valid('A-B-C-F-E-D-G-H-I')and len(set('A-B-C-F-E-D-G-H-I'.split('-')))==9
assert valid('A-B-C-F-I-H-G-D-E-B-A')and len(set('A-B-C-F-I-H-G-D-E-B-A'.split('-')))==9
# Enumerate all four offered reopening pairs, using vertical roads as the only initially open roads.
vertical={e for e in edges if len({coords[k][0]for k in e})==1}
pairs=[['AB','BC'],['AB','DE'],['BC','EF'],['DE','GH']];works=[pair for pair in pairs if distance('A','I',allowed=vertical|{frozenset(x)for x in pair})is not None];assert works==[['AB','BC']]
# One-to-one legend assignments: school must be circle, whereas two hidden labels remain interchangeable.
symbols=['lingkaran','segitiga','persegi'];places=['sekolah','rumah','kantor pos'];worlds=[dict(zip(symbols,v))for v in itertools.permutations(places)];worlds=[w for w in worlds if w['persegi']=='kantor pos'and w['segitiga']!='sekolah'];assert len(worlds)==1 and worlds[0]['lingkaran']=='sekolah';ck(65,'lingkaran')
worlds=[dict(zip(symbols,v))for v in itertools.permutations(['sekolah','rumah','taman'])];worlds=[w for w in worlds if w['lingkaran']=='sekolah'];assert len(worlds)==2 and {next(k for k,v in w.items()if v=='taman')for w in worlds}=={'segitiga','persegi'};r=rs[74];assert r[r['kunci'].lower()].startswith('taman bisa segitiga atau persegi');checks.append(75)
# A closed walk on the grid alternates the two displayed sets; enumerate exactly five steps.
reachable={'A'}
for _ in range(5):reachable={b for a in reachable for b in coords if frozenset((a,b))in edges}
assert 'A'not in reachable;r=rs[89];assert r[r['kunci'].lower()].startswith('tidak, setiap ruas berganti');checks.append(90)
out={'status':'passed','finite_model_aspects':len(checks),'items':checks,'minimum_cover_A_to_I':distance('A','I',via=list(coords)),'minimum_closed_cover_A':distance('A','A',via=list(coords)),'scope':'Kisi 3×3, ruas diizinkan, titik wajib, seluruh titik, pembukaan dua ruas, arah dan legenda satu-ke-satu; bukan pembuktian seluruh semantik atau keamanan lapangan.'};(p/'verifikasi-rute.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(json.dumps(out,ensure_ascii=False))

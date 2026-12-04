"""15aspek formal terarah; bukan pengganti pembacaan semantik100soal."""
from pathlib import Path
from itertools import permutations,combinations,product
import csv,json
p=Path(__file__).resolve().parent;r=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));out=[]
def check(n,condition,result,fragment):
 assert condition,(n,result)
 answer=r[n-1][r[n-1]['kunci'].lower()]
 assert fragment in answer,(n,answer,fragment)
 out.append({'nomor':n,'hasil':result,'status':'lulus'})
valid=[s for s in permutations('ABCD')if s.index('A')<s.index('B')<s.index('C')and s.index('A')<s.index('D')<s.index('C')]
check(61,len(valid)==2,valid,'Dua urutan')
# Final identities after3arrivals and2departures, no return.
old={0,1};all_ids=set(range(5));remaining=[all_ids-set(gone)for gone in combinations(all_ids,2)]
counts=sorted({len(s&old)for s in remaining})
check(64,counts==[0,1,2],counts,'Nol, satu, atau dua')
# Weekday Mon0..Sun6: Friday4, minus2days plus1day.
photo=4-2+1
check(65,photo==3,photo,'Kamis')
# Exactlyone incorrect source: beforeTuesday, afterWednesday, Thursday.
valid=[]
for day in range(5):
 truths=[day<1,day>2,day==3]
 if truths.count(False)==1:valid.append((day,truths.index(False)))
check(67,valid==[(3,0)],valid,'A salah, pemasangan Kamis')
# Camera+2min, displayed minute10, entry actualminute5.
delta=(10-2)-5
check(70,delta==3,delta,'Tiga menit')
intersection={d for d in range(7)if d>0and d<4}&{d for d in range(7)if d>2and d<5}
check(73,intersection=={3},sorted(intersection),'Kamis')
# Ordinal day/phase. Morning0,noon1,night2; no inventedclocktime.
possible=[day for day in range(1,6)if (2,0)<(day,1)<(5,0)]
check(77,possible==[2,3,4],possible,'Selasa, Rabu, atau Kamis')
# Test second-granularity window, inclusion lower/exclusion upper.
possible=[second for second in range(601)if second>=5*60and not second>=8*60]
check(79,min(possible)==300and max(possible)==479,{'lower_included_seconds':min(possible),'upper_excluded_seconds':max(possible)+1},'tepat 09.05 atau sesudahnya, tetapi sebelum 09.08')
sources={'P':({'orang','tempat'},3),'Q':({'tempat','waktu'},2),'R':({'orang'},1),'S':({'waktu'},1)}
plans=[]
for k in range(1,5):
 for group in combinations(sources,k):
  if set().union(*(sources[x][0]for x in group))=={'orang','tempat','waktu'}:plans.append((sum(sources[x][1]for x in group),group))
opt=min(plans)
check(81,opt==(3,('Q','R')),opt,'Q dan R, total 3 tanda')
# Enumerate two crop sets on same4individuals, covering all4.
overlaps={len(set(a)&set(b))for a in combinations(range(4),3)for b in combinations(range(4),2)if len(set(a)|set(b))==4}
check(82,overlaps=={1},sorted(overlaps),'Satu orang')
ages=(5+2,5+2+1)
check(83,ages==(7,8),ages,'7 tahun dan 8 tahun')
# Morning8fixed WLOG by symmetry; every6-person evening subset of12possibleguests.
morning=set(range(8));sizes=[len(morning&set(e))for e in combinations(range(12),6)]
check(88,(min(sizes),max(sizes))==(2,6),{'min':min(sizes),'max':max(sizes)},'2 orang dan 6 orang')
physical=2+3-1+2;original=2
check(93,(physical,original)==(6,2),{'physical':physical,'original':original},'Enam benda fisik, dua foto asal')
# Oneboard install, ornaments on/off/on. Compare all eligibleB/Cpositions.
# Aat0 (no board); Bcan1or3; Ccan2or4.
orders={tuple(name for _,name in sorted([(0,'A'),(b,'B'),(c,'C')]))for b in [1,3]for c in [2,4]}
check(95,orders=={('A','B','C'),('A','C','B')},sorted(orders),'A sebelum B dan C, tetapi urutan B/C belum pasti')
# Fourserial events, lower>=exhibition2, upper<closing3.
stages=[x for x in range(4)if x>=2and x<3]
check(98,stages==[2],stages,'Pameran')
report={'status':'lulus','aspek':len(out),'scope':'15aspek formal pada15butir. Tidak mengklaim model memeriksa seluruh100semantik/asal sumber; actualfullread terpisah.','results':out}
(p/'hasil-pemeriksaan-terarah.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'lulus','aspek':len(out)},ensure_ascii=False))

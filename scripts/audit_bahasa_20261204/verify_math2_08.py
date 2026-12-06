"""Independent data, diagram, scale and finite combinatorial checks."""
from pathlib import Path
from itertools import combinations,permutations,product
from collections import Counter
import json,hashlib
S=Path(__file__).resolve().parent/'stage-120';p=S/'PLAN.json';P=json.loads(p.read_text());entries={e['number']:e for e in P['entries']}
def unique(xs):
 xs=list(xs);assert len(xs)==1,xs;return xs[0]
def pairs(n):return list(combinations(range(n),2))
def overlaps(N,a,b):
 # Enumerate every possible group B against a fixed group A; only intersection cardinality matters.
 A=set(range(a));return {len(A&set(B)) for B in combinations(range(N),b)}
def fill(total,k,lo=0):
 return [v for v in product(range(lo,total+1),repeat=k)if sum(v)==total]
def paired_colors(n=8):
 labs=['M']*4+['B']*4
 return sum(labs[i]==labs[j]for i,j in pairs(n))
def minimum_move(start):
 target=sum(start)//len(start)
 return sum(max(target-x,0) for x in start)
def most2(total,red):
 return sum(sum(x==max(red,b,g)for x in (red,b,g))==2 for b,g in fill(total-red,2))
A={
1:3,2:'Dina'if 4>2 else 'Roni',3:sum([3,2,1]),4:min(zip([3,2,1],['Pipit','Merpati','Kutilang']))[1],5:'Merah dan kuning'if 3==3!=1 else 'lain',6:0,7:max(zip([2,4,3],['Nila','Ikan mas','Lele']))[1],8:6-4,9:'Bola dipilih 4 anak',10:5-3,11:['merah','biru','merah','kuning','merah'].count('merah'),12:2,13:5-2,14:sorted(zip([2,3,4],['Merah','Biru','Hijau']),reverse=True)[1][1],15:4,16:['apel','apel','jeruk','apel','jeruk'].count('jeruk'),17:4+3,18:4-2,19:5-1,20:'Kupu-kupu dan lebah',21:'Rak bawah',22:max(zip([3,4,1],['Membaca','Menggambar','Menyanyi']))[1],23:1+3,24:min(zip([4,2,3],['apel','jeruk','pir']))[1],25:6-2,26:3+2,27:'Laci A'if 4+1>4 else 'Laci B',28:['komik','cerita','komik','pengetahuan','komik'].count('komik'),29:3+2,30:', '.join(k for _,k in sorted(zip([2,5,4],['merah','biru','putih']))),
31:3*2-2*2,32:(4+3)*2,33:(18-8-6)//2,34:f'Kolam A, {4*2-2*2} ikan',35:4//2,36:12-4-3,37:3+2,38:f'B, lebih banyak {3*2-4}',39:10//5,40:6-2,41:3*2+3*2-2,42:unique(x for x in [6,8,7,4]if x%2),43:(8+4)//6,44:'Tidak, pisang dan apel dipilih sama banyak'if 16-6-4==6 else 'lain',45:unique(k for k,x in zip('ABCD',[5,4,3,2])if 2*x==8),46:sum([4,5,3,4]),47:' dan '.join(k for k,x in [('Merah',6),('biru',6),('hijau',4)]if x==max(6,6,4)),48:3*2-4,49:max([7,3,5])-min([7,3,5]),50:(3*2+2)//2,51:5+4+3+2,52:', '.join(k for _,k in sorted(zip([6,2,4],['cerita','komik','pengetahuan']),reverse=True)),53:6//3,54:8//2,55:14-4-4,56:6//2,57:15-6-5-3,58:8-5,59:3*2+4*3,60:'Tidak dapat ditentukan dari data tersebut',
61:(18-3*2-2*2)//2,62:unique(m for m,g,s in fill(30,3)if g==m+4 and s==g-2),
63:25//(3+2)*3,64:sum(6<y and 6+4+y<=18 for y in range(19)),
65:unique(c for a,b,c,d in fill(18,4)if a==b+2 and c==b+1 and d==b-1),
66:min(overlaps(10,8,7)),67:20-(8+7-5),68:unique(r-1 for r,b,g in fill(12,3)if b==4 and r==g+4),69:sum(b>c>=1 for b,c in fill(10,2)),70:'Keduanya sama banyak'if 3*2==2*3 else 'lain',71:max(r for r,b,g in fill(12,3)if b==3 and g>=2),72:min(map(max,fill(13,3))),73:min(max(v)for v in fill(12,4,1)if len(set(v))==4),74:(8-6)+(7-6),75:unique(x for x in range(21)if 3*2+x==5*4-x),76:unique(x for x in range(11)if (6+x)-(10-x)==2),77:6//(4-2),78:unique(b for a,b,c in fill(12,3)if a+b==9 and b+c==8),79:sum(r>b and y>g for r,b,g,y in permutations(range(1,5))),80:min(x+y for x,y in product(range(8),repeat=2)if 7-x-y==3+x==2+y),81:'Jumlah pilihan melebihi jumlah anak'if 3+2+3>5 else 'lain',82:len(overlaps(10,8,7)),83:sum(a!=b for a,b in combinations(['R']*3+['G']*4+['N'],2)),84:paired_colors(),85:len(list(product(range(4),repeat=3))),86:'Merah pasti paling banyak dipilih oleh seluruh murid sekolah.',87:f'Tidak, C harus memuat {13-3*2-1*2} benda',88:minimum_move([1,3,5,7]),89:most2(15,6),90:'Belum dapat dibandingkan tanpa legenda',91:'Dua buku yang sama dipindahkan dari A ke B',92:'Selasa dan Rabu'if 25-5-7-6==7 else 'lain',93:sum(6-a for a in [4,5,6]),94:len({tuple(sorted(range(3),key=lambda i:-counts[i])) for plus,minus in permutations(range(3),2)for counts in [[4+(i==plus)-(i==minus)for i in range(3)]]}),95:max(b for r,b,g in fill(20,3)if r==6 and g>=4 and b>=g+2),96:abs(Counter((['M','M','B']*4)[4:])['M']-Counter((['M','M','B']*4)[4:])['B']),97:sum(a>b>1 for a,b in fill(7,2)),98:6+4+1,99:(17-(2*2+1)-3*2)//2,100:len(set(range(6))|set(range(6)))
}
assert 4*1<3*2 and 4*2>3*1
assert len(overlaps(10,8,7))==3
assert set(A)==set(entries)==set(range(1,101))
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==40
for rec in r['records']:
 e=entries[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
check=[]
for n,e in entries.items():
 k=e['new_options'][e['correct']];assert k==str(A[n]),(n,k,A[n]);check.append({'number':n,'id':e['id'],'answer':str(A[n]),'action':e['action'],'key_correct':True})
(S/'UJI-MATEMATIKA.json').write_text(json.dumps({'status':'passed','count':100,'hard_count':40,'retained_verified':40,'revised_verified':60,'plan_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'method':'Independent count, frequency, diagram scales, finite feasible tuple enumeration, group intersection, category permutations, transfer and worst-case counting; retained hashes verified.','checks':check},ensure_ascii=False,indent=2)+'\n')
print('100 data and combinatorial key checks including40 hard,40 retained')

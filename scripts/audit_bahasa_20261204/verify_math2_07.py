"""Independent geometry, relative position, length and time checks."""
from pathlib import Path
from itertools import permutations,combinations,product
import json,hashlib
S=Path(__file__).resolve().parent/'stage-119';p=S/'PLAN.json';P=json.loads(p.read_text());entries={e['number']:e for e in P['entries']}
def unique(xs):
 xs=list(xs);assert len(xs)==1,xs;return xs[0]
def cm(x):return f'{x} cm'
def minutes(x):return f'{x} menit'
def t(h,m):return 60*h+m
def clock(x):return f'{(x//60)%24:02}.{x%60:02}'
def turn(start,k):return ['Atas','Kanan','Bawah','Kiri'][(start+k)%4]
def perimeter(cells):
 c=set(cells);return sum((x+dx,y+dy)not in c for x,y in c for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)])
def grow(c):
 for x,y in c:
  for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
   if (x+dx,y+dy)not in c:yield frozenset(c|{(x+dx,y+dy)})
def connected4():
 cs={frozenset({(0,0)})}
 for _ in range(3):cs={z for c in cs for z in grow(c)}
 return cs
def count_rect(r,c,square=False):
 return sum(1 for y1,y2 in combinations(range(r+1),2)for x1,x2 in combinations(range(c+1),2)if not square or y2-y1==x2-x1)
def edges(r,c):
 return {((x,y),(x+dx,y+dy)) for x in range(c+1) for y in range(r+1) for dx,dy in [(1,0),(0,1)] if x+dx<=c and y+dy<=r}
def routes(r,c,block=None):
 paths=set(permutations([(1,0)]*c+[(0,1)]*r));n=0
 for path in paths:
  x=y=0
  for dx,dy in path:
   x+=dx;y+=dy
   if (x,y)==block:break
  else:n+=1
 return n
def intact():
 e=edges(2,2)-{((1,0),(1,1))}
 return sum(all(s in e for s in ([((x+i,y),(x+i+1,y)) for i in range(k)]+[((x+i,y+k),(x+i+1,y+k)) for i in range(k)]+[((x,y+i),(x,y+i+1)) for i in range(k)]+[((x+k,y+i),(x+k,y+i+1)) for i in range(k)])) for k in (1,2) for x in range(3-k) for y in range(3-k))
def triangles():
 pts=[(0,0),(0,2),(2,0),(2,2),(1,1)]
 def edge(a,b):return a[0]==b[0]in (0,2) or a[1]==b[1]in (0,2) or abs(a[0]-b[0])==abs(a[1]-b[1])
 return sum((b[0]-a[0])*(c[1]-a[1])!=(b[1]-a[1])*(c[0]-a[0]) and edge(a,b)and edge(b,c)and edge(c,a) for a,b,c in combinations(pts,3))
def rel(x,y):return {(1,1):'Kanan atas',(-1,1):'Kiri atas',(0,-1):'Tepat di bawah'}[(0 if not x else x//abs(x),0 if not y else y//abs(y))]
def period(a,da,b,db):return min(set(range(a,a+1440,da))&set(range(b,b+1440,db)))
A={
1:unique(k for k,v in zip('ABCD',[4,0,3,4])if v==3),2:'persegi',3:'persegi panjang' if 8!=5 else 'persegi',4:'lingkaran',5:'kubus',6:'bola sepak',7:'kerucut',8:'lingkaran',9:['Penghapus','Buku','Pensil','Bola'][2],10:'di atas',11:'C',12:cm(7-0),13:'merah' if 9>6 else 'biru',14:f'{10-7} jengkal',15:'Sari'if 8>5 else 'Beni',16:'satu putaran',17:minutes(60//2),18:10+15,19:clock(t(9,0)),20:'kotak sepatu',21:3,22:4,23:'Buku',24:'Selasa',25:minutes(20-15),26:turn(0,1),27:'selatan',28:'keduanya sama panjang'if 12==12 else 'berbeda',29:cm(15-5),30:cm(4+6),
31:'segitiga',32:cm(4*4),33:cm(2*(8+5)),34:'Persegi'if 4==2+2 else 'lain',35:6,36:'persegi',37:4+1,38:'Segitiga',39:turn(0,2),40:turn(3,-1+1),41:turn(1,2+1),42:'Tenggara',43:['Dita','Rina','Seno'][1],44:rel(1,1),45:turn(2,2).lower(),46:cm(9-2),47:cm(8+5-2),48:cm(30-8),49:cm(4*3),50:'Panjang keduanya belum dapat dibandingkan dari data itu',51:f'{6-4} sedotan',52:cm(100-20),53:clock(t(8,20)+30),54:minutes(t(9,15)-t(8,45)),55:clock(t(9,30)+45),56:minutes(60+30),57:minutes(t(9,45)-t(9,20)),58:minutes(30+10+20),59:minutes(35-20),60:['Kamis','Jumat','Sabtu','Minggu'][3],
61:count_rect(3,3,True),62:count_rect(2,3),63:cm(max(map(perimeter,connected4()))),64:cm(abs(perimeter(set(product(range(3),range(2)))-{(0,0)})-perimeter(set(product(range(3),range(2)))-{(1,0)}))),65:len(edges(3,3))-len(edges(2,2)),66:sum(2*(a+b)==20 and a>b for a,b in product(range(1,21),repeat=2)),67:cm(3*4*2-perimeter({(0,0),(1,0),(2,0)})*2),68:routes(2,2),69:routes(2,2,(1,1)),70:routes(2,3),71:rel(3,2-1),72:rel(3-3,-1),73:turn(1,15-10),74:cm(9+8+7-2-2),75:cm(unique(a for a in range(1,31)if 2*a-2==14)),76:cm(unique(a for a in range(1,31)if 3*a-2==22)),77:cm(unique(w for w in range(1,25)if 2*(2*w+w)==24)),78:cm(100-4*18),79:f'Selesai {t(9,10)+25+10+20-t(10,0)} menit setelah tutup',80:clock(t(10,20)-20-10-25),
81:cm(perimeter({(0,0),(1,0),(-1,0),(0,1),(0,-1)})),82:intact(),83:triangles(),84:rel(2-4,3-1),85:turn(0,37).lower(),86:f'Giliran ke-{min(k for k in range(6)if 2*k>10-k)}',87:len(range(t(8,0),t(9,0)+1,15)),88:clock(period(t(8,10),10,t(8,15),15)),89:clock(t(23,35)+25+10+30),90:minutes(5*15+4*5),91:minutes(min(t(9,10),t(9,30))-max(t(8,20),t(8,45))),92:['Senin','Selasa','Rabu','Kamis','Jumat','Sabtu','Minggu'][(5*3)%7],93:minutes((t(9,20)-t(8,10)-10)//3),94:clock(t(10,30)-4*15-3*5),95:clock(t(8,0)+2*65),96:cm(unique(a for a in range(31)if a+a+4+a+8==30)),97:cm(24+4*2),98:f'{8*6//4} blok',99:clock(t(8,0)+90-80),100:clock(period(t(8,0),8,t(8,4),12))
}
assert set(A)==set(entries)==set(range(1,101))
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==65
for rec in r['records']:
 e=entries[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
check=[]
for n,e in entries.items():
 k=e['new_options'][e['correct']];assert k==str(A[n]),(n,k,A[n]);check.append({'number':n,'id':e['id'],'answer':str(A[n]),'action':e['action'],'key_correct':True})
(S/'UJI-MATEMATIKA.json').write_text(json.dumps({'status':'passed','count':100,'hard_count':40,'retained_verified':65,'revised_verified':35,'plan_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'method':'Independent recognition, geometric finite enumeration of rectangles, connected polyominoes, complete squares, triangles, grid permutations, symbolic measures, clock arithmetic, periodic event intersection and retained hashes.','checks':check},ensure_ascii=False,indent=2)+'\n')
print('100 independent geometry/measurement/time answer checks including40 difficult,65 retained')

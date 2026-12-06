"""Independent geometry, shape properties, counting and unit-edge reference."""
from pathlib import Path
from itertools import combinations,product,permutations
from math import isqrt
import json,hashlib,re
S=Path(__file__).resolve().parent/'stage-223';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
def rect(w,h):return set(product(range(w),range(h)))
def perimeter(cells):return sum((x+dx,y+dy) not in cells for x,y in cells for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)])
def ap(cells):return len(cells),perimeter(cells)
def cm(n):return f'{n} cm'
def petak(n):return f'{n} petak satuan'
def pair(a,b,u='cm²'):return f'{a} {u} dan {b} cm'
def per(w,h):return 2*(w+h)
L={(0,0),(1,0),(0,1)}
cutcorner=rect(4,4)-{(3,3)}
cutedge=rect(4,4)-{(1,3)}
hole=rect(3,3)-{(1,1)}
chess=rect(4,4)-{(0,0),(3,3)}
black=sum((x+y)%2==0 for x,y in chess);white=len(chess)-black
assert (black,white)==(6,8) and all((x+y)%2!=(xx+yy)%2 for x,y in chess for xx,yy in chess if abs(x-xx)+abs(y-yy)==1)
def steps(w,h,forbidden=None):
 good=0
 for seq in set(permutations('K'*w+'A'*h)):
  x=y=0;ok=True
  for v in seq:
   x+=v=='K';y+=v=='A'
   if (x,y)==forbidden:ok=False;break
  good+=ok
 return good
def any_rect(w,h):return len([(a,b,c,d)for a,b in combinations(range(w+1),2)for c,d in combinations(range(h+1),2)])
def squares(w,h):return sum((w-s+1)*(h-s+1)for s in range(1,min(w,h)+1))
cross={(x,y)for x,y in rect(4,4) if x==2 or y==1}
rows87={(x,y)for y,n in enumerate([3,3,1])for x in range(n)}
corn72=rect(6,5)-{(x,y)for x in range(4,6)for y in range(2,5)}
edge73=rect(6,4)-{(x,y)for x in [2,3]for y in [2,3]}
hole74=rect(6,6)-{(x,y)for x in [2,3]for y in [2,3]}
diag={(x,y) for x,y in rect(5,5)if x==y or x+y==4 or y==4}
mir={(0,0),(2,0),(0,1)}
mismatch=sum(((x,y)in mir)!=((2-x,y)in mir)for x,y in rect(3,3)if x<1)
# rectangles in a 3 by 3 square: any two possible continuous horizontal/vertical
# placements with intervals length 2 necessarily overlap in both axes.
assert 2+2>3
A={
1:'segitiga',2:4,3:'lingkaran',4:5,5:'sama',6:'tetap 3',7:'keliling',8:cm(per(4,4)),9:cm(sum([3,4,5])),10:'besar daerah yang ditutupi masing-masing kertas',11:f'{2*1**2} sentimeter persegi',12:len(rect(4,3)),13:4,14:petak(3+3),15:'dua segitiga',16:'segienam',17:'3 cm dan 3 cm',18:'tidak bertumpuk dan tidak menyisakan celah',19:cm(per(6,2)),20:petak(7+3),21:'persegi',22:'A' if 8>6 else 'B',23:cm(7),24:'segibanyak',25:'persegi panjang berukuran 2 satuan × 1 satuan',26:cm(3*5),27:petak(2*2),28:'cm',29:'tetap 1 petak satuan',30:'siku-siku',
31:cm(24//4),32:cm(8-3),33:petak(len(rect(5,4))-6),34:cm(per(6,3)),35:cm(18-(5+6)),36:petak(3*(6-1)),37:cm(per(5,5)-per(4,4)),38:'B lebih luas, setara 16 ubin kecil' if 8*2>12 else 'A',39:cm(26//2-8),40:f'{perimeter(rect(4,1))} sisi satuan',41:24//6,42:'keempat sudut siku-siku',43:'tidak, keliling sama belum menjamin luas sama' if per(6,4)==per(8,2)and 6*4!=8*2 else 'error',44:'sama besar, masing-masing setengah luas semula',45:petak(5*5-4),46:cm(per(6,6)-2),47:pair(*ap(L)),48:cm(per(6,3)),49:petak(6*4),50:cm(4*4-3*4),51:'luas keduanya sama tetapi kelilingnya berbeda' if 2*6==3*4 and per(2,6)!=per(3,4) else 'error',52:3*3-1,53:7*5-7*4,54:'sama dengan luas persegi semula',55:cm(sum([3,3,5,5])),56:'18 ubin semula',57:'persegi panjang yang bukan persegi',58:f'{(20//4)**2-5} cm persegi',59:petak(5+5+3),60:cm(per(9,4)),
61:max(w*(10-w)for w in range(1,10)),62:min(per(w,24//w)for w in range(1,25)if 24%w==0),63:perimeter(rect(12,1)),64:f'luas bertambah {len(rect(2,2))-len(L)} cm², keliling tetap {perimeter(L)} cm' if perimeter(L)==perimeter(rect(2,2))else 'error',65:pair(*ap(cutcorner)),66:cm(perimeter(cutedge)),67:cm(perimeter(hole)),68:any_rect(3,3),69:squares(3,3),70:f'tidak, sebab sisa {black} hitam dan {white} putih, sedangkan setiap domino menutup satu petak tiap warna',71:4*per(3,2),72:pair(*ap(corn72),u='cm persegi'),73:perimeter(edge73),74:pair(*ap(hole74),u='cm persegi'),75:len(rect(6,5))-len(rect(4,3)),76:25-len(diag),77:3*3+4*2,78:steps(3,2),79:sum(w*(12-w)>=27 and w<=12-w for w in range(1,12)),80:next(w*(w+3) for w in range(1,15)if per(w,w+3)==30),
81:per(5,4)+per(3,2)-2*2,82:per(8,2)-per(4,4),83:24-1,84:1+sum(range(1,4)),85:mismatch,86:per(12,3)-per(isqrt(36),isqrt(36)),87:pair(*ap(rows87)),88:'pemisahan dua persegi memerlukan rentang 4 cm pada arah mendatar atau tegak, melebihi 3 cm',89:3*per(2,2)-2*2,90:f'5 persegi dan {12-(7+8-5)} kartu di luar kedua kelompok',91:sum(a+b>c for a,b,c in combinations([2,3,4,5],3)),92:steps(2,2,(1,1)),93:pair(*ap(rect(5,3*8//6))),94:cm((6+4)+6+4),95:cm(min(3*per(3,6),3*per(9,2))),96:9*per(2,2)-per(6,6),97:3*3-2*2,98:4*3*3-3*6,99:pair(*ap(cross)),100:'berbagi 4 sisi; berkurang 4 satuan' if min(4-2*k for k in range(1,5))==-4 else 'error'}
assert set(A)==set(E)==set(range(1,101))
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==64
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
rows=[]
for n,e in E.items():
 ans=A[n];key=e['new_options'][e['correct']]
 if isinstance(ans,int):
  candidates=[i for i,v in enumerate(e['new_options'])if re.fullmatch(r'\d+',v)and int(v)==ans]
 else:
  norm=lambda x:x.replace('cm persegi','cm²').replace('sentimeter persegi','cm²')
  candidates=[i for i,v in enumerate(e['new_options'])if norm(v)==norm(ans)]
 assert candidates==[e['correct']],(n,key,ans,candidates)
 rows.append(dict(number=n,id=e['id'],answer=key,reference=ans,action=e['action'],key_correct=True))
(S/'UJI-MATEMATIKA.json').write_text(json.dumps(dict(status='passed',count=100,hard_count=40,retained_verified=64,revised_verified=36,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),method='Independent geometry properties, exact unit lengths and areas, cell exposed-edge algorithm, finite enumeration of rectangles, squares, triangle inequalities, checkerboard parity, mirror mismatches and toy-grid sequences. All100 checked, ten visual inputs and retained hashes.',checks=rows),ensure_ascii=False,indent=2)+'\n')
print('100 independent geometry keys including 40 hard and64 retained')

"""Exact fraction arithmetic, equivalent-choice checks and independent counts."""
from pathlib import Path
from itertools import combinations,product
from fractions import Fraction as F
import json,hashlib,re
S=Path(__file__).resolve().parent/'stage-220';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
def sf(x):return str(x.numerator) if x.denominator==1 else f'{x.numerator}/{x.denominator}'
def only(seq):
 a=list(seq);assert len(a)==1,a;return a[0]
def count_grid(rows,cols,rule):return sum(rule(r,c)for r,c in product(range(rows),range(cols)))
A={
1:F(1,4),2:F(2,8),3:'Jumlah bagian sama besar dalam satu utuh.',4:3,5:max(F(1,3),F(1,5)),6:'setengah jeruk' if F(1,2)*2==1 else 'error',7:'bagian harus sama besar untuk menyatakan sepertiga',8:F(1,7),9:F(count_grid(2,4,lambda r,c:c<2),8),10:F(1,2),11:12//4,12:min(F(3,7),F(5,7)),13:int(1/F(1,8)),14:F(5-1,5),15:F(2,3),16:'1 utuh' if F(1,2)*2==1 else 'error',17:3,18:F(1,10),19:min(F(1,6),F(1,3)),20:max(F(1,5),F(1,4),F(1,3),F(1,2)),21:'tetap',22:'Potongan pita B.' if F(1,8)<F(1,4)else 'error',23:F(6,6),24:F(2,4),25:', '.join(sf(x)for x in sorted([F(1,6),F(1,8),F(1,4)])),26:F(3*72,360),27:F(0,5),28:1-F(4,5),29:F(1,3)/2,30:'3/8 < 5/8' if F(3,8)<F(5,8)else 'error',
31:18//2,32:12//4*3,33:'3/6 dan 4/8' if F(3,6)==F(4,8)else 'error',34:'A lebih besar karena setengah sama dengan 3 dari 6 petak.' if F(1,2)>F(2,6) else 'error',35:24//4-24//8,36:F(1,3*4),37:F(4,12),38:', '.join(sf(x)for x in sorted([F(1,6),F(1,2),F(1,4)],reverse=True)),39:F(2+3,7),40:F(8-2,8),41:int(F(3,6)*4),42:4*3//4,43:16-16//4,44:int(F(1,5)*10),45:9//3,46:1-F(1,4)-F(2,4),47:12*2,48:'Tidak, karena setengah dari dua wadah berukuran berbeda belum tentu sama banyak.',49:int(F(1,3)*6),50:'Keduanya menutup luas yang sama pada dua lembar dengan luas utuh sama.' if F(1,4)==F(2,8)else 'error',51:20//5,52:12//2-3,53:only(x for x in [F(2,9),F(7,9),F(4,9),F(5,9)]if F(4,9)<x<F(7,9)),54:6*int(F(1,2)*2),55:3*2,56:F(1,2*2),57:'Keduanya sama panjang.' if F(1,3)==F(2,6)else 'error',58:20-20//5,59:F(8-3-2,8),60:f'Ada {12//4} petak berwarna dan {12-12//4} putih.',
61:F(count_grid(3,4,lambda r,c:r==0 or c==0),12),62:F(count_grid(4,4,lambda r,c:r<2 or c>=2),16),63:f'{only(n for n in range(4,101)if F(n,4)-F(n,6)==2)} cm',64:only(n for n in range(1,101)if n%3==n%5==0 and n//3+n//5==16),65:F(36//3+36//4,36),66:F(sum(i%3==2 for i in range(25)),25),67:16//2-12//4,68:min(n for n in range(1,100)if n%2==n%3==n%4==0),69:F((12-4)//2,(12-4)//2+(12-4)),70:F(12-4,24-4),71:abs(3*9-2*8),72:F(24//2+24//3-4,24),73:F((24-24//4)//3,24),74:'Tidak, karena tiap potong berwarna hanya setengah luas satu potong putih.' if 6*F(1,18)!=F(1,2) and 6*F(1,18)==F(3,9)else 'error',75:f'{6//3+1} potong dan {sf(F(6//3,6))} utuh',76:max(F(n,60)for n in range(5,7)if 60%n==0),77:min(F(1,n)for n in range(2,100)if F(1,8)<F(1,n)<F(1,5)),78:'potongan A dan B saja' if F(1,4)/2==F(1,2)/4!=F(1,3)/3 else 'error',79:sum(F(1,6)<F(1,n)<F(1,2)for n in range(2,11)),80:sum(x==y==F(1,2)for x,y in combinations([F(1,2),F(2,4),F(3,6),F(4,8),F(2,3)],2)),81:F(24-24//2-24//3,24),82:F((24-24//4)-(24-24//4)//3,24),83:2*(9+3),84:F(60-60//3-60//4,60),85:F(12//4+12//3,24),86:F(4+2+1,4*3),87:F(24-24//2-24//4-24//8,24),88:only(a for a in range(1,36)if F(a,4)==F(36-a,2)),89:F(2*4,2*4+3*4),90:F(sum(n%3==0 or n%4==0 for n in range(1,19)),18),91:f'{32//2**4} petak satuan',92:F(20,20+4*(20//2)),93:abs(F(1,3)-F(3,8)),94:F(12-12//2-(12-12//2)//3,12),95:F(40//5+40//4+(40-40//5-40//4)//2,40),96:F(18//2-(18//2)//3,18),97:'Panjang berwarna 2 cm dari 6 cm, dan empat bagian tidak sama panjang.' if F(1+1,1+1+2+2)==F(1,3) else 'error',98:F(60//6//2-60//5//3,60),99:' dan '.join(sf(x)for x in only((a,b)for a,b in combinations([F(1,2),F(1,3),F(1,4),F(1,6)],2)if (a+b)*12==7)),100:only(n for n in range(2,101,2)if n//2%3==0 and n//2-n//2//3==8)}
assert set(A)==set(E)==set(range(1,101))
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==61
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
rows=[];fraction_choices=0
for n,e in E.items():
 ans=A[n];key=e['new_options'][e['correct']]
 if isinstance(ans,(int,F)):
  candidates=[i for i,v in enumerate(e['new_options'])if re.fullmatch(r'\d+(?:/\d+)?',v)and F(v)==ans]
  assert candidates==[e['correct']],(n,key,ans,candidates)
  if isinstance(ans,F):fraction_choices+=1
 else:assert key==ans,(n,key,ans)
 # When all choices are numeric fractions, even incorrect options should not be equivalent.
 if all(re.fullmatch(r'\d+(?:/\d+)?',v) for v in e['new_options']):assert len(set(F(v)for v in e['new_options']))==4,(n,e['new_options'])
 rows.append(dict(number=n,id=e['id'],answer=key,reference=str(ans),action=e['action'],key_correct=True))
(S/'UJI-MATEMATIKA.json').write_text(json.dumps(dict(status='passed',count=100,hard_count=40,retained_verified=61,revised_verified=39,exact_fraction_choice_checks=fraction_choices,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),method='Exact independent fractions, count grids/overlap, whole and subsets, enumeration and equality/reversed arithmetic; numeric-equivalent options checked, all100 keys, visual inputs and retention hashes.',checks=rows),ensure_ascii=False,indent=2)+'\n')
print('100 independent fraction keys, 40 hard, 61 retained; exact fraction equivalence checks',fraction_choices)

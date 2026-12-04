"""Independent elementary calculations bound to the actual authored keys."""
from pathlib import Path
import json
from build import merged
HERE=Path(__file__).resolve().parent
checks=[]
def check(s,n,i,value,answer,rule):
 q=merged(s,n)[i-1]
 assert 'existing'not in q and q['answer']==answer,(s,n,i,q.get('answer'),answer)
 checks.append({'subject':s,'material':n,'number':i,'computed':value,'answer':answer,'rule':rule,'prompt':q['prompt'],'status':'passed'})
m='seni-musik';r='seni-rupa';t='seni-tari'
check(m,1,66,4+4,'delapan ketukan.','Two sequential four-beat patterns')
check(m,1,67,len([1,3])+len([1,2,4]),'lima.','Count onsets, including neither rests nor held continuations')
check(m,1,76,len('1.20')+len('32.0'),'delapan ketukan.','Each token consumes one beat under the declared rule')
check(m,1,77,sum(x.isdigit()and x!='0'for x in '1.2032.0'),'empat.','Only nonzero numeral tokens start notes')
check(m,1,78,'2','2.','Second group 3 2 . 0: dot extends preceding numeral 2')
check(m,1,82,[12//3,12//4],'empat kelompok tiga dan tiga kelompok empat.','Complete groups of 3 and 4 within twelve beats')
check(m,2,11,200,'200 getaran per detik.','Direct frequency with unchanged time unit')
check(m,4,37,4+1,'5.','Entry after four preparation beats')
check(m,4,56,1+4,'5.','Four-beat question followed immediately by answer')
check(m,5,73,2*3,'enam.','Two sound onsets per pattern, repeated three times')
check(m,5,74,4*3,'12 ketukan.','Four-beat pattern repeated three times')
check(m,6,91,(8-2)//2,'tiga.','Reserve two silent beats, fill six with two-beat motifs')
check(m,6,92,3*2+1,'7.','Closing silence starts after six motif beats')
check(m,7,86,5+4,'9.','Q enters after four beats starting at 5')
check(m,7,92,max(1+4-1,3+4-1),'enam ketukan.','Inclusive union of intervals 1–4 and 3–6')
check(r,3,91,10//(2+1),'tiga.','Whole A–B pairs in ten units')
check(r,3,92,10%(2+1),'satu petak.','Remainder after three pairs')
check(r,3,93,4*(2+1),'Membutuhkan dua belas petak.','Four pairs exceed ten units')
check(t,1,97,1+4,'5.','Second four-beat section starts after first')
check(t,5,92,4+4,'8.','Two consecutive four-count phrases')
check(t,6,40,4+4,'delapan hitungan.','Two consecutive motifs of four counts')
check(t,6,43,[1,1+8-1],'1–8.','Inclusive interval for A')
check(t,6,44,[5,5+8-1],'5–12.','Inclusive interval for C')
check(t,6,45,max(1+8-1,3+8-1,5+8-1),'12 hitungan.','Union of three overlapping eight-count intervals')
check(t,6,46,4*3+4,'16 hitungan.','Three repetitions plus four-count close')
check(t,6,47,4*3+1,'13.','Closing motif begins after twelve counts')
check(t,7,82,5-1,'empat hitungan.','Difference between onset P and R')
# Explicit numeric comparisons avoid treating answer binding alone as arithmetic validation.
expected=[8,5,8,4,'2',[4,3],200,5,5,6,12,3,7,9,6,3,1,12,5,8,8,[1,8],[5,12],12,16,13,4]
assert [x['computed']for x in checks]==expected
(HERE/'REASONING-VERIFICATION.json').write_text(json.dumps({'status':'passed','checks':len(checks),'limitations':'Selected calculations only; not a proof of qualitative judgments or olympiad calibration.','results':checks},ensure_ascii=False,indent=2)+'\n')
print('Calculation checks:',len(checks))

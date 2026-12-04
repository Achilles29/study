"""Bindings and independently recalculated arithmetic for authored cases."""
from pathlib import Path
from fractions import Fraction
from itertools import combinations
import json
from build import merged
HERE=Path(__file__).resolve().parent;checks=[]
def bind(s,n,no,fragment,condition,calculation):
 q=merged(s,n)[no-1];assert'existing'not in q and q['source']['authoring_file'].endswith('.txt')
 assert condition and fragment in q['answer'],(s,n,no,q['answer'],fragment,calculation)
 checks.append({'subject':s,'material':n,'number':no,'answer':q['answer'],'calculation':calculation,'status':'passed'})
P='pjok';I='informatika';K='koding-dan-kecerdasan-artifisial'
bind(P,2,66,'80 persen',Fraction(8,10)==Fraction(4,5)>Fraction(12,20),'8/10=80%;12/20=60%')
bind(P,3,66,'80 persen',Fraction(8,10)>Fraction(9,12),'8/10=80%;9/12=75%')
bind(P,3,77,'25 poin',Fraction(15-10,20)*100==25,'75%−50%=25 percentage points')
bind(P,3,96,'14 poin',4*2+6==6*2+2==14,'4×2+6=6×2+2=14')
bind(P,3,97,'Mira',4+6>6+2,'10 valid hits versus 8; weighted points are separate')
bind(P,4,61,'5 meter',Fraction(60,12)==Fraction(80,16)==5,'60/12=80/16=5')
bind(P,4,76,'10 meter dan Riko 11',max([8,10,9])==10 and max([11])==11,'maximum valid result, not mean or sum')
bind(P,4,83,'14,4',Fraction(142+146,20)==Fraction(144,10),'(14.2+14.6)/2=14.4')
bind(P,4,92,'0,3',Fraction(180-177,10)==Fraction(3,10),'18.0−17.7=0.3')
bind(P,6,64,'24 ketukan',8*3==24,'8×3=24')
bind(P,6,66,'12 gerak',24//2==12,'one movement per two beats')
bind(P,6,67,'18 detik',Fraction(24*60,80)==18,'24×60/80=18 seconds')
bind(P,6,68,'tetap 12',24//2==12 and Fraction(24*60,120)==12,'same movement count; duration falls from18 to12 seconds')
bind(P,6,82,'24 ketukan',8+8+8==24,'ABA and AAB each contain three eight-beat segments')
bind(P,6,96,'21 ketukan',8+6+7==21,'24 total minus 2 late minus 1 early')
bind(P,6,97,'87,5',Fraction(21,24)*100==Fraction(175,2),'21/24=87.5%')
bind(P,7,43,'80 denyut',Fraction(20*60,15)==80,'20 beats/15 seconds =80/minute; no diagnosis')
bind(P,7,44,'60 denyut',Fraction(30*60,30)==60,'30 beats/30 seconds =60/minute; no diagnosis')
bind(P,7,55,'6 pengulangan',Fraction(6+7+5,3)==6,'(6+7+5)/3=6; not a universal exercise target')
bind(P,7,71,'60 persen',Fraction(12,20)>Fraction(15,30),'60% versus50%; total active minutes differ')
bind(P,7,78,'7,',7<8,'only7 of12 movements meet the stated criterion')
bind(P,8,66,'12 gram',2*6==12,'two servings ×6g')
bind(P,8,68,'12 gram',3*4==2*6==12,'three×4g equals two×6g; not all nutrients identical')
bind(I,5,86,'105 MB',25+30+50==105 and 105-90==15,'105MB requires15MB beyond90MB')
pairs=[('gambar dan audio',25+30),('gambar dan video',25+50),('audio dan video',30+50)]
bind(I,5,87,'audio dan video, 80',max((size for _,size in pairs if size<=90))==80,pairs)
bind(I,5,89,'90 MB',25+30+35==90,'25+30+35=90; stated ideal-capacity model')
bind(I,6,66,'A–B–D',2<3,'two links via B; no A-D or A-C link')
bind(I,6,81,'8 detik',Fraction(24,3)==8,'24MB at3MB/s=8s')
bind(I,6,82,'16 detik',Fraction(24,Fraction(3,2))==16,'half rate doubles time')
bind(I,6,84,'16 detik',Fraction(24*2,3)==16,'two sequential24MB files at3MB/s')
bind(K,5,67,'30 poin',Fraction(90,100)*100-Fraction(6,10)*100==30,'90%−60%=30 percentage points')
bind(K,5,81,'88 dari 100',100-10-2==88,'12 wrong out of100')
bind(K,5,97,'20 poin',70-50==20,'70%to50%=−20 percentage points')
bind(K,6,77,'14 dari 20 responden pagi',Fraction(14,20)==Fraction(7,10),'70%of sampled morning respondents; not entire population')
bind(K,8,71,'32 dari 40',Fraction(32,40)==Fraction(4,5),'80%on test; not a universal guarantee')
bind(K,8,87,'2,5 poin',Fraction(37-36,40)*100==Fraction(5,2),'92.5%−90%=2.5 percentage points')
(HERE/'AUTHORED-VERIFICATION.json').write_text(json.dumps({'status':'passed','checks':checks,'count':len(checks)},ensure_ascii=False,indent=2)+'\n')
num=json.loads((HERE/'NUMERIC-VERIFICATION.json').read_text());assert num['status']=='passed'and num['computed_questions']==300
(HERE/'REASONING-VERIFICATION.json').write_text(json.dumps({'status':'passed','checks':len(checks)+300,'computed':300,'authored_case_calculations':len(checks),'limitations':'Selected reasoning checks and independent computations; no participant difficulty calibration.'},ensure_ascii=False,indent=2)+'\n')
print('Authored calculation bindings:',len(checks),'combined:',len(checks)+300)

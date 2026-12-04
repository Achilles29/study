from pathlib import Path
from itertools import permutations,combinations
from math import lcm
import json,csv
ROOT=Path(__file__).resolve().parents[2];checks=[]
def check(name,actual,expected):
 assert actual==expected,(name,actual,expected);checks.append({'case':name,'result':actual,'expected':expected,'passed':True})
check('quarter-past-four',4*60+15,255)
check('quarter-to-five',5*60-15,285)
check('talk-delay-start-finish',[9*60+15,9*60+15+60],[555,615])
check('prep-latest',10*60-20,580)
check('fast-clock-correction',10*60+20-5,615)
intervals={'A':(540,570),'B':(560,590),'C':(570,600)}
check('full-events-nonoverlap',[a+b for a,b in combinations(intervals,2)if intervals[a][1]<=intervals[b][0]or intervals[b][1]<=intervals[a][0]],['AC'])
check('trip-stages',520+10+20+5,555)
check('trip-delayed',520+10+10+20+5,565)
check('parallel-display',597+max(3,2)+1,601)
check('serial-display',597+3+2+1,603)
check('longer-title',597+max(3,4)+1,602)
check('arrival-order',[t for _,t in sorted([(470,'Ana'),(480,'Ben'),(475,'Cara')])],['Ana','Cara','Ben'])
check('bells-joint-after-start',[m for m in range(1,31)if m%6==0 and m%8==0],[24])
check('bells-joint-inclusive',[m for m in range(31)if m%6==0 and m%8==0],[0,24])
check('garden-required-route',4+2+5,11)
check('midnight-journey',(24*60+15)-(23*60+30),45)
check('fruit-card-pairs',min(4,2),2)
check('changed-food-order-cost',1*2+2*1+3,7)
check('fruit-story-orders',[''.join(p)for p in permutations('ABCD')if p.index('A')<p.index('C')and p.index('B')<p.index('C')and p.index('C')<p.index('D')],['ABCD','BACD'])
check('birds-shelf-after-move',3+1,4)
check('equal-steps-position-and-count',[2-1,2+1],[1,3])
check('presentation-prep-latest',9*60+30-5,565)
base=ROOT/'docs/kurikulum/kelas-04-sd/bank-soal/bahasa-inggris';(base/'VERIFIKASI-INDEPENDEN.json').write_text(json.dumps({'date':'2026-11-17','status':'passed','checks':checks,'limits':'Verifikasi terbatas pada hitungan/logika kasus; bukan bukti seluruh kualitas bahasa atau kecakapan lisan murid.'},ensure_ascii=False,indent=2)+'\n');print('English independent finite checks:',len(checks),'passed')

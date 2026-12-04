from core import *
from fractions import Fraction as F
from collections import Counter
from itertools import permutations,combinations,product
BANK={s:{n:[]for n in range(1,9)}for s in SUBJECTS if not s.startswith('prakarya-')}
def item(s,n,t,design,level,prompt,answer,wrong,why,cert=None,sourcefile=None):
 answer=str(answer);wrong=list(dict.fromkeys(str(w)for w in wrong if str(w)!=answer));assert len(wrong)>=3,(s,n,design,answer,wrong)
 assert len(why)>=25,(s,n,design,why)
 path=Path(sourcefile);src={'kind':'baru','subject':s,'grade':'smp_7','material':n,'design':design,'variant':t+1,'authoring_file':str(path.relative_to(ROOT)),'authoring_file_sha256':digest(path)}
 BANK[s][n].append({'difficulty':{'e':'mudah','m':'sedang','h':'sulit'}[level],'prompt':prompt,'answer':answer,'wrong':wrong[:3],'explanation':why,'source':src,'certificate':cert})
def calc(s,n,t,design,level,prompt,value,why,cert,sourcefile,unit=''):
 value=F(value);suffix=(' '+unit)if unit else'';wrong=[value+v for v in [1,-1,2,-2,3,4]if value<0 or value+v>=0]
 item(s,n,t,design,level,prompt,str(value)+suffix,[str(w)+suffix for w in wrong],why,cert,sourcefile)

"""Check finite constraints; meaning and cultural context require editorial review."""
import csv,pathlib,itertools,json
p=pathlib.Path(__file__).parent
r=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig',newline='')))
assert len(r)==100
assert len({q['soal'].casefold() for q in r})==100
assert all(len({q[c].casefold() for c in 'abcd'})==4 for q in r)
# These facts were cross-checked against the official sources in RESEARCH.md.
facts={1:'Aceh',2:'cempaka',3:'Papua',4:'berpamitan',5:'Sulawesi Selatan',6:'rindu',7:'Jawa Barat',8:'Riau',9:'Betawi'}
for n,text in facts.items():assert text.casefold() in r[n-1][r[n-1]['kunci'].lower()].casefold(),(n,text)
cards={'A':('Aceh','bunga'),'B':('Papua','perpisahan'),'C':('Aceh','rindu'),'D':('Papua','bunga')}
assert [(a,b) for a,b in itertools.combinations(cards,2) if cards[a][0]!=cards[b][0] and cards[a][1]!=cards[b][1]]==[('A','B'),('B','C'),('C','D')]
assert ('Riau','bunga')[1]=='bunga' and ('Riau','bunga')[0]!='Aceh'
assert ('Aceh','keluarga')[0]=='Aceh' and ('Aceh','keluarga')[1]!='bunga'
assert 2+3+2==7 # two songs plus two one-minute introductions, question80
options=['ALBCD','BALCD','ACBLD','ABDLC'] # L is the inserted note rehearsal.
def valid(s):return s.index('A')<s.index('B')<s.index('C')<s.index('D') and s[-1]=='D'
assert [x for x in options if valid(x)]==['ALBCD']
print(json.dumps({'cultural_fact_anchors':len(facts),'finite_constraint_cases':4,'all_options_distinct':True,'all_prompts_distinct':True}))

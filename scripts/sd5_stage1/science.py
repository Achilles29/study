from common import *
def build(n):
 m=Material('ipas',n);context=None;case=0;file=HERE/f'ipas-{n:02d}.txt'
 skills={1:'metode pengamatan dan bukti',2:'sistem organ dan kesehatan',3:'komponen dan hubungan ekosistem',4:'cahaya, bunyi, dan energi',5:'bumi, cuaca, dan perubahan lingkungan',6:'letak dan keragaman wilayah Indonesia',7:'peristiwa dan sumber sejarah Indonesia',8:'produksi, distribusi, konsumsi, dan keberlanjutan'}
 for line_number,line in enumerate(file.read_text().splitlines(),1):
  if not line.strip()or line.startswith('#'):continue
  if line.startswith('@ '):context=line[2:].replace('\\n','\n');case+=1;continue
  level,prompt,answer,b,c,d,why=line.split('|')
  m.add({'e':'mudah','m':'sedang','h':'sulit'}[level],skills[n],(context+'\n\n'if context else'')+prompt,answer,[b,c,d],why)
  m.items[-1]['source'].update(authoring_file=str(file.relative_to(ROOT)),line=line_number,case=case)
 return m
if __name__=='__main__':
 import sys
 build(int(sys.argv[1])).save()

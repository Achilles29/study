from common import *
def build(n):
 m=Material('bahasa-indonesia',n);context=None;case=0
 file=HERE/f'bahasa-{n:02d}.txt'
 for line_number,line in enumerate(file.read_text().splitlines(),1):
  if not line.strip()or line.startswith('#'):continue
  if line.startswith('@ '):context=line[2:].replace('\\n','\n');case+=1;continue
  parts=line.split('|');assert len(parts)==7,(file,line_number,len(parts))
  level,prompt,answer,b,c,d,why=parts
  m.add({'e':'mudah','m':'sedang','h':'sulit'}[level],{1:'membandingkan informasi dua teks',2:'narasi, alur, dan sudut pandang',3:'struktur dan hubungan pada teks eksplanasi',4:'menulis laporan pengamatan',5:'klaim, alasan, dan bukti dalam teks',6:'struktur dan penyampaian pidato',7:'apresiasi puisi dan prosa',8:'penyuntingan sesuai pembaca'}[n],context+'\n\n'+prompt,answer,[b,c,d],why)
  m.items[-1]['source'].update(authoring_file=str(file.relative_to(ROOT)),line=line_number,case=case)
 return m
if __name__=='__main__':
 import sys
 build(int(sys.argv[1])).save()

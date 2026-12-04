from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import requests,hashlib,json,subprocess
from bs4 import BeautifulSoup
HERE=Path(__file__).resolve().parent
assert not any((HERE.parents[1]/'docs/kurikulum/pengayaan-sd/kelas-06-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar').glob('*/import-receipt.json')), 'Published research record frozen'
sources={
'kka': 'https://kurikulum.kemendikdasmen.go.id/file/panduan/dokumen/33.%20Final%20Panduan%20Mata%20Pelajaran%20Panduan%20Mata%20Pelajaran%20Koding%20dan%20Kecerdasan%20Artifisial_12_Sep_2025_revisi%203.pdf',
'cp':'https://kurikulum.kemendikdasmen.go.id/file/1753929861_manage_file.pdf',
'scratch':'https://www.scratchfoundation.org/learn/learning-library/debugging',
'split':'https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets',
'bias':'https://developers.google.com/machine-learning/crash-course/fairness/evaluating-for-bias',
'unesco':'https://www.unesco.org/en/articles/guidance-generative-ai-education-and-research?hub=66973',
'cisa':'https://www.cisa.gov/sites/default/files/2024-09/Secure-Our-World-4-Easy-Ways-Stay-Safe-Online-Tip-Sheet.pdf',
'faq':'https://kodingka.kemendikdasmen.go.id/soal-sering-ditanya/'
}
def fetch(kv):
 k,u=kv;r=requests.get(u,timeout=60);r.raise_for_status();data=r.content;p=Path('/tmp')/f'sd6-stage9-research-{k}';is_pdf=data.startswith(b'%PDF')
 if is_pdf:
  p=p.with_suffix('.pdf');p.write_bytes(data);subprocess.run(['pdftotext','-layout',str(p),str(p.with_suffix('.txt'))],check=True,stderr=subprocess.DEVNULL);t=p.with_suffix('.txt').read_text()
 else:
  p=p.with_suffix('.html');p.write_bytes(data);s=BeautifulSoup(data,'html.parser')
  for x in s(['script','style','nav','footer','header']):x.decompose()
  main=s.find('main')or s;t=main.get_text('\n',strip=True);p.with_suffix('.txt').write_text(t)
 return k,{'url':u,'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data),'file':str(p),'format':'pdf'if is_pdf else'html'}
r=dict(ThreadPoolExecutor(max_workers=4).map(fetch,sources.items()));(HERE/'RESEARCH-NOTES.json').write_text(json.dumps({'date':'2026-11-27','downloaded_sources':r},ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:(v['format'],v['bytes'])for k,v in r.items()}))

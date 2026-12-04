"""Export explicitly authored Grade5 English; never overwrite a published package."""
from pathlib import Path
from collections import Counter
import json,sys,hashlib
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
sys.path.insert(0,str(HERE.parent/'sd5_stage1'))
from package import export,destination

def load(n):
    path=HERE/f'english-{n:02d}.txt'
    items=[];context=None;case=0
    for line_number,line in enumerate(path.read_text().splitlines(),1):
        if not line or line.startswith('#'):continue
        if line.startswith('@ '):
            context=line[2:].replace('\\n','\n');case+=1;continue
        assert context
        level,prompt,answer,*tail=line.split('|')
        assert len(tail)==4,(n,line_number)
        wrong=tail[:3];why=tail[3]
        assert len({answer,*wrong})==4
        items.append({'difficulty':{'e':'mudah','m':'sedang','h':'sulit'}[level],
            'prompt':context+'\n\n'+prompt,'answer':answer,'wrong':wrong,'explanation':why,
            'source':{'kind':'baru','subject':'bahasa-inggris','grade':'sd_5','material':n,
                'authoring_file':str(path.relative_to(ROOT)),'line':line_number,'case':case,
                'authoring_file_sha256':hashlib.sha256(path.read_bytes()).hexdigest()}})
    assert len(items)==100 and case==10
    assert Counter(q['difficulty']for q in items)=={'mudah':30,'sedang':30,'sulit':40}
    return items

def build():
    assert not any(destination('bahasa-inggris',n).joinpath('import-receipt.json').exists()for n in range(1,9)), 'Published packages frozen.'
    from english_images import decorate,make
    make()
    for n in range(1,9):
        items=load(n);decorate(n,items)
        folder=export('bahasa-inggris',n,items,[
            'Konteks dan pertanyaan baru mengikuti delapan materi kelas 5/Fase C serta semester pada rancangan tahunan.',
            'Soal sulit menggabungkan informasi, membedakan rencana/hasil, memeriksa rujukan dan revisi; kosakata tetap sederhana.',
            'Pilihan ganda tidak menggantikan praktik menyimak, berbicara, atau menulis bebas; label sulit belum dikalibrasi empiris.'])
        (folder/'AUTHORING.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n')
        review=json.loads((folder/'review.json').read_text());review['date']='2026-11-20'
        (folder/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':build()

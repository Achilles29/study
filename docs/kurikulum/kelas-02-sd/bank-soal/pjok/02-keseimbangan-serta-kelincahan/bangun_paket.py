"""Ekspor naskah yang ditulis individual; tidak membuat isi soal atau mengesahkan kurasi."""
from pathlib import Path
import sys
p=Path(__file__).resolve().parent
root=next(x for x in p.parents if(x/'scripts/bank_sd2_package.py').is_file())
sys.path.insert(0,str(root/'scripts'))
from bank_sd2_package import parse_source,export
export(p,'penjaskes',parse_source(p/'naskah.txt'))

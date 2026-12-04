"""Rebuild unpublished Grade5 stage-one packages; never overwrite published receipts."""
from common import *
BASE=ROOT/'docs/kurikulum/kelas-05-sd/bank-soal'
assert not any(BASE.glob('*/*/import-receipt.json')),'Published packages are frozen.'
from assets import make
make()
from math01 import build as m1
from math_factors import kpk,fpb
from math04 import build as m4
from math05 import build as m5
from math06 import build as m6
from math07 import build as m7
from math08 import build as m8
from language import build as language
from science import build as science
for factory in [m1,kpk,fpb,m4,m5,m6,m7,m8]:factory().save()
for n in range(1,9):language(n).save();science(n).save()

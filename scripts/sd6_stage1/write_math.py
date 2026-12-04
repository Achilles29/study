from math_author import *
import math_01_02,math_03_04,math_05_06,math_07_08
for module in[math_01_02,math_03_04,math_05_06,math_07_08]:module.cases()
write()
print('Authored',sum(len(c)for c in CASES.values()),'distinct math cases /',sum(len(c)for c in CASES.values())*5,'hard questions.')

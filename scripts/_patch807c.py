# -*- coding: utf-8 -*-
import re
f = 'gen_4832_b.py'
s = open(f, encoding='utf-8').read()
old = """  for(let k=0;k<BANDS;k++){
    const rr=(90+k*42)*(0.35+0.65*rise);"""
new = """  for(let k=BANDS-1;k>=0;k--){
    const rr=(90+k*42)*(0.35+0.65*rise);"""
assert old in s
s = s.replace(old, new, 1)
open(f, 'w', encoding='utf-8').write(s)
print('807c patched (outer->inner)')

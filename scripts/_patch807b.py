# -*- coding: utf-8 -*-
import re
f = 'gen_4832_b.py'
s = open(f, encoding='utf-8').read()
q = "'''"
# 只替换填充循环与山顶部分：从 const BANDS=11; 到 for(let i=0;i<12;i++) 之前
old_start = "  const BANDS=11;"
old_end = "  for(let i=0;i<12;i++){"
i = s.find(old_start)
j = s.find(old_end, i)
assert i > 0 and j > i, (i, j)
new = r'''  const BANDS=12;
  // 由内向外画实心山体，颜色从中心高亮到外圈深暗，层间亮度明显拉开
  for(let k=0;k<BANDS;k++){
    const rr=(90+k*42)*(0.35+0.65*rise);
    const pts=[];
    for(let i2=0;i2<=100;i2++){
      const a=i2/100*TAU;
      const wob=1+0.14*Math.sin(a*5+u*2+k*0.35)+0.09*Math.cos(a*3-u*0.8+k)+0.05*Math.sin(a*9+u);
      pts.push([cx+Math.cos(a)*rr*wob, cy+Math.sin(a)*rr*wob*0.6]);
    }
    const t=k/(BANDS-1);
    // 中心亮、外圈暗：用混色从 col 过渡到深底色
    const shade=1-t;
    polyFill(pts, mixCol('#08221a', col, 0.15+0.85*shade), fade);
    polyStroke(pts, mixCol(col,'#ffffff',0.25+0.5*shade), k%2===0?2.4:1.3, (0.45+0.45*shade)*fade);
  }
  const topR=60*(0.3+0.7*rise);
  glow(cx,cy,topR*2.6,'#ffffff',0.35*fade*rise);
  disc(cx,cy,topR*0.32,'#ffffff',0.9*fade*rise);
'''
s2 = s[:i] + new + s[j:]
open(f, 'w', encoding='utf-8').write(s2)
print('807b patched', len(s2) != len(s))

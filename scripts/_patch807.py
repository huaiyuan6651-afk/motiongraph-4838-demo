# -*- coding: utf-8 -*-
import re
f = 'gen_4832_b.py'
s = open(f, encoding='utf-8').read()
q = "'''"
new_body = "body807 = r" + q + "\n" + r'''
const D=30;
function draw(t){
  const u=clamp01(t/D);
  fill('#071410');
  const st=Math.min(3,Math.floor(u*4)),su=(u*4)%1;
  const fade=0.62+0.38*Math.min(seg(su,0,0.05),seg(1-su,0,0.05));
  const pal=['#34d399','#22d3ee','#a3e635','#fbbf24'];
  const col=pal[st];
  for(let gy=0;gy<18;gy++)for(let gx=0;gx<32;gx++){
    disc(60+gx*58,60+gy*58,1.5,'#1d4a3a',0.35*fade);
  }
  glow(W/2,H/2,620,'#0f3a2a',0.4*fade);
  const cx=W/2, cy=H/2;
  const rise=easeInOut(seg(su,0.02,0.8));
  const BANDS=11;
  for(let k=BANDS;k>=0;k--){
    const base=560-k*46;
    const rr=base*(0.35+0.65*rise);
    const pts=[];
    for(let i=0;i<=100;i++){
      const a=i/100*TAU;
      const wob=1+0.14*Math.sin(a*5+u*2+k*0.4)+0.09*Math.cos(a*3-u*0.8+k)+0.05*Math.sin(a*9+u);
      pts.push([cx+Math.cos(a)*rr*wob, cy+Math.sin(a)*rr*wob*0.6]);
    }
    const shade=k/BANDS;
    polyFill(pts, mixCol('#0a2a20', col, 0.25+0.6*shade), 0.85*fade);
    polyStroke(pts, mixCol(col,'#ffffff',0.35+0.4*shade), k%2===0?2.2:1.2, (0.5+0.4*shade)*fade);
  }
  const topR=70*(0.3+0.7*rise);
  glow(cx,cy,topR*2.4,'#ffffff',0.28*fade*rise);
  disc(cx,cy,topR*0.3,'#ffffff',0.85*fade*rise);
  for(let i=0;i<12;i++){
    const a=i/12*TAU+u*0.3, rr=(200+(i%4)*90)*rise;
    const px=cx+Math.cos(a)*rr, py=cy+Math.sin(a)*rr*0.6;
    line(px-8,py,px+8,py,'#ffffff',1.2,0.5*fade);
    line(px,py-8,px,py+8,'#ffffff',1.2,0.5*fade);
  }
  const names=['CONTOUR / FIELD','RIDGE / RISE','TERRAIN / SHIFT','SUMMIT / GLOW'];
  const ap=seg(u,0,0.04)*seg(1-u,0,0.03);
  label('TOPO · '+names[st],ap);
  txt('TOPOGRAPHY  /  CONTOUR FIELD IN FOUR ACTS',104,168,22,'#7fc8a8',ap*0.9,'left',500);
  for(let i=0;i<4;i++) disc(1840,300+i*54,i===st?8:5,i<=st?'#34d399':'#345',i<=st?0.95:0.4);
}
''' + "\n" + q
s2 = re.sub(r"body807 = r'''.*?'''", new_body, s, count=1, flags=re.S)
open(f, 'w', encoding='utf-8').write(s2)
print('807 rewritten', s != s2)

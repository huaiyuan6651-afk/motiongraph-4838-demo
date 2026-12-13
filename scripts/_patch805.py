# -*- coding: utf-8 -*-
import re
f = 'gen_4832_b.py'
s = open(f, encoding='utf-8').read()
q = "'''"
new_body = "body805 = r" + q + "\n" + r'''
const D=30;
const COL=['#7dd3fc','#a78bfa','#67e8f9','#f0abfc'];
const N=7;
function ballPos(i,u){
  const a=i/N*TAU+u*0.55*(i%2?1:-1);
  const orbit=150+rnd(i,1)*180;
  return [W/2+Math.cos(a)*orbit, H/2+Math.sin(a)*orbit*0.66];
}
function metalBall(px,py,r,col,alpha){
  // 径向渐变球：高光偏左上，边缘暗，模拟金属
  const g=x.createRadialGradient(px-r*0.35,py-r*0.4,r*0.05,px,py,r);
  g.addColorStop(0,'#ffffff');
  g.addColorStop(0.18,mixCol(col,'#ffffff',0.55));
  g.addColorStop(0.55,col);
  g.addColorStop(0.85,mixCol(col,'#0a1420',0.55));
  g.addColorStop(1,mixCol(col,'#050a12',0.85));
  x.save();x.globalAlpha=alpha;x.fillStyle=g;
  x.beginPath();x.arc(px,py,r,0,TAU);x.fill();x.restore();
  // 镜面高光条
  x.save();x.globalAlpha=alpha*0.7;x.strokeStyle='#ffffff';x.lineWidth=Math.max(1.5,r*0.06);
  x.beginPath();x.arc(px,py,r*0.78,Math.PI*1.05,Math.PI*1.55);x.stroke();x.restore();
}
function draw(t){
  const u=clamp01(t/D);
  fill('#060a12');
  const st=Math.min(3,Math.floor(u*4)),su=(u*4)%1;
  const fade=0.6+0.4*Math.min(seg(su,0,0.05),seg(1-su,0,0.05));
  const col=COL[st];
  glow(W/2,H/2,600,'#0b2336',0.35*fade);
  const pos=[];
  for(let i=0;i<N;i++) pos.push(ballPos(i,u));
  // 液态桥：相邻球之间的融合颈（随距离变化粗细）
  for(let i=0;i<N;i++){
    const a=pos[i], b=pos[(i+1)%N];
    const d=Math.hypot(a[0]-b[0],a[1]-b[1]);
    const w=clamp01(1-d/700)*70;
    if(w>3){
      const mx=(a[0]+b[0])/2,my=(a[1]+b[1])/2;
      glow(mx,my,w*2.2,col,0.28*fade);
      line(a[0],a[1],b[0],b[1],mixCol(col,'#ffffff',0.2),w*0.7,0.5*fade);
    }
  }
  // 球辉光底
  x.save();x.globalCompositeOperation='lighter';
  for(const p of pos) glow(p[0],p[1],150,col,0.18*fade);
  x.restore();
  // 金属球本体：大小随四幕脉动
  for(let i=0;i<N;i++){
    const p=pos[i];
    const r=(78+rnd(i,3)*46)*(0.85+0.15*Math.sin(su*TAU+i))*(0.7+0.3*easeOut(seg(su,0,0.25)));
    metalBall(p[0],p[1],r,col,fade);
    disc(p[0]-r*0.32,p[1]-r*0.38,r*0.13,'#ffffff',0.9*fade);
  }
  const names=['MERGE / FIELD','FUSE / SURFACE','FLOW / METAL','DRIFT / ORBS'];
  const ap=seg(u,0,0.04)*seg(1-u,0,0.03);
  label(names[st],ap);
  txt('LIQUID METAL  /  FOUR-ACT FIELD FUSION',104,168,22,'#7fc8de',ap*0.9,'left',500);
  for(let i=0;i<4;i++) disc(1840,300+i*54,i===st?8:5,i<=st?'#7dd3fc':'#345',i<=st?0.95:0.4);
}
''' + "\n" + q
s2 = re.sub(r"body805 = r'''.*?'''", new_body, s, count=1, flags=re.S)
open(f, 'w', encoding='utf-8').write(s2)
print('805 rewritten', s != s2)

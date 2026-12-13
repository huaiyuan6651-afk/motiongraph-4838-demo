# -*- coding: utf-8 -*-
"""4832 第30批 12秒组 ×4：扭索花纹 / 谐波轨迹 / 等轴测城市 / 齿轮咬合。
   号段 sample_005801-005804。均与 4794 十组题材不重复。"""
from mg_engine import build

# ===== 005801 GUILLOCHÉ 扭索防伪花纹 · 12s =====
body801 = r'''
const D=12;
const SETS=[
  {R:360,r:150,k:7,col:'#5eead4',a:.55,lw:1.8,spd:0.9},
  {R:338,r:172,k:11,col:'#a78bfa',a:.42,lw:1.4,spd:-0.6},
  {R:382,r:128,k:5,col:'#f0abfc',a:.38,lw:1.6,spd:1.25},
  {R:300,r:200,k:13,col:'#67e8f9',a:.32,lw:1.2,spd:-1.05},
];
function draw(t){
  const u=clamp01(t/D);
  fill('#07060f');
  const cx=W/2,cy=H/2;
  const sc=lerp(0.72,1,easeOut(seg(u,0,0.16)));
  glow(cx,cy,540,'#4c1d95',0.2*seg(u,0,0.3));
  x.save();x.translate(cx,cy);x.scale(sc,sc);x.rotate(u*0.25);
  for(const s of SETS){
    const phi=t*s.spd, pts=[];
    for(let i=0;i<=540;i++){
      const th=i/540*TAU;
      pts.push([Math.cos(th)*s.R+Math.cos(th*s.k+phi)*s.r,
                Math.sin(th)*s.R+Math.sin(th*s.k+phi)*s.r]);
    }
    trail(pts,s.col,s.lw,s.a);
  }
  ring(0,0,118,'#fde68a',1.6,0.45);
  for(let i=0;i<24;i++){const a=i/24*TAU+u*0.8;disc(Math.cos(a)*118,Math.sin(a)*118,2.6,'#fde68a',0.7);}
  disc(0,0,5,'#fff',0.9);
  x.restore();
  const ap=seg(u,0.28,0.55);
  label('GUILLOCHÉ',ap);
  txt('PARAMETRIC GUILLOCHE  /  FOUR ECCENTRIC OVERLAYS',104,168,22,'#7fd8c8',ap*0.9,'left',500);
  chapterLabel('GEOMETRIC / PRECISION',0,1);
}
'''
build('sample_005801','GUILLOCHÉ — Parametric Guilloche','#07060f','Four eccentric circle sets at different harmonics, counter-rotating',body801)

# ===== 005802 HARMONOGRAPH 谐波轨迹 · 12s =====
body802 = r'''

const D=12;
const SER=[
  {f:[3,5,7],amp:[300,120,58],col:'#22d3ee'},
  {f:[2,7,11],amp:[320,98,50],col:'#f472b6'},
  {f:[4,3,9],amp:[278,140,68],col:'#facc15'},
  {f:[5,4,13],amp:[250,110,44],col:'#a78bfa'},
  {f:[6,9,15],amp:[230,90,38],col:'#5eead4'},
];
function pos(s,tt){
  let px=0,py=0;
  for(let j=0;j<3;j++){
    px+=s.amp[j]*Math.sin(s.f[j]*tt*0.5+j*1.1);
    py+=s.amp[j]*Math.cos((s.f[j]+(j%2?1:-1))*tt*0.5+j*0.7);
  }
  return [W/2+px,H/2+py*0.82];
}
function draw(t){
  const u=clamp01(t/D);
  fill('#080a14');
  const cx=W/2,cy=H/2;
  glow(cx,cy,560,'#122a44',0.34*seg(u,0,0.3));
  // 极坐标参照网格
  x.save();x.globalAlpha=0.18*seg(u,0,0.25);x.strokeStyle='#2a4a68';x.lineWidth=1;
  for(const r of [140,260,380,500]){x.beginPath();x.arc(cx,cy,r,0,TAU);x.stroke();}
  for(let k=0;k<12;k++){const a=k/12*TAU;line(cx,cy,cx+Math.cos(a)*520,cy+Math.sin(a)*520,'#2a4a68',1,0.16*seg(u,0,0.25));}
  x.restore();
  const fade=seg(u,0.05,0.28);
  for(const s of SER){
    const L=880, pts=[];
    for(let i=0;i<=L;i++) pts.push(pos(s,t-(L-i)/L*4.4));
    for(let i=1;i<pts.length;i++){
      const a=fade*(i/pts.length)*0.95;
      line(pts[i-1][0],pts[i-1][1],pts[i][0],pts[i][1],s.col,3,a);
    }
    const h=pts[pts.length-1];
    glow(h[0],h[1],34,s.col,0.85*fade);
    disc(h[0],h[1],5,'#ffffff',fade);
  }
  const ap=seg(u,0.3,0.6);
  label('HARMONOGRAPH',ap);
  txt('HARMONIC TRACE  /  FIVE FREQUENCY SETS',104,168,22,'#79c8de',ap*0.9,'left',500);
  chapterLabel('HARMONIC / TRAJECTORY',0,1);
}

'''
build('sample_005802','HARMONOGRAPH — Harmonic Trace','#080a14','Five frequency sets with fading trails and glowing pen tip',body802)

# ===== 005803 ISOMETRIC 等轴测城市 · 12s =====
body803 = r'''
const D=12, N=7;
function iso(i,j,h){return [W/2+(i-j)*92, 250+(i+j)*44-h];}
function cube(i,j,h,base){
  const A=iso(i,j,0),B=iso(i+1,j,0),C=iso(i+1,j+1,0),Dp=iso(i,j+1,0);
  const aT=iso(i,j,h),bT=iso(i+1,j,h),cT=iso(i+1,j+1,h),dT=iso(i,j+1,h);
  polyFill([aT,bT,cT,dT],base,0.95);
  polyFill([Dp,C,cT,dT],mixCol(base,'#000',0.42),0.95);
  polyFill([B,C,cT,bT],mixCol(base,'#000',0.2),0.95);
  polyStroke([aT,bT,cT,dT],'#ffffff',1,0.16);
  polyStroke([aT,dT,Dp,A],'#ffffff',0.8,0.1);
  polyStroke([dT,cT,C,Dp],'#ffffff',0.8,0.1);
}
const COLS=['#4fd1c5','#7dd3fc','#c4b5fd','#f9a8d4','#fcd34d'];
function draw(t){
  const u=clamp01(t/D);
  fill('#0a0f1c');
  glow(W/2,640,600,'#12203a',0.35);
  const order=[];
  for(let i=0;i<N;i++)for(let j=0;j<N;j++)order.push([i,j]);
  order.sort((p,q)=>(p[0]+p[1])-(q[0]+q[1]));
  for(const [i,j] of order){
    const seed=rnd(i*13+j,5);
    const maxH=30+seed*230;
    const grow=seg(u,0.08,(i+j)/(2*N)*0.72+0.2);
    const h=maxH*easeOut(grow);
    if(h>4) cube(i,j,h,COLS[(i*3+j)%COLS.length]);
  }
  const sweep=seg(u,0.15,0.95);
  const sx=-300+sweep*2500;
  x.save();x.beginPath();x.moveTo(sx,120);x.lineTo(sx+160,120);x.lineTo(sx+160,960);x.lineTo(sx,960);x.closePath();
  x.fillStyle='rgba(255,255,255,0.05)';x.fill();x.restore();
  const ap=seg(u,0.35,0.65);
  label('ISOMETRIC CITY',ap);
  txt('ISOMETRIC CITY  /  BLOCKS RISE IN SEQUENCE',104,168,22,'#8ab6d8',ap*0.9,'left',500);
  chapterLabel('ISOMETRIC / STRUCTURE',0,1);
}
'''
build('sample_005803','ISOMETRIC CITY — Isometric City','#0a0f1c','Colored building blocks rising in diagonal sequence on isometric grid',body803)

# ===== 005804 CLOCKWORK 齿轮咬合 · 12s =====
body804 = r'''
const D=12;
function gear(cx,cy,R,teeth,rot,col,alpha){
  const inner=R*0.82, pts=[];
  for(let i=0;i<teeth*4;i++){
    const a=rot+i/(teeth*4)*TAU;
    const phase=i%4;
    const r=(phase===0||phase===3)?R:inner;
    pts.push([cx+Math.cos(a)*r,cy+Math.sin(a)*r]);
  }
  polyFill(pts,col,alpha);
  ring(cx,cy,R*0.52,col,3,alpha*0.5);
  ring(cx,cy,R*0.16,'#0a0d16',1,1);
  for(let i=0;i<6;i++){const a=rot+i/6*TAU;line(cx+Math.cos(a)*R*0.2,cy+Math.sin(a)*R*0.2,cx+Math.cos(a)*R*0.48,cy+Math.sin(a)*R*0.48,'#0a0d16',4,alpha*0.6);}
}
function draw(t){
  const u=clamp01(t/D);
  fill('#0b0d14');
  glow(W/2,H/2,560,'#3a2a12',0.22*seg(u,0,0.3));
  const spin=u*TAU*1.3;
  const g=[
    [700,500,230,18,spin,'#e0b64a',0.92],
    [1060,500,150,12,-spin*230/150,'#cda24a',0.88],
    [1300,340,110,9,spin*230/150*150/110,'#e6c860',0.85],
    [520,290,120,10,-spin*230/120,'#c8953a',0.82],
  ];
  for(const [cx,cy,R,n,rot,col,a] of g){
    const app=seg(u,0.04,0.25);
    x.save();x.translate(cx,cy);x.scale(app,app);x.translate(-cx,-cy);
    gear(cx,cy,R,n,rot,col,a);
    x.restore();
  }
  for(const [cx,cy] of [[700,500],[1060,500]])
    disc(cx,cy,11,'#1a1f2b',seg(u,0.2,0.4)),ring(cx,cy,11,'#e6c860',2,seg(u,0.2,0.4));
  const ap=seg(u,0.35,0.65);
  label('CLOCKWORK',ap);
  txt('CLOCKWORK  /  COUNTER-ROTATING GEARS',104,168,22,'#d8b46a',ap*0.9,'left',500);
  chapterLabel('MECHANICAL / GEARS',0,1);
}
'''
build('sample_005804','CLOCKWORK — Clockwork Gears','#0b0d14','Four meshing gears with different tooth counts, brass tone',body804)

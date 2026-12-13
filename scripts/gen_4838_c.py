# -*- coding: utf-8 -*-
"""4838 第36批 60秒组 ×3：雪花生长 / 星云粒子 / 水墨扩散。
   号段 sample_007008-007010。四幕，控制单帧计算量。"""
from mg_engine import build

# ===== 007008 SNOWFLAKE 雪花生长 · 60s =====
body708 = r'''

const D=60;
const PAL=['#bae6fd','#7dd3fc','#a5f3fc','#e0f2fe'];
function branch(x0,y0,len,ang,depth,md,u,col,alpha,thick){
  if(depth>md||len<7)return;
  const g=clamp01((u*md-depth)*1.5);
  if(g<=0)return;
  const L=len*g;
  const x1=x0+Math.cos(ang)*L,y1=y0+Math.sin(ang)*L;
  const w=Math.max(1.4,(md-depth)*thick);
  x.save();x.globalAlpha=0.95*alpha;x.strokeStyle=col;x.lineWidth=w;x.lineCap='round';x.lineJoin='round';
  x.beginPath();x.moveTo(x0,y0);x.lineTo(x1,y1);x.stroke();x.restore();
  if(depth>0&&depth<md){
    for(const s of [0.45,0.72]){
      const bx=x0+Math.cos(ang)*L*s, by=y0+Math.sin(ang)*L*s;
      for(const sg of [1,-1]){
        const ba=ang+sg*1.05;
        const bl=L*0.38*g;
        x.save();x.globalAlpha=0.85*alpha;x.strokeStyle=col;x.lineWidth=Math.max(1,w*0.6);x.lineCap='round';
        x.beginPath();x.moveTo(bx,by);x.lineTo(bx+Math.cos(ba)*bl,by+Math.sin(ba)*bl);x.stroke();x.restore();
      }
    }
  }
  const spread=0.36;
  branch(x1,y1,len*0.76,ang-spread,depth+1,md,u,col,alpha,thick);
  branch(x1,y1,len*0.76,ang+spread,depth+1,md,u,col,alpha,thick);
}
function draw(t){
  const u=clamp01(t/D);
  fill('#08121d');
  const st=Math.min(3,Math.floor(u*4)),su=(u*4)%1,col=PAL[st];
  const fade=0.6+0.4*Math.min(seg(su,0,0.06),seg(1-su,0,0.06));
  glow(W/2,H/2,640,'#12334a',0.42*fade);
  // 背景飘雪群
  for(let i=0;i<70;i++){
    const px=rnd(i,1)*W, py=rnd(i,2)*H;
    const r=1+rnd(i,3)*3;
    disc(px,py,r,'#e0f2fe',(0.25+0.4*Math.abs(Math.sin(u*TAU+i)))*fade);
  }
  const md=[3,4,5,5][st];
  const localU=su;
  const cx=W/2,cy=H/2;
  // 六角实心底衬（浅色六边形花瓣）
  const hexBase=150*(0.3+0.7*easeOut(seg(localU,0,0.5)));
  for(let k=0;k<6;k++){
    const a=k/6*TAU+u*TAU*0.02;
    x.save();x.translate(cx,cy);x.rotate(a);
    const pts=[[0,0],[hexBase,-14],[hexBase*1.5,0],[hexBase,14]];
    polyFill(pts,mixCol(col,'#0a2233',0.55),0.28*fade);
    x.restore();
  }
  for(let k=0;k<6;k++){
    const a=k/6*TAU+u*TAU*0.03;
    x.save();x.translate(cx,cy);x.rotate(a);
    branch(0,0,150,-Math.PI/2,0,md,localU,col,fade,2.6);
    x.restore();
  }
  ring(cx,cy,20,'#ffffff',2.5,0.75*fade);
  glow(cx,cy,46,'#ffffff',0.4*fade);
  const names=['SEED / HEX','ARM / GROW','BRANCH / LACE','CRYSTAL / FLAKE'];
  const ap=seg(u,0,0.04)*seg(1-u,0,0.03);
  label('SNOWFLAKE · '+names[st],ap);
  txt('SNOWFLAKE  /  HEXAGONAL CRYSTAL GROWTH',104,168,22,'#8ab8d8',ap*0.9,'left',500);
  for(let i=0;i<4;i++) disc(1840,300+i*54,i===st?8:5,i<=st?'#bae6fd':'#345',i<=st?0.95:0.4);
}

'''
build('sample_007008','SNOWFLAKE — Snowflake Growth','#060c14','Hexagonal snowflake with recursive branches, side spurs and solid core',body708)

# ===== 007009 NEBULA 星云粒子 · 60s =====
body709 = r'''
const D=60;
const PAL=[['#818cf8','#22d3ee'],['#f472b6','#a78bfa'],['#34d399','#22d3ee'],['#fbbf24','#f472b6']];
function draw(t){
  const u=clamp01(t/D);
  fill('#04060f');
  const st=Math.min(3,Math.floor(u*4)),su=(u*4)%1, pal=PAL[st];
  const fade=0.6+0.4*Math.min(seg(su,0,0.06),seg(1-su,0,0.06));
  const cx=W/2,cy=H/2;
  glow(cx,cy,640,pal[0],0.18*fade);
  x.save();x.globalCompositeOperation='lighter';
  const N=260;
  for(let i=0;i<N;i++){
    const seed=rnd(i,1)*TAU;
    const arm=i%4;
    const baseA=arm/4*TAU+u*TAU*0.15;
    const rr=60+Math.sqrt(rnd(i,2))*540;
    const spiral=baseA+rr*0.004;
    const px=cx+Math.cos(spiral+seed*0.2)*rr*(1+0.1*Math.sin(u*2+i));
    const py=cy+Math.sin(spiral+seed*0.2)*rr*0.62*(1+0.1*Math.cos(u*2+i));
    const r=1.2+rnd(i,3)*2.6;
    const col=mixCol(pal[0],pal[1],rnd(i,4));
    glow(px,py,r*8,col,0.06*fade);
    disc(px,py,r,col,0.7*fade);
  }
  x.restore();
  for(let i=0;i<40;i++){
    const px=rnd(i,7)*W,py=rnd(i,8)*H;
    const tw=0.4+0.6*Math.abs(Math.sin(u*TAU*1.5+i));
    disc(px,py,1.6,'#ffffff',0.6*tw*fade);
  }
  const names=['ARM / SPIRAL','DUST / CLOUD','CORE / GLOW','NEBULA / FIELD'];
  const ap=seg(u,0,0.04)*seg(1-u,0,0.03);
  label('NEBULA · '+names[st],ap);
  txt('NEBULA  /  FOUR-ARM SPIRAL PARTICLES',104,168,22,'#a0a0d8',ap*0.9,'left',500);
  for(let i=0;i<4;i++) disc(1840,300+i*54,i===st?8:5,i<=st?'#818cf8':'#345',i<=st?0.95:0.4);
}
'''
build('sample_007009','NEBULA — Nebula Particles','#04060f','Particles forming a four-arm spiral nebula with glow and twinkle',body709)

# ===== 007010 INK 水墨扩散 · 60s =====
body710 = r'''
const D=60;
const PAL=[['#1e3a5f','#3b82f6'],['#4c1d95','#a78bfa'],['#134e4a','#2dd4bf'],['#3f3f46','#a1a1aa']];
function draw(t){
  const u=clamp01(t/D);
  fill('#080a0c');
  const st=Math.min(3,Math.floor(u*4)),su=(u*4)%1, pal=PAL[st];
  const fade=0.6+0.4*Math.min(seg(su,0,0.06),seg(1-su,0,0.06));
  const cx=W/2,cy=H/2;
  x.save();x.globalCompositeOperation='lighter';
  // 墨滴：多层不规则扩散轮廓
  const drops=[[cx-260,cy-120,1],[cx+200,cy+80,0.8],[cx+60,cy-220,0.6]];
  for(let di=0;di<drops.length;di++){
    const [dx,dy,scale]=drops[di];
    const grow=easeOut(clamp01(su*1.1-di*0.12));
    for(let layer=5;layer>=0;layer--){
      const rr=(40+layer*36)*grow*scale;
      const pts=[];
      for(let i=0;i<=64;i++){
        const a=i/64*TAU;
        const wob=1+0.18*Math.sin(a*5+u*TAU*0.6+layer+di)+0.1*Math.cos(a*8-u*0.8);
        pts.push([dx+Math.cos(a)*rr*wob,dy+Math.sin(a)*rr*wob*0.86]);
      }
      polyFill(pts,mixCol(pal[0],pal[1],layer/6),0.1*fade);
      if(layer<2)polyStroke(pts,pal[1],1.2,0.25*fade);
    }
  }
  x.restore();
  // 墨丝
  for(let k=0;k<6;k++){
    const pts=[];
    const a=k/6*TAU+u*0.2;
    for(let i=0;i<=50;i++){
      const s=i/50;
      const rr=(30+s*420)*easeOut(clamp01(su*1.05))*seg(u,0,0.1);
      pts.push([cx+Math.cos(a+s*0.5)*rr,cy+Math.sin(a+s*0.5)*rr*0.8]);
    }
    trail(pts,pal[1],1.2,0.3*fade);
  }
  const names=['DROP / SPREAD','BLOOM / INK','VEIN / FLOW','WASH / FIELD'];
  const ap=seg(u,0,0.04)*seg(1-u,0,0.03);
  label('INK · '+names[st],ap);
  txt('INK  /  MULTI-DROP DIFFUSION',104,168,22,'#9aa8b8',ap*0.9,'left',500);
  for(let i=0;i<4;i++) disc(1840,300+i*54,i===st?8:5,i<=st?'#818cf8':'#345',i<=st?0.95:0.4);
}
'''
build('sample_007010','INK — Ink Diffusion','#080a0c','Three ink drops diffusing in layered blooms with spreading veins',body710)

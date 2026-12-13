# -*- coding: utf-8 -*-
"""4838 第36批 30秒组 ×3：生命之花 / 绸缎波浪 / 珊瑚生长。
   号段 sample_007005-007007。四幕。"""
from mg_engine import build

# ===== 007005 FLOWER OF LIFE 生命之花 · 30s =====
body705 = r'''
const D=30;
const PAL=['#5eead4','#a78bfa','#f472b6','#fbbf24'];
function draw(t){
  const u=clamp01(t/D);
  fill('#0a0810');
  const st=Math.min(3,Math.floor(u*4)),su=(u*4)%1, col=PAL[st];
  const fade=0.6+0.4*Math.min(seg(su,0,0.06),seg(1-su,0,0.06));
  const cx=W/2,cy=H/2;
  glow(cx,cy,560,col,0.14*fade);
  // 生命之花：中心+两环等距圆
  const R=150;
  const centers=[];
  centers.push([0,0]);
  for(let i=0;i<6;i++){const a=i/6*TAU;centers.push([Math.cos(a)*R,Math.sin(a)*R]);}
  for(let i=0;i<12;i++){const a=i/12*TAU;centers.push([Math.cos(a)*R*1.732,Math.sin(a)*R*1.732]);}
  const total=centers.length;
  const shown=Math.floor(easeInOut(seg(su,0.02,0.82))*total);
  for(let i=0;i<shown;i++){
    const [ox,oy]=centers[i];
    const grow=easeOut(clamp01(su*total-i));
    x.save();x.translate(cx+ox,cy+oy);x.rotate(u*0.15);
    ring(0,0,R*grow,mixCol(col,'#ffffff',i/total*0.3),1.6,0.55*fade);
    if(i%6===0)disc(0,0,4,'#fff',0.7*fade);
    x.restore();
  }
  // 中心花瓣线
  const pet=seg(su,0.55,0.95);
  for(let i=0;i<6;i++){
    const a=i/6*TAU+u*0.2;
    const pts=[];
    for(let k=0;k<=30;k++){
      const s=k/30;
      const rr=R*1.6*s*pet;
      const w=Math.sin(s*Math.PI)*70*pet;
      pts.push([cx+Math.cos(a)*rr+Math.cos(a+Math.PI/2)*w,cy+Math.sin(a)*rr+Math.sin(a+Math.PI/2)*w]);
    }
    trail(pts,col,1.4,0.5*fade);
  }
  const names=['SEED / CIRCLE','HEX / RING','PETAL / BLOOM','MANDALA / FIELD'];
  const ap=seg(u,0,0.05)*seg(1-u,0,0.03);
  label('FLOWER OF LIFE · '+names[st],ap);
  txt('FLOWER OF LIFE  /  CIRCLE MANDALA',104,168,22,'#9aa8d8',ap*0.9,'left',500);
  for(let i=0;i<4;i++) disc(1840,300+i*54,i===st?8:5,i<=st?'#a78bfa':'#345',i<=st?0.95:0.4);
}
'''
build('sample_007005','FLOWER OF LIFE — Flower of Life','#0a0810','Concentric dual-ring circle array unfolding into a flower of life',body705)

# ===== 007006 SILK 绸缎波浪 · 30s =====
body706 = r'''
const D=30;
const PAL=[['#f43f5e','#fb923c'],['#8b5cf6','#38bdf8'],['#ec4899','#fde047'],['#14b8a6','#a3e635']];
function draw(t){
  const u=clamp01(t/D);
  fill('#0b0812');
  const st=Math.min(3,Math.floor(u*4)),su=(u*4)%1, pal=PAL[st];
  const fade=0.6+0.4*Math.min(seg(su,0,0.06),seg(1-su,0,0.06));
  glow(W/2,H/2,600,pal[0],0.14*fade);
  const LAYERS=9;
  for(let L=0;L<LAYERS;L++){
    const baseY=180+L*88;
    const amp=40+L*7;
    const top=[], bot=[];
    const thick=26+L*3;
    const ph=u*TAU*0.5+L*0.5;
    for(let px=0;px<=W;px+=28){
      const y=baseY+Math.sin(px*0.004+ph)*amp+Math.sin(px*0.009-ph*1.3)*22;
      top.push([px,y]);bot.push([px,y+thick]);
    }
    const pts=top.concat(bot.reverse());
    const grd=x.createLinearGradient(0,baseY-amp,0,baseY+thick+amp);
    grd.addColorStop(0,mixCol(pal[L%2],'#ffffff',0.25));
    grd.addColorStop(1,mixCol(pal[(L+1)%2],'#000000',0.35));
    x.save();x.globalAlpha=(0.55+0.3*Math.sin(L*1.3+u*TAU*0.4))*fade;
    x.fillStyle=grd;x.beginPath();x.moveTo(pts[0][0],pts[0][1]);
    for(let i=1;i<pts.length;i++)x.lineTo(pts[i][0],pts[i][1]);
    x.closePath();x.fill();x.restore();
    trail(top,mixCol(pal[L%2],'#ffffff',0.6),1.4,0.4*fade);
  }
  const names=['DRAPE / WAVE','FOLD / SILK','FLOW / RIBBON','WAVE / LAYERS'];
  const ap=seg(u,0,0.05)*seg(1-u,0,0.03);
  label('SILK · '+names[st],ap);
  txt('SILK  /  NINE GRADIENT RIBBONS',104,168,22,'#b89ad0',ap*0.9,'left',500);
  for(let i=0;i<4;i++) disc(1840,300+i*54,i===st?8:5,i<=st?'#a78bfa':'#345',i<=st?0.95:0.4);
}
'''
build('sample_007006','SILK — Silk Waves','#0b0812','Nine gradient ribbons undulating with silk-like sheen',body706)

# ===== 007007 CORAL 珊瑚生长 · 30s =====
body707 = r'''
const D=30;
const PAL=['#fb7185','#f472b6','#fdba74','#fde68a'];
function draw(t){
  const u=clamp01(t/D);
  fill('#0a1010');
  const st=Math.min(3,Math.floor(u*4)),su=(u*4)%1, col=PAL[st];
  const fade=0.6+0.4*Math.min(seg(su,0,0.06),seg(1-su,0,0.06));
  glow(W/2,H,620,'#3a1e2a',0.35*fade);
  const grow=easeInOut(clamp01(su*0.9+0.05));
  function branch(x0,y0,len,ang,depth,seed){
    if(depth>6||len<6||grow<depth/7)return;
    const g=clamp01((grow*7-depth)*1.5);
    const L=len*g;
    const x1=x0+Math.cos(ang)*L, y1=y0+Math.sin(ang)*L;
    x.save();x.globalAlpha=0.92*fade;
    x.strokeStyle=mixCol(col,'#ffffff',depth/12);x.lineWidth=Math.max(1,(7-depth)*2.4);x.lineCap='round';
    x.beginPath();x.moveTo(x0,y0);x.lineTo(x1,y1);x.stroke();
    x.restore();
    if(g>0.85){
      disc(x1,y1,3+ (7-depth),mixCol(col,'#ffffff',0.5),0.7*fade);
    }
    const spread=0.42+0.14*Math.sin(seed+depth);
    branch(x1,y1,len*0.78,ang-spread,depth+1,seed+1);
    branch(x1,y1,len*0.78,ang+spread,depth+1,seed+2);
    if(depth<4)branch(x1,y1,len*0.7,ang+0.1*Math.sin(seed),depth+1,seed+3);
  }
  const roots=[420,760,1100,1440];
  for(let i=0;i<roots.length;i++){
    branch(roots[i],H-40,150,-Math.PI/2+ (i-1.5)*0.06,0,i*1.7);
  }
  // 漂浮微粒
  for(let i=0;i<60;i++){
    const px=rnd(i,1)*W, py=H-rnd(i,2)*H*0.8*grow;
    disc(px,py,1.5,'#fde68a',0.4*fade*(0.5+0.5*Math.sin(u*TAU+i)));
  }
  const names=['SPROUT / BRANCH','GROW / CORAL','FAN / LIMB','BLOOM / REEF'];
  const ap=seg(u,0,0.05)*seg(1-u,0,0.03);
  label('CORAL · '+names[st],ap);
  txt('CORAL  /  RECURSIVE BRANCHING',104,168,22,'#d89aa8',ap*0.9,'left',500);
  for(let i=0;i<4;i++) disc(1840,300+i*54,i===st?8:5,i<=st?'#fb7185':'#345',i<=st?0.95:0.4);
}
'''
build('sample_007007','CORAL — Coral Growth','#0a1010','Four coral plants growing via recursion, warm reef palette',body707)

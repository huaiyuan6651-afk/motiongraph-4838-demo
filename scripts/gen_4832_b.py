# -*- coding: utf-8 -*-
"""4832 第30批 30秒组 ×3：液态金属 / 万花筒 / 等高线地形。
   号段 sample_005805-005807。4幕结构，每幕动效持续演进避免定格。"""
from mg_engine import build

# ===== 005805 METABALL 液态金属 · 30s =====
body805 = r'''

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

'''
build('sample_005805','METABALL — Liquid Metal','#060a12','Seven metallic spheres with liquid bridges, four-act field fusion',body805)

# ===== 005806 KALEIDO 万花筒 · 30s =====
body806 = r'''
const D=30;
function motif(u,st,pal){
  const a=u*TAU*0.6;
  return [
    {r:120+90*Math.sin(a+st), col:pal[0], rot:a*0.5},
    {r:70+50*Math.cos(a*1.3), col:pal[1], rot:-a*0.7},
    {r:180+60*Math.sin(a*0.8+1), col:pal[2], rot:a*0.3},
  ];
}
function draw(t){
  const u=clamp01(t/D);
  fill('#0b0716');
  const st=Math.min(3,Math.floor(u*4)),su=(u*4)%1;
  const fade=0.6+0.4*Math.min(seg(su,0,0.05),seg(1-su,0,0.05));
  const pals=[['#f472b6','#a78bfa','#5eead4'],['#facc15','#fb7185','#818cf8'],['#34d399','#22d3ee','#f0abfc'],['#fbbf24','#f472b6','#67e8f9']];
  const pal=pals[st], M=motif(u,st,pal);
  glow(W/2,H/2,520,pal[0],0.18*fade);
  const N=8;
  for(let k=0;k<N;k++){
    x.save();x.translate(W/2,H/2);x.rotate(k/N*TAU+u*0.12);
    // 每瓣：三枚正多边形错位
    polyFill(ngon(M[0].r,0,M[0].r*0.62,6,M[0].rot),M[0].col,0.28*fade);
    polyStroke(ngon(M[1].r,0,M[1].r*0.7,3,M[1].rot),M[1].col,2.5,0.75*fade);
    polyFill(ngon(M[2].r,0,M[2].r*0.34,5,M[2].rot),M[2].col,0.5*fade);
    for(let q=0;q<3;q++){
      const rr=60+q*70;
      disc(rr,0,3+q,'#ffffff',0.6*fade);
    }
    x.restore();
  }
  ring(W/2,H/2,40,'#ffffff',2,0.5*fade);
  ring(W/2,H/2,M[0].r*0.5,pal[2],1.5,0.4*fade);
  const names=['BLOOM / PETALS','STAR / FACETS','WAVE / LAYERS','FLARE / PRISM'];
  const ap=seg(u,0,0.05)*seg(1-u,0,0.03);
  label('KALEIDO · '+names[st],ap);
  txt('KALEIDO  /  EIGHT-FOLD SYMMETRY',104,168,22,'#b49bd8',ap*0.9,'left',500);
  for(let i=0;i<4;i++) disc(1840,300+i*54,i===st?8:5,i<=st?'#a78bfa':'#345',i<=st?0.95:0.4);
}
'''
build('sample_005806','KALEIDO — Kaleidoscope','#0b0716','Eight-fold rotational symmetry, four acts of motifs and palettes',body806)

# ===== 005807 TOPO 等高线地形 · 30s =====
body807 = r'''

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
  const BANDS=12;
  // 由内向外画实心山体，颜色从中心高亮到外圈深暗，层间亮度明显拉开
  for(let k=BANDS-1;k>=0;k--){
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

'''
build('sample_005807','TOPO — Contour Terrain','#07110f','Twelve contour color bands building a mountain, four-act rise',body807)

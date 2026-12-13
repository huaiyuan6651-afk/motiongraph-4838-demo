# -*- coding: utf-8 -*-
"""4832 第30批 60秒组 ×3：马赛克拼花 / 晶格点阵 / 螺旋线。
   号段 sample_005808-005810。四幕，60s=1440帧，控制单帧计算量。"""
from mg_engine import build

# ===== 005808 MOSAIC 马赛克拼花 · 60s =====
body808 = r'''
const D=60, CELL=64, COLS=30, ROWS=17;
const PAL=[['#e05a5a','#f0a860','#f6d365','#7dc4a0'],
           ['#3b82f6','#60a5fa','#a78bfa','#38bdf8'],
           ['#ec4899','#a855f7','#6366f1','#f472b6'],
           ['#10b981','#34d399','#a3e635','#fbbf24']];
function draw(t){
  const u=clamp01(t/D);
  fill('#0c0b12');
  const st=Math.min(3,Math.floor(u*4)),su=(u*4)%1, pal=PAL[st];
  const fade=0.58+0.42*Math.min(seg(su,0,0.06),seg(1-su,0,0.06));
  const ox=(W-COLS*CELL)/2, oy=(H-ROWS*CELL)/2;
  const cx=W/2, cy=H/2;
  for(let r=0;r<ROWS;r++)for(let c=0;c<COLS;c++){
    const px=ox+c*CELL, py=oy+r*CELL;
    const d=Math.hypot(px+CELL/2-cx,py+CELL/2-cy);
    const wave=Math.sin(d*0.006-u*TAU*1.2 + (r+c)*0.18);
    const k=Math.floor((wave+1)/2*pal.length);
    const col=pal[Math.min(pal.length-1,Math.max(0,k))];
    // 生长：由中心向外
    const grow=seg(u,0, 0.18+d/1100);
    const s=easeOut(grow)*(CELL-6);
    if(s>2){
      const off=(CELL-s)/2;
      const mode=(r+c+st)%3;
      if(mode===0) rect(px+off,py+off,s,s,col,0.9*fade);
      else if(mode===1){x.save();x.translate(px+CELL/2,py+CELL/2);x.rotate(u*0.6+r*0.1);rect(-s/2,-s/2,s,s,col,0.88*fade);x.restore();}
      else{const pts=[];for(let i=0;i<6;i++){const a=i/6*TAU+Math.PI/6;pts.push([px+CELL/2+Math.cos(a)*s/2,py+CELL/2+Math.sin(a)*s/2]);}polyFill(pts,col,0.9*fade);}
      rect(px+off,py+off,s,s,'#ffffff',0.04*fade);
    }
  }
  const names=['TILE / WAVE','ROTATE / GRID','PRISM / CELLS','MOSAIC / FIELD'];
  const ap=seg(u,0,0.04)*seg(1-u,0,0.03);
  label('MOSAIC · '+names[st],ap);
  txt('MOSAIC  /  PARAMETRIC TILE WAVES',104,168,22,'#b8a8d8',ap*0.9,'left',500);
  for(let i=0;i<4;i++) disc(1840,300+i*54,i===st?8:5,i<=st?'#a78bfa':'#345',i<=st?0.95:0.4);
}
'''
build('sample_005808','MOSAIC — Mosaic Tiles','#0c0b12','30x17 grid tiles growing from center, four-act palette waves',body808)

# ===== 005809 LATTICE 晶格点阵 · 60s =====
body809 = r'''

const D=60;
const PAL=['#22d3ee','#818cf8','#5eead4','#f0abfc'];
function draw(t){
  const u=clamp01(t/D);
  fill('#050c16');
  const st=Math.min(3,Math.floor(u*4)),su=(u*4)%1, col=PAL[st];
  const fade=0.65+0.35*Math.min(seg(su,0,0.06),seg(1-su,0,0.06));
  glow(W/2,H/2,640,'#123049',0.5*fade);
  const GX=24,GY=15, gap=78;
  const rot=u*TAU*0.25+st*0.4;
  const pts=[];
  for(let j=0;j<GY;j++)for(let i=0;i<GX;i++){
    const x0=(i-(GX-1)/2)*gap, y0=(j-(GY-1)/2)*gap;
    const xr=x0*Math.cos(rot)-y0*Math.sin(rot);
    const yr=x0*Math.sin(rot)+y0*Math.cos(rot);
    const z=yr*0.55+Math.sin(i*0.6+j*0.4+u*TAU)*34;
    const sc=1+z/900;
    pts.push({p:[W/2+xr*sc+Math.sin(u*3+i)*8, H/2+z*0.5+Math.cos(u*2+j)*8],i:i,j:j,z:z});
  }
  // 连线提亮
  for(let j=0;j<GY;j++)for(let i=0;i<GX;i++){
    const idx=j*GX+i;
    if(i<GX-1) line(pts[idx].p[0],pts[idx].p[1],pts[idx+1].p[0],pts[idx+1].p[1],col,1.6,0.42*fade);
    if(j<GY-1) line(pts[idx].p[0],pts[idx].p[1],pts[idx+GX].p[0],pts[idx+GX].p[1],col,1.4,0.34*fade);
  }
  // 节点提亮 + 高光核心
  for(const n of pts){
    const r=3+n.z/260;
    const cc=mixCol(col,'#ffffff',0.3+Math.max(0,n.z)/700);
    glow(n.p[0],n.p[1],r*4,col,0.22*fade);
    disc(n.p[0],n.p[1],Math.max(1.8,r),cc,0.95*fade);
  }
  // 十字定位点强化层次
  for(let i=0;i<8;i++){
    const a=i/8*TAU+u*0.2, rr=260+120*Math.sin(i);
    const px=W/2+Math.cos(a)*rr, py=H/2+Math.sin(a)*rr*0.55;
    line(px-12,py,px+12,py,'#ffffff',1.6,0.55*fade);
    line(px,py-12,px,py+12,'#ffffff',1.6,0.55*fade);
  }
  const names=['GRID / ROTATE','WAVE / LATTICE','DEPTH / SHIFT','CRYSTAL / FIELD'];
  const ap=seg(u,0,0.04)*seg(1-u,0,0.03);
  label('LATTICE · '+names[st],ap);
  txt('LATTICE  /  PERSPECTIVE ROTATING GRID',104,168,22,'#7fb6d8',ap*0.9,'left',500);
  for(let i=0;i<4;i++) disc(1840,300+i*54,i===st?8:5,i<=st?'#22d3ee':'#345',i<=st?0.95:0.4);
}

'''
build('sample_005809','LATTICE — Crystal Lattice','#050912','24x15 point lattice in perspective rotation with depth scaling',body809)

# ===== 005810 SPIRO 螺旋线 · 60s =====
body810 = r'''
const D=60;
const PAL=[['#5eead4','#3b82f6'],['#f472b6','#facc15'],['#a78bfa','#22d3ee'],['#fbbf24','#ef4444']];
function spiro(t,R,r,d,phase){
  return [ (R-r)*Math.cos(t)+d*Math.cos((R-r)/r*t)+phase[0],
           (R-r)*Math.sin(t)-d*Math.sin((R-r)/r*t)+phase[1] ];
}
function draw(t){
  const u=clamp01(t/D);
  fill('#08070e');
  const st=Math.min(3,Math.floor(u*4)),su=(u*4)%1, pal=PAL[st];
  const fade=0.58+0.42*Math.min(seg(su,0,0.06),seg(1-su,0,0.06));
  glow(W/2,H/2,560,pal[0],0.16*fade);
  const params=[[220,63,120],[180,55,150],[260,71,100],[200,49,170]];
  const [R,r,d]=params[st];
  const prog=easeInOut(seg(su,0.02,0.9));
  const total=1800, drawN=Math.floor(total*Math.max(0.06,prog));
  const cx=W/2, cy=H/2;
  for(let layer=0;layer<3;layer++){
    const pts=[];
    const dphase=R*0.04*layer;
    for(let i=0;i<=drawN;i++){
      const tt=i/total*TAU*8 + u*TAU*0.5 + layer*0.3;
      const P=spiro(tt,R+dphase,r,d,[cx,cy]);
      pts.push(P);
    }
    trail(pts,mixCol(pal[layer%2],'#ffffff',layer*0.15),layer===0?2.4:1.4,(0.7-layer*0.18)*fade);
  }
  // 笔尖
  const tt=drawN/total*TAU*8+u*TAU*0.5;
  const head=spiro(tt,R,r,d,[cx,cy]);
  glow(head[0],head[1],26,pal[1],0.8*fade);disc(head[0],head[1],4,'#fff',fade);
  const names=['HYPO / CYCLOID','ROSETTE / ORBIT','WEAVE / SPIRAL','STELLAR / TRACE'];
  const ap=seg(u,0,0.04)*seg(1-u,0,0.03);
  label('SPIRO · '+names[st],ap);
  txt('SPIROGRAPH  /  HYPOCYCLOID TRACER',104,168,22,'#a8a0d0',ap*0.9,'left',500);
  for(let i=0;i<4;i++) disc(1840,300+i*54,i===st?8:5,i<=st?'#a78bfa':'#345',i<=st?0.95:0.4);
}
'''
build('sample_005810','SPIRO — Spirograph','#08070e','Hypocycloid traced in three layers with pen tail, four-act params',body810)

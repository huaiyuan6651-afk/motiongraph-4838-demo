# -*- coding: utf-8 -*-
"""4838 第36批 12秒组 ×4：参数化花瓣 / 水波焦散 / 同心涟漪 / 孢子飘散。
   号段 sample_007001-007004。"""
from mg_engine import build

# ===== 007001 PETALS 参数化花瓣 · 12s =====
body701 = r'''
const D=12;
const PAL=['#fb7185','#f472b6','#fda4af','#fecdd3'];
function petalPath(cx,cy,L,W,rot){
  const pts=[];
  for(let i=0;i<=40;i++){
    const s=i/40, a=s*TAU;
    const rr=L*Math.sin(Math.PI*s)*Math.pow(Math.sin(s*Math.PI),0.6);
    const w=Math.sin(s*Math.PI)*W;
    const px=rr*Math.cos(rot+s*0.0)+Math.cos(rot+Math.PI/2)*w*(s<0.5?1:-1);
    const py=rr*Math.sin(rot+s*0.0)+Math.sin(rot+Math.PI/2)*w*(s<0.5?1:-1);
    pts.push([cx+px,cy+py]);
  }
  return pts;
}
function draw(t){
  const u=clamp01(t/D);
  fill('#160a12');
  const cx=W/2,cy=H/2;
  glow(cx,cy,480,'#5a1e3a',0.35*seg(u,0,0.3));
  const N=12;
  const open=easeOut(seg(u,0.05,0.7));
  for(let ring=3;ring>=0;ring--){
    const baseR=40+ring*46;
    const rot=u*TAU*0.12*(ring%2?1:-1)+ring*0.5;
    for(let i=0;i<N;i++){
      const a=i/N*TAU+rot;
      const L=(70+ring*22)*open, W=(26+ring*8)*open;
      x.save();x.translate(cx,cy);x.rotate(a);x.translate(baseR,0);
      const pts=[];
      for(let k=0;k<=24;k++){
        const s=k/24;
        const w=Math.sin(s*Math.PI)*W;
        const rr=L*s;
        pts.push([rr, w*(s<0.5?1:-1)*Math.sin(s*Math.PI)]);
      }
      for(let k=24;k>=0;k--){
        const s=k/24;
        const w=Math.sin(s*Math.PI)*W;
        const rr=L*s;
        pts.push([rr, -w*(s<0.5?1:-1)*Math.sin(s*Math.PI)]);
      }
      polyFill(pts,PAL[ring%4],0.5+0.1*ring);
      polyStroke(pts,'#ffe4e6',1,0.25*seg(u,0.3,0.6));
      x.restore();
    }
  }
  disc(cx,cy,26*open,'#fecdd3',0.9);
  for(let i=0;i<18;i++){
    const a=i/18*TAU+u*0.6, r=150+40*Math.sin(u*TAU+i);
    disc(cx+Math.cos(a)*r,cy+Math.sin(a)*r,3,'#fde68a',0.7*seg(u,0.5,0.8));
  }
  const ap=seg(u,0.35,0.65);
  label('PETALS',ap);
  txt('PETALS  /  FOUR LAYERS UNFOLD',104,168,22,'#d89ab0',ap*0.9,'left',500);
  chapterLabel('ORGANIC / BLOOM',0,1);
}
'''
build('sample_007001','PETALS — Parametric Petals','#160a12','Four layers of twelve parametric petals blooming from center',body701)

# ===== 007002 CAUSTICS 水波焦散 · 12s =====
body702 = r'''
const D=12;
function draw(t){
  const u=clamp01(t/D);
  fill('#041018');
  glow(W/2,H/2,620,'#083344',0.4);
  x.save();x.globalCompositeOperation='lighter';
  // 两组扭曲网格线干涉形成焦散网
  for(let pass=0;pass<2;pass++){
    for(let k=0;k<34;k++){
      const base=k*36-100;
      const pts=[];
      for(let py=80;py<=1000;py+=18){
        const px=base+Math.sin(py*0.009+u*TAU*(pass?0.6:0.9)+k*0.4)*70
                    +Math.sin(py*0.021-u*TAU*0.5+k*0.7)*26;
        pts.push([px,py]);
      }
      const col=pass?'#22d3ee':'#5eead4';
      trail(pts,col,pass?2.2:2.6,0.16*seg(u,0,0.3));
    }
  }
  for(let k=0;k<24;k++){
    const base=k*90-100, pts=[];
    for(let px=80;px<=1840;px+=18){
      const py=base+Math.sin(px*0.008-u*TAU*0.7+k*0.35)*58+Math.cos(px*0.017+u*0.6)*20;
      pts.push([px,py]);
    }
    trail(pts,'#a5f3fc',1.8,0.13*seg(u,0,0.3));
  }
  x.restore();
  for(let i=0;i<26;i++){
    const px=rnd(i,1)*W, py=rnd(i,2)*H;
    const pulse=0.5+0.5*Math.sin(u*TAU*2+i);
    glow(px,py,40,'#67e8f9',0.1*pulse);
    disc(px,py,2,'#cffafe',0.5*pulse);
  }
  const ap=seg(u,0.35,0.65);
  label('CAUSTICS',ap);
  txt('CAUSTICS  /  INTERFERENCE LIGHT NET',104,168,22,'#79c8d8',ap*0.9,'left',500);
  chapterLabel('WATER / LIGHT',0,1);
}
'''
build('sample_007002','CAUSTICS — Water Caustics','#041018','Two sine grid sets interfering into an underwater caustic light net',body702)

# ===== 007003 RIPPLE 同心涟漪 · 12s =====
body703 = r'''
const D=12;
function draw(t){
  const u=clamp01(t/D);
  fill('#06121c');
  const c1=[680,470], c2=[1300,620];
  glow(c1[0],c1[1],420,'#0e7490',0.28);
  glow(c2[0],c2[1],420,'#4f46e5',0.24);
  x.save();x.globalCompositeOperation='lighter';
  const centers=[c1,c2];
  const cols=[['#22d3ee','#67e8f9'],['#818cf8','#c7d2fe']];
  for(let ci=0;ci<2;ci++){
    const [cx,cy]=centers[ci];
    for(let k=0;k<11;k++){
      const phase=(u*1.4+k/11)%1;
      const r=phase*560;
      const a=(1-phase)*0.55*seg(u,0,0.2);
      ring(cx,cy,r,cols[ci][k%2],2.6,a);
      ring(cx,cy,r+8,cols[ci][k%2],1,a*0.5);
    }
  }
  x.restore();
  // 交点闪光
  for(let i=0;i<10;i++){
    const a=i/10*TAU+u*0.4;
    const px=W/2+Math.cos(a)*(120+200*Math.sin(u*TAU+i));
    const py=H/2+Math.sin(a)*(90+140*Math.cos(u*TAU+i));
    glow(px,py,26,'#a5f3fc',0.25*(0.5+0.5*Math.sin(u*TAU*3+i)));
  }
  const ap=seg(u,0.35,0.65);
  label('RIPPLE',ap);
  txt('RIPPLE  /  DUAL-SOURCE CONCENTRIC WAVES',104,168,22,'#79b8d8',ap*0.9,'left',500);
  chapterLabel('WATER / INTERFERENCE',0,1);
}
'''
build('sample_007003','RIPPLE — Concentric Ripples','#06121c','Dual-source concentric ripples with cyan and indigo interference',body703)

# ===== 007004 SPORE 孢子飘散 · 12s =====
body704 = r'''

const D=12;
const PAL=['#a3e635','#4ade80','#facc15','#86efac','#bef264'];
function draw(t){
  const u=clamp01(t/D);
  fill('#0a1208');
  const cx=W/2, cy=H*0.74;
  glow(cx,cy,620,'#1e3814',0.5);
  // 上升光柱
  x.save();x.globalCompositeOperation='lighter';
  const beam=seg(u,0,0.25);
  const g=x.createLinearGradient(cx,cy,cx,60);
  g.addColorStop(0,'rgba(163,230,53,0.22)');g.addColorStop(1,'rgba(163,230,53,0)');
  x.globalAlpha=beam;x.fillStyle=g;
  x.beginPath();x.moveTo(cx-110,cy);x.lineTo(cx+110,cy);x.lineTo(cx+320,60);x.lineTo(cx-320,60);x.closePath();x.fill();
  x.restore();
  const core=easeOut(seg(u,0,0.18));
  glow(cx,cy,200,'#4ade80',0.4*core);
  disc(cx,cy,40*core,'#a3e635',0.9*core);
  ring(cx,cy,62*core,'#bef264',2,0.6*core);
  // 孢子群（360枚，带涡旋轨迹）
  for(let i=0;i<360;i++){
    const seed=rnd(i,7);
    const delay=seed*0.45;
    const life=clamp01((u-delay)/0.5);
    if(life<=0)continue;
    const a=rnd(i,1)*TAU;
    const spd=0.5+rnd(i,2)*1.3;
    const rise=life*spd;
    const swirl=Math.sin(rise*3+i)*70*life;
    const px=cx+Math.cos(a)*rise*440 + swirl;
    const py=cy-rise*600 + Math.sin(u*2+i*0.5)*30;
    if(py<-60||py>H+60)continue;
    const r=(2.2+rnd(i,3)*4.5)*(1-life*0.45);
    const col=PAL[i%5];
    glow(px,py,r*7,col,0.3*(1-life));
    disc(px,py,r,col,0.9*(1-life*0.5));
  }
  const ap=seg(u,0.3,0.6);
  label('SPORE',ap);
  txt('SPORE  /  RISING VORTEX DISPERSION',104,168,22,'#9ab87a',ap*0.9,'left',500);
  chapterLabel('ORGANIC / DISPERSE',0,1);
}

'''
build('sample_007004','SPORE — Spore Dispersion','#0a1208','Mother body releasing spores rising in a warm green-yellow vortex',body704)

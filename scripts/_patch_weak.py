# -*- coding: utf-8 -*-
"""修复三审指出的弱组：005802/007004/005809 元素密度与对比不足。"""
import re

def patch_file(fname, varname, new_body):
    s = open(fname, encoding='utf-8').read()
    q = "'''"
    nb = varname + " = r" + q + "\n" + new_body + "\n" + q
    s2 = re.sub(re.escape(varname) + r" = r'''.*?'''", nb, s, count=1, flags=re.S)
    assert s2 != s, 'no change ' + varname
    open(fname, 'w', encoding='utf-8').write(s2)
    print('patched', varname)

# ===== 005802 HARMONOGRAPH：5组轨迹 + 极坐标网格 + 更亮 =====
b802 = r'''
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
patch_file('gen_4832_a.py', 'body802', b802)

# ===== 007004 SPORE：孢子数量翻倍 + 上升光柱 + 涡旋轨迹 =====
b704 = r'''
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
patch_file('gen_4838_a.py', 'body704', b704)

# ===== 005809 LATTICE：提亮节点 + 高光线框 + 背景辉光 =====
b809 = r'''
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
patch_file('gen_4832_c.py', 'body809', b809)
print('all weak-group patches applied')

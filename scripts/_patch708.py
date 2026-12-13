# -*- coding: utf-8 -*-
import re
f = 'gen_4838_c.py'
s = open(f, encoding='utf-8').read()
q = "'''"
new_body = "body708 = r" + q + "\n" + r'''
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
''' + "\n" + q
s2 = re.sub(r"body708 = r'''.*?'''", new_body, s, count=1, flags=re.S)
open(f, 'w', encoding='utf-8').write(s2)
print('708 rewritten', s != s2)

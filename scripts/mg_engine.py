# -*- coding: utf-8 -*-
"""共享绘图引擎：在 4794 原语基础上扩展多边形/混色/正多边形，供两批新 idea 复用。"""
import os, re
ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = open(os.path.join(ROOT, '_engine_source.py'), encoding='utf-8').read()
BASE_ENGINE = re.search(r"ENGINE = r'''(.*?)'''", SRC, re.S).group(1)
HEAD = re.search(r"HEAD = '''(.*?)'''", SRC, re.S).group(1).replace(' 确定性逐帧，', ' / deterministic frame seek, ')

EXTRA = r'''
function hx(h){h=h.replace('#','');if(h.length===3)h=h.split('').map(c=>c+c).join('');return [parseInt(h.slice(0,2),16),parseInt(h.slice(2,4),16),parseInt(h.slice(4,6),16)];}
function mixCol(a,b,t){const A=hx(a),B=hx(b);return 'rgb('+Math.round(lerp(A[0],B[0],t))+','+Math.round(lerp(A[1],B[1],t))+','+Math.round(lerp(A[2],B[2],t))+')';}
function polyFill(pts,col,a){if(pts.length<3)return;x.save();x.globalAlpha=a===undefined?1:a;x.fillStyle=col;x.beginPath();x.moveTo(pts[0][0],pts[0][1]);for(let i=1;i<pts.length;i++)x.lineTo(pts[i][0],pts[i][1]);x.closePath();x.fill();x.restore();}
function polyStroke(pts,col,w,a){if(pts.length<2)return;x.save();x.globalAlpha=a===undefined?1:a;x.strokeStyle=col;x.lineWidth=w||2;x.lineJoin='round';x.beginPath();x.moveTo(pts[0][0],pts[0][1]);for(let i=1;i<pts.length;i++)x.lineTo(pts[i][0],pts[i][1]);x.closePath();x.stroke();x.restore();}
function ngon(cx,cy,r,n,rot){const p=[];for(let i=0;i<n;i++){const a=(rot||0)+i/n*TAU;p.push([cx+Math.cos(a)*r,cy+Math.sin(a)*r]);}return p;}
function smoothNoise(x0,y0){let v=Math.sin(x0*1.7+y0*2.3)*0.5+Math.sin(x0*3.1-y0*1.3)*0.3+Math.sin(x0*0.7+y0*4.1)*0.2;return v;}
function label(title,alpha){txt(title,100,110,50,'#eaf4ff',alpha,'left',900);}
'''

ENGINE = BASE_ENGINE + EXTRA
OUTROOT = os.path.dirname(ROOT)  # mg_demo_new/

def build(sid, title, bg, desc, body):
    html = HEAD.format(title=title, bg=bg, sid=sid, desc=desc) + ENGINE + '\n' + body + '\nwindow.seekTo=draw;draw(0);\n</script></body></html>\n'
    d = os.path.join(OUTROOT, sid, 'project')
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, 'index.html')
    open(p, 'w', encoding='utf-8').write(html)
    print('BUILT', sid, len(html), 'chars')

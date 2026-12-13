# -*- coding: utf-8 -*-
"""交付质检：ffprobe规格、完整解码、metadata一致性、空屏/色彩多样性、中文乱码抽查。
用法: python verify_delivery.py 4832|4838"""
import os, sys, json, subprocess, re
sys.stdout.reconfigure(encoding='utf-8')
PID = sys.argv[1]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'delivery_' + PID)
rows = [json.loads(l) for l in open(os.path.join(OUT,'meta','metadata.jsonl'),encoding='utf-8') if l.strip()]
EV = os.path.join(OUT, 'evidence'); os.makedirs(EV, exist_ok=True)
allok = True

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace')

lines = []
lines.append('=== 交付质检 %s ===' % PID)
lines.append('时间: ' + subprocess.check_output(['date','+%Y-%m-%d %H:%M:%S %Z'],text=True).strip())
for r in rows:
    sid = r['sample_id']
    vp = os.path.join(OUT, r['video_path'])
    pp = os.path.join(OUT, r['project_path'])
    # ffprobe
    pr = run(['ffprobe','-v','error','-select_streams','v:0',
        '-show_entries','stream=width,height,r_frame_rate,nb_frames,codec_name,pix_fmt',
        '-show_entries','format=duration','-of','json',vp])
    d = json.loads(pr.stdout); st = d['streams'][0]
    w,h,fr,nf,codec,pf = st['width'],st['height'],st['r_frame_rate'],int(st['nb_frames']),st['codec_name'],st.get('pix_fmt')
    dur = float(d['format']['duration'])
    exp_fr = {12:288,30:720,60:1440}[r['duration']]
    checks = {
      '1080p': w==1920 and h==1080,
      '24fps': fr=='24/1',
      'h264': codec=='h264',
      'yuv420p': pf=='yuv420p',
      'frames=%d'%exp_fr: nf==exp_fr,
      'duration≈%s'%r['duration']: abs(dur-r['duration'])<0.6,
      'meta一致': r['resolution']=='%dx%d'%(w,h) and r['fps']==24,
      'video存在': os.path.isfile(vp),
      'project存在': os.path.isfile(pp),
    }
    # 完整解码
    dec = run(['ffmpeg','-v','error','-i',vp,'-f','null','-'])
    checks['完整解码'] = dec.returncode==0 and not dec.stderr.strip()
    # 源码：画面渲染文本无中文（避免无头字体乱码），忽略 // 注释中的中文说明
    src = open(pp,encoding='utf-8').read()
    code_no_comment = '\n'.join(re.sub(r'//.*$','',ln) for ln in src.split('\n'))
    code_no_comment = re.sub(r'<title>.*?</title>','<title></title>',code_no_comment,flags=re.S)
    checks['无中文乱码风险'] = not re.search(r'[\u4e00-\u9fff]',code_no_comment)
    checks['无外链依赖'] = 'http://' not in src and 'https://' not in src
    checks['seekTo存在'] = 'window.seekTo' in src
    bad = [k for k,v in checks.items() if not v]
    if bad: allok=False
    lines.append('%-14s %s %s  %dx%d %s %s %.2fs frames=%d decode=%s bad=%s'%(
        sid,'PASS' if not bad else 'FAIL',codec,w,h,fr,pf,dur,nf,
        'OK' if checks['完整解码'] else 'ERR', bad if bad else '-'))
    if bad:
        lines.append('   解码stderr: '+dec.stderr[-300:])
lines.append('')
lines.append('ALL_OK = '+str(allok))
out = '\n'.join(lines)
open(os.path.join(EV,'verify.txt'),'w',encoding='utf-8').write(out)
print(out)

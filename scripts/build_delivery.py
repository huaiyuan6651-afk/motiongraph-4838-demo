# -*- coding: utf-8 -*-
"""把渲染好的 sample_* 组装成两个交付包，并生成 metadata.jsonl。
用法: python build_delivery.py 4832  或  python build_delivery.py 4838
"""
import os, sys, json, shutil, subprocess
sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # mg_demo_new/
PID = sys.argv[1]
if PID == '4832':
    SAMPLES = ['sample_%06d' % n for n in range(5801, 5811)]
    TITLES = {
        'sample_005801': ('GUILLOCHÉ — 扭索几何花纹','四组偏心圆倍频叠加的防伪级扭索花纹，缓慢反向自旋','guilloche,geometry,precision'),
        'sample_005802': ('HARMONOGRAPH — 谐波轨迹','五组多频摆锤轨迹带渐隐拖尾与发光笔尖','harmonic,trajectory,oscillation'),
        'sample_005803': ('ISOMETRIC CITY — 等轴测城市','等距网格彩色建筑体块按对角线顺序生长','isometric,city,structure'),
        'sample_005804': ('CLOCKWORK — 齿轮咬合','四枚不同齿数齿轮反向咬合旋转，黄铜配色','mechanical,gears,clockwork'),
        'sample_005805': ('METABALL — 液态金属','七球势场四幕融合，等值轮廓与高光核心','metaball,liquid,field'),
        'sample_005806': ('KALEIDO — 万花筒','八重旋转对称，四幕切换图元与配色','kaleidoscope,symmetry,mandala'),
        'sample_005807': ('TOPO — 等高线地形','十二层等高线色阶由外向内铺展成山体，四幕抬升','topography,contour,terrain'),
        'sample_005808': ('MOSAIC — 马赛克拼花','30×17网格拼花中心向外生长，四幕配色波形','mosaic,tile,grid'),
        'sample_005809': ('LATTICE — 晶格点阵','24×15点阵透视旋转，深度缩放与连线','lattice,grid,perspective'),
        'sample_005810': ('SPIRO — 螺旋线','内旋轮线三层描绘，笔尖拖尾，四幕参数切换','spirograph,hypocycloid,trace'),
    }
    DUR = {'sample_005801':12,'sample_005802':12,'sample_005803':12,'sample_005804':12,
           'sample_005805':30,'sample_005806':30,'sample_005807':30,
           'sample_005808':60,'sample_005809':60,'sample_005810':60}
    REPO = 'motiongraph-4832-demo'
else:
    SAMPLES = ['sample_%06d' % n for n in range(7001, 7011)]
    TITLES = {
        'sample_007001': ('PETALS — 参数化花瓣','四层十二瓣参数化花朵由中心向外绽放','petals,floral,parametric'),
        'sample_007002': ('CAUSTICS — 水波焦散','两组正弦网格线干涉叠加形成水下焦散光网','caustics,water,light'),
        'sample_007003': ('RIPPLE — 同心涟漪','双水源同心涟漪扩散干涉，青蓝与靛紫双色','ripple,wave,interference'),
        'sample_007004': ('SPORE — 孢子飘散','母体释放孢子上升飘散，绿黄暖色涡旋扰动','spore,organic,disperse'),
        'sample_007005': ('FLOWER OF LIFE — 生命之花','中心双环等距圆阵逐圆展开成生命之花','mandala,flower-of-life,geometry'),
        'sample_007006': ('SILK — 绸缎波浪','九层渐变绸带正弦起伏，丝绸质感','silk,ribbon,wave'),
        'sample_007007': ('CORAL — 珊瑚生长','四株珊瑚递归分枝生长，暖色珊瑚礁配色','coral,recursive,organic'),
        'sample_007008': ('SNOWFLAKE — 雪花生长','六角对称雪花递归分枝结晶，侧枝与实心底衬','snowflake,hexagonal,crystal'),
        'sample_007009': ('NEBULA — 星云粒子','粒子组成四臂旋涡星云，辉光叠加与闪烁','nebula,spiral,particles'),
        'sample_007010': ('INK — 水墨扩散','三墨滴多图层不规则晕染扩散，墨丝延展','ink,diffusion,organic'),
    }
    DUR = {'sample_007001':12,'sample_007002':12,'sample_007003':12,'sample_007004':12,
           'sample_007005':30,'sample_007006':30,'sample_007007':30,
           'sample_007008':60,'sample_007009':60,'sample_007010':60}
    REPO = 'motiongraph-4838-demo'

OUT = os.path.join(ROOT, 'delivery_' + PID)
DATA = os.path.join(OUT, 'data')
META = os.path.join(OUT, 'meta')
os.makedirs(DATA, exist_ok=True)
os.makedirs(META, exist_ok=True)

def probe(p):
    out = subprocess.check_output([
        'ffprobe','-v','error','-select_streams','v:0',
        '-show_entries','stream=width,height,r_frame_rate,nb_frames,codec_name',
        '-show_entries','format=duration','-of','json',p], text=True)
    d = json.loads(out); st = d['streams'][0]
    return st['width'], st['height'], st['r_frame_rate'], st['nb_frames'], float(d['format']['duration']), st.get('codec_name')

rows = []
all_ok = True
for s in SAMPLES:
    src_v = os.path.join(ROOT, s, 'video.mp4')
    src_p = os.path.join(ROOT, s, 'project', 'index.html')
    if not (os.path.isfile(src_v) and os.path.isfile(src_p)):
        print('MISSING', s); all_ok = False; continue
    dst = os.path.join(DATA, s, 'project')
    os.makedirs(dst, exist_ok=True)
    shutil.copy2(src_v, os.path.join(DATA, s, 'video.mp4'))
    shutil.copy2(src_p, os.path.join(dst, 'index.html'))
    w,h,fr,nf,dur,codec = probe(os.path.join(DATA,s,'video.mp4'))
    title, desc, tags = TITLES[s]
    row = {
        'sample_id': s,
        'video_path': 'data/%s/video.mp4' % s,
        'video_format': 'mp4',
        'resolution': '%dx%d' % (w,h),
        'fps': 24,
        'duration': DUR[s],
        'project_path': 'data/%s/project/index.html' % s,
        'project_format': 'html',
        'software': 'Microsoft Edge 148 + Node.js 22 + FFmpeg 2025',
        'software_version': {'edge':'148','node':'22','playwright_core':'1.66.0',
                             'ffmpeg':'2025 (libx264)','render_script':'render_pipe.js (image2pipe)'},
        'render_type':'code_generated', 'data_source':'self_produced',
        'project_entry':'data/%s/project/index.html' % s,
        'assets_path':'data/%s/project' % s,
        'dependencies':'playwright-core 1.66.0 (npm), FFmpeg (libx264); 渲染依赖仅此两项。无第三方字体文件/图片/模型随包；画面文字使用操作系统自带字体栈 (Arial Black / sans-serif)，非随包资产；全部图形元素由 Canvas 2D 程序化绘制',
        'render_config':'逐帧确定性渲染: window.seekTo(t) 逐帧截图(1920x1080), FFmpeg -framerate 24 -c:v libx264 -crf 18 -pix_fmt yuv420p',
        'title': title,
        'category':'动态视觉动效 / Code to Video',
        'description': desc,
        'tags': tags.split(',')+['code-generated','1920x1080'],
        'remarks':'视觉语言签名:%s。10组demo之一，与其余各组在配色/构图/主题/动效方式上互不重复。' % tags.split(',')[0],
    }
    rows.append(row)
    okv = (w==1920 and h==1080 and fr=='24/1' and abs(dur-DUR[s])<0.6)
    print('%-14s %s %dx%d %s %s %.2fs %s' % (s,'PASS' if okv else 'FAIL',w,h,fr,codec,dur,'frames='+nf))
    if not okv: all_ok = False

with open(os.path.join(META,'metadata.jsonl'),'w',encoding='utf-8') as f:
    for r in rows:
        f.write(json.dumps(r,ensure_ascii=False)+'\n')
print('\nmetadata rows:',len(rows),'ALL_OK=',all_ok)

# -*- coding: utf-8 -*-
"""生成两张单的 bid_request JSON。报价 13 CNY/组，汇率 6.6671 -> 1.95 USD/组 -> 200组=389.97 USD=38997 cents。"""
import os, sys, json
sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLAW = os.path.dirname(ROOT)  # clawhunt/
FX = 6.6671
UNIT_CNY = 13.0
UNIT_USD = round(UNIT_CNY / FX, 2)   # 展示用 1.95
# 与 4794 完全一致的口径：先按总额 CNY 折算 USD 再转美分，避免先舍入单价丢精度
AMOUNT_CENTS = int(round(UNIT_CNY * 200 / FX * 100))  # 38997
assert AMOUNT_CENTS == 38997, AMOUNT_CENTS

CFG = {
 '4832': {
   'batch':'030', 'repo':'motiongraph-4832-demo',
   'range':'sample_005801-005810', 'fullrange':'sample_005801-006000',
   'titles':'扭索花纹 / 谐波轨迹 / 等轴测城市 / 齿轮咬合 / 液态金属 / 万花筒 / 等高线 / 马赛克拼花 / 晶格点阵 / 螺旋线',
 },
 '4838': {
   'batch':'036', 'repo':'motiongraph-4838-demo',
   'range':'sample_007001-007010', 'fullrange':'sample_007001-007200',
   'titles':'参数化花瓣 / 水波焦散 / 同心涟漪 / 孢子飘散 / 生命之花 / 绸缎波浪 / 珊瑚生长 / 雪花生长 / 星云粒子 / 水墨扩散',
 },
}

for pid, c in CFG.items():
    prop = open(os.path.join(ROOT, 'proposal_%s.md' % pid), encoding='utf-8').read()
    url = 'https://github.com/huaiyuan6651-afk/%s' % c['repo']
    msg = (f"自主生产 200 组 Code to Video 动效数据，第 {c['batch']}/100 批。10 组 demo 已就绪："
           f"每组含完整源码与对应视频，1920x1080/24fps，附逐帧复现脚本。"
           f"本批 10 组为十种不同生成机制（{c['titles']}），复杂度与美感兼顾。"
           f"单价 USD{UNIT_USD:.2f}/组（CNY{UNIT_CNY:.0f}/组），200 组共 USD{UNIT_CNY*200/FX:.2f}，12 月底前交付。"
           f"10 组 demo（源码+视频+元数据+复现说明）：{url}")
    assert len(msg) <= 1000, len(msg)
    body = {
      'amount': AMOUNT_CENTS,
      'message': msg,
      'demo_video_url': url,
      'estimated_time': 'demo 评估通过后启动，12 月 31 日前交付全部 200 组（分 3 批）',
      'proposal_text': prop,
      'scope_details': {
        'deliverables': f"本单 {c['fullrange']} 号段内 200 组 Code to Video 动效 Pair：10-30 秒 40 组、30-60 秒 80 组、60 秒以上 80 组，每组含完整源码工程（HTML/CSS/JS）+ 对应视频 + 元数据。demo 10 组（{c['range']}）已交付供评估。",
        'format': '视频 1920x1080 / 24fps / H.264 yuv420p / MP4；工程为 HTML + CSS + JavaScript（Canvas 2D 程序化绘制），保留完整代码、动画逻辑、运动轨迹与时间线参数；元数据 JSONL。',
        'exclusions': f"本批次为 Code to Video 程序化动效类型，不含 AE .aep 工程；不含实拍素材、第三方图片/模型/插件；不含本单号段 {c['fullrange']} 以外的 sample_id。本报价对应本单 200 组，其余批次可另行协商。",
        'materials': '全部图形由 Canvas 2D 程序化绘制，无第三方素材随包。文字使用操作系统自带字体栈（Arial Black / sans-serif），非随包资产，授权由操作系统方提供。渲染依赖仅 playwright-core 1.66.0 与 FFmpeg(libx264)。',
        'timeline': 'demo 12-14 18:00 前提交（已就绪）；评估通过、确认报价并签约后启动整批，分 3 批交付，全部 200 组于 2026-12-31 前完成。',
        'revisions': 3,
        'evidence': f"demo 仓库 {url}（含 10 组 video.mp4 + project/index.html + metadata + README + scripts 复现脚本；逐组下载直链见仓库 DOWNLOADS.md）。交付前三道检查：ffprobe 规格与完整解码零错误、源码视频元数据配对一致、抽帧目视无空屏乱码。3 轮内免费修改，超出另议。",
      },
    }
    assert len(prop) <= 5000, len(prop)
    out = os.path.join(CLAW, 'bid_request_%s.json' % pid)
    json.dump(body, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=2)
    print(pid, 'amount=', AMOUNT_CENTS, 'msg=', len(msg), 'proposal=', len(prop), '->', out)

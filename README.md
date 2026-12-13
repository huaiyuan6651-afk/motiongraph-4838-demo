# Motion Graph 视觉动效数据 · Code to Video 第 036/100 批 · 10 组 demo

本项目为 ClawHunt 任务书要求的程序化动效（Code to Video）样例交付，共 10 组完整 Pair，
每组 = 源代码工程（HTML/CSS/JavaScript，Canvas 2D 程序化绘制）+ 对应渲染视频。

## 目录结构

```
motiongraph-4838-demo/
├── data/
│   ├── sample_007001/{video.mp4, project/index.html}
│   └── ... (共 10 组)
├── meta/metadata.jsonl        逐组元数据（规格/路径/依赖/授权）
├── scripts/                   完整生成器与渲染脚本（可复现）
├── README.md
└── DOWNLOADS.md               逐组文件下载直链
```

## 规格

- 视频：1920x1080 / 24fps / H.264 (libx264) / yuv420p / MP4
- 时长：12s x 4 组、30s x 3 组、60s x 3 组
- 工程：HTML + CSS + JavaScript，Canvas 2D 程序化绘制，每组暴露 `window.seekTo(t)` 供逐帧确定性定位

## 复现方法

依赖仅两项：`playwright-core 1.66.0`（npm）与 `FFmpeg`（libx264）。
在有 Edge 浏览器的环境，于本目录执行：

```bash
npm install playwright-core@1.66.0
node scripts/render_pipe.js 4838 <sample_id> <seconds> 24
```

`render_pipe.js` 通过 `window.seekTo(t)` 逐帧截图，经 image2pipe 直接送入 ffmpeg 编码，
同一命令可复现与主视频一致的画面。

注：`render_pipe.js` 中的 `executablePath` 默认为 Windows 下 Edge 的安装路径；
在非 Windows 环境复现时，将该值改为本机 Chromium/Edge 路径即可，其余逻辑不变。

## 数据来源与授权

全部内容为交付方定制自主生产（self_produced），非历史存量、非第三方采购。
交付方对包内全部内容拥有完整权利，具备交付及 AI 模型训练使用授权。
图形元素全部由代码生成；画面文字使用操作系统自带字体栈（Arial Black / sans-serif），
非随包资产。无第三方图片、模型、插件或受限素材随包。

## 软件版本

Microsoft Edge 148 / Node.js 22 / playwright-core 1.66.0 / FFmpeg 2025 (libx264)。
详见 meta/metadata.jsonl 各组 software_version 字段。

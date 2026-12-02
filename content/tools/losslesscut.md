---
title: LosslessCut 免费下载与使用教程：开源无损视频极速剪切合并神器（1秒导出不掉画质）
slug: losslesscut
cn_name: LosslessCut
repo: mifi/lossless-cut
repo_url: https://github.com/mifi/lossless-cut
release_url: https://github.com/mifi/lossless-cut/releases
category: media
tags:
  - LosslessCut
  - 无损视频剪辑
  - 视频极速分割
  - 开源剪辑工具
summary: LosslessCut 是 GitHub 30,000+ Star 的跨平台开源无损视频剪辑神器，基于 FFmpeg 实现毫秒级剪裁与合并，无需重新渲染编码，几个 G 的 4K 视频也能几秒无损导出。
stars: 31000
license: GPL-2.0
latest_version: v3.64.0
platforms:
  - Windows
  - macOS
  - Linux
faq:
  - q: 为什么 LosslessCut 导出视频比剪映/PR 快几十倍？
    a: 因为它直接调用 FFmpeg 对原始视频流进行无损切分拷贝，跳过了耗时的“重新解码再编码”过程，所以不仅极快，而且 100% 保留原始画质。
  - q: 它支持哪些视频和音频格式？
    a: 支持 MP4、MOV、MKV、WebM、TS、MP3、M4A、WAV 等 FFmpeg 兼容的绝大多数主流格式，还能一键提取音轨或更换封装格式。
  - q: 它适合做复杂的加特效、加花字剪辑吗？
    a: 不适合。LosslessCut 专精于“快速去头去尾、切分片段、无损合并、提取音频/字幕”，建议先用它把素材粗剪瘦身，再进 PR/剪映精修。
published_at: '2026-12-02'
updated_at: '2026-12-02'
---

## 几 GB 的录屏或航拍素材，只剪掉头尾却要渲染半小时？

用剪映、Premiere 给一段 2 小时的会议录屏或 4K 航拍视频去掉开头废片，重新导出动辄耗时十几分钟，而且二次压缩还会造成画质损失。**LosslessCut** 就是专门解决这一痛点的开源“手术刀”——**不重新编码、原画质秒级切分与合并**。

## 核心亮点与高频场景

1. **真正无损 + 秒级导出**：切分一段 4GB 的 4K 视频往往只需 2~5 秒，导出文件码率与原片完全一致。
2. **多段批量保留或剔除**：一次在时间轴上标记多个片段，可以选择“仅导出选中段”或“删掉广告段后把剩余部分无缝拼成一条完整视频”。
3. **无损合并与音轨提取**：把多个同规格分段录屏无损合并；或者一键把视频里的原声 MP3/AAC 音轨、内置字幕无损抽离出来。
4. **完全免费无水印**：GitHub 开源项目，无会员限制、无导出分辨率限制、无任何片尾水印。

## 三步快速上手

1. **解压启动**：下载对应系统版本（Windows 推荐绿色 `.7z`/`.zip`，Mac 下载 `.dmg`），打开后默认自动切换简体中文界面。
2. **拖入视频定剪切点**：把视频直接拖进窗口，按键盘 `I` 键标记起点、`O` 键标记终点（可按 `+` 添加多个保留片段）。
3. **点击右下角“导出”**：确认输出目录，点击导出即可在几秒内生成无损成品视频。

> **小技巧**：为了保证切点处不出现短暂黑屏，LosslessCut 默认会自动吸附到最近的关键帧（Keyframe），这是无损剪辑的正常特性，日常去头去尾和粗剪完全够用。

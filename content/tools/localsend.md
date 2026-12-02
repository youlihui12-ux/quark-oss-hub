---
title: LocalSend 免费下载与使用教程：Windows/Mac/手机局域网免流量高速互传（开源版隔空投送）
slug: localsend
cn_name: LocalSend
repo: localsend/localsend
repo_url: https://github.com/localsend/localsend
release_url: https://github.com/localsend/localsend/releases
category: efficiency
tags:
  - LocalSend
  - 局域网文件传输
  - 跨平台隔空投送
  - 开源免费
summary: LocalSend 是一款 GitHub 50,000+ Star 的开源免费跨平台局域网传输神器，支持 Windows、macOS、Linux、Android 和 iOS 免登录、不限速、离线加密互传文件与文本。
stars: 58000
license: MIT
latest_version: v1.17.0
platforms:
  - Windows
  - macOS
  - Android
  - iOS
  - Linux
faq:
  - q: LocalSend 传文件需要联网或登录账号吗？
    a: 完全不需要。只要两台设备连在同一个 Wi-Fi（或手机热点）下即可直接点对点传输，不经过任何第三方云服务器。
  - q: LocalSend 传输速度慢吗？有文件大小限制吗？
    a: 速度完全取决于你的路由器局域网带宽，5G Wi-Fi 下通常可达 30~80 MB/s，且没有单个文件大小限制。
  - q: Windows 和 iPhone 之间能直接用 LocalSend 互传吗？
    a: 可以。iPhone 在 App Store 免费搜索安装 LocalSend，电脑端安装本文提供的 Windows/Mac 版本，打开即自动发现设备。
published_at: '2026-12-02'
updated_at: '2026-12-02'
---

## 为什么大家都在换用 LocalSend？

日常在手机和电脑之间传一张原图、一段几百兆的视频，很多人还在用微信文件传输助手——不仅画质会被压缩，超过大小限制直接发不出去，传完还要等云端下载。苹果虽然有 AirDrop（隔空投送），但一旦跨到 Windows 或安卓手机就彻底失效。

**LocalSend** 就是目前全网口碑最好的**全平台开源版 AirDrop**：完全免费、没有任何广告、不需要注册登录、不需要数据线，只要设备处于同一局域网，点击发送就能跑满局域网带宽。

## 核心亮点与实用场景

1. **真正全平台打通**：原生覆盖 Windows、macOS、Linux、Android 和 iOS，彻底解决“iPhone 传 Windows”“安卓传 Mac”的历史难题。
2. **全程本地加密，不经过外网**：所有文件通过 HTTPS 在局域网内点对点直传，传输私人照片或公司文档更安心，断网环境连热点照样能传。
3. **不止传文件，还能传剪贴板与文件夹**：临时在手机上复制了一段长链接或验证码，打开 LocalSend 选择“文本”，一秒就能送到电脑剪贴板。
4. **支持免安装便携版**：在公司或网吧临时电脑上，直接解压便携版运行即可，用完即走不留垃圾。

## 对比同类工具的优势

| 维度 | LocalSend | 微信文件传输助手 | 苹果 AirDrop |
| :--- | :--- | :--- | :--- |
| 跨平台支持 | 全平台（Win/Mac/安卓/iOS） | 全平台 | 仅苹果生态 |
| 原图/大文件 | 原画质无压缩、不限大小 | 有大小限制且易压缩 | 无压缩 |
| 传输速度 | 跑满局域网带宽（几十 MB/s） | 受外网服务器限速 | 极快 |
| 费用与广告 | MIT 开源、永久免费无广 | 免费 | 仅限苹果设备 |

## 安装包选择与快速上手步骤

1. **选择对应版本**：
   - **Windows 用户**：推荐 `LocalSend-x.x.x-windows-x86-64.exe`（安装版）或 `.zip`（免安装绿色版）。
   - **Mac 用户**：直接下载 `.dmg` 镜像拖入应用程序文件夹即可。
   - **手机端**：安卓直接安装 `.apk`，iPhone 前往 App Store 搜索 `LocalSend` 免费获取。
2. **首次使用避坑**：Windows 首次启动若弹出“防火墙阻止某些功能”，请务必勾选**专用网络**并点击**允许访问**，否则其他设备可能搜不到你的电脑。
3. **开始传输**：两台设备同时打开 LocalSend，在发送页勾选文件或文件夹，点击自动出现的对方设备昵称即可秒传。

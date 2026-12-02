---
title: RustDesk 开源免费远程桌面下载与教程：告别限速与弹窗（ToDesk/向日葵平替）
slug: rustdesk
cn_name: RustDesk
repo: rustdesk/rustdesk
repo_url: https://github.com/rustdesk/rustdesk
release_url: https://github.com/rustdesk/rustdesk/releases
category: system
tags:
  - RustDesk
  - 开源远程桌面
  - ToDesk平替
  - 免费远程控制
summary: RustDesk 是 GitHub 80,000+ Star 的开源免费远程桌面软件，支持 Windows、macOS、Linux、Android 和 iOS 跨平台远控，不限速无广告，更支持 5 分钟自建私有中继服务器。
stars: 85000
license: AGPL-3.0
latest_version: v1.3.8
platforms:
  - Windows
  - macOS
  - Linux
  - Android
  - iOS
faq:
  - q: RustDesk 不自己买服务器能直接免费用吗？
    a: 可以直接使用官方免费公共中继服务器；如果追求高峰期超低延迟与 4K 高清流畅度，也可以用一台便宜的入门云服务器自建中继。
  - q: RustDesk 安全吗？会不会泄露电脑隐私？
    a: RustDesk 源代码完全开源，支持端到端加密，并可自定义固定访问密码或一次性随机密码，比闭源商业远控更透明可控。
  - q: 手机可以远程控制家里的 Windows 电脑吗？
    a: 支持。手机端安装 RustDesk App，输入电脑端显示的 ID 与密码即可远程操控、传文件或查看屏幕。
published_at: '2026-12-02'
updated_at: '2026-12-02'
---

## 为什么越来越多人从商业远控迁移到 RustDesk？

近两年主流商业远程桌面软件的免费版限制越来越多：画质锁死、连接次数受限、甚至频繁弹窗提示开会员。如果你只是想在家远程操作公司电脑，或者帮父母远程处理电脑问题，**RustDesk** 是目前综合体验最强的开源替代品。

## 核心优势与亮点

1. **开源免费、零广告干扰**：使用 Rust 语言编写，客户端体积小、启动快、内存占用低，打开界面干干净净。
2. **全平台互联互通**：Windows、macOS、Linux、Android、iOS 之间任意互控，内置文件传输通道与剪贴板同步。
3. **支持自建私有服务器（进阶神器）**：如果你手头有一台几十元/年的轻量云主机，用 Docker 两条命令就能部署专属中继服务器，独享带宽、延迟极低，彻底告别商业远控限速。
4. **免安装绿色运行**：临时帮朋友修电脑时，对方甚至不需要安装软件，直接双击运行就能提供 ID 让你接入。

## 快速上手步骤

1. **下载对应端安装包**：从文末下载 Windows（`.exe`）、macOS（`.dmg`）或 Android（`.apk`）官方原版安装包。
2. **安装与设置权限**：
   - 如果需要长期无人值守远控（比如在家连公司电脑），建议点击客户端内的“安装”按钮将其注册为系统服务，并设置**固定安全密码**。
   - macOS 用户首次被控时，按界面提示在“系统设置 → 隐私与安全性”中开启屏幕录制和辅助功能权限。
3. **发起连接**：在主控端输入被控端的 9 位数字 ID 和密码，即可建立端到端加密远控连接。

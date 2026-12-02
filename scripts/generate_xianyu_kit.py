"""Generate the competitor-calibrated Xianyu launch kit (data/xianyu_kit/index.html & README.md)."""

from __future__ import annotations

import html
import json
from pathlib import Path

from common import DATA_DIR

XY_DIR = DATA_DIR / "xianyu_kit"

LISTINGS = [
    {
        "sku": "XY-OSS-01",
        "cover": "xy-01-ai-suite.png",
        "benchmark": "对标闲鱼同类爆款：888 ~ 1,406 人想要",
        "price_plan": "统一标价 ¥0.10（极致引流冲量；或设直接买 ¥1.00 + 2人小刀价 ¥0.10 防风控）",
        "title": "【2026整理】AI大模型本地部署全家桶 Ollama Cherry Studio离线指南",
        "desc": """【开源 · 合法 · 零二次收费】2026 本地开源 AI 工具部署合集整理！

包含内容：
✅ Cherry Studio 多模型桌面客户端整理与中文配置指南
✅ Ollama 本地离线运行大模型选包与新手避坑教程
✅ 附赠 04-AI与极客分类持续更新合集目录
✅ 支持 Windows / macOS，告别海外直连下载超时

【发货方式】
拍下后通过夸克 / UC 双高速通道在线交付，无需加好友，省心省力！

【说明】
标价仅为版本筛选、国内高速镜像整理与中文教程编写的时间服务费，所涉软件均为 GitHub 公开合法开源软件，遵循开源协议。数字整理内容拍下交付后不支持无理由退货，介意慎拍。""",
        "delivery_msg": """感谢拍下！为您整理好的【04-AI与极客开源部署合集】双高速镜像如下（任选一个保存即可，免提取码）：

夸克通道：https://pan.quark.cn/s/780eb2ede540
UC 通道：https://drive.uc.cn/s/44f224b8c7924?public=1

完整中文图文安装与避坑教程可收藏查看：https://youlihui12-ux.github.io/quark-oss-hub/collections/ai-local-suite/
（建议用手机夸克或 UC App 直接转存，大文件下载不限速！）""",
    },
    {
        "sku": "XY-OSS-02",
        "cover": "xy-02-comfyui.png",
        "benchmark": "对标闲鱼同类爆款：752 ~ 1,659 人想要",
        "price_plan": "统一标价 ¥0.10（极致引流冲量；或设直接买 ¥1.00 + 2人小刀价 ¥0.10 防风控）",
        "title": "【2026最新】ComfyUI开源AI绘画部署整理指南+Upscayl无损放大",
        "desc": """【开源 · 合法 · 持续更新】2026 开源 AI 绘图与画质修复效率整理合集！

包含内容：
✅ ComfyUI 开源节点式 AI 绘画官方原版指引与中文部署避坑笔记
✅ Upscayl 离线开源 AI 图片无损放大（老照片高清修复神器）
✅ 同步附赠本地 AI 客户端与精选开源效率清单
✅ 支持 Win / Mac，无流氓捆绑与隐藏会员扣费

【发货方式】
夸克 + UC 双高速通道在线交付，无需加好友，拍下即发！

【说明】
标价仅为信息搜集整理与国内高速镜像便捷服务费，软件本身遵循 GitHub 开源协议。""",
        "delivery_msg": """感谢拍下！为您整理好的【ComfyUI + AI 绘图修复合集】双高速通道如下（永久免密，任选其一转存）：

AI部署合集（夸克）：https://pan.quark.cn/s/780eb2ede540
AI部署合集（UC）：https://drive.uc.cn/s/44f224b8c7924?public=1
影音修复合集（夸克）：https://pan.quark.cn/s/48099ddab9f5

配套图文避坑教程：https://youlihui12-ux.github.io/quark-oss-hub/collections/ai-local-suite/""",
    },
    {
        "sku": "XY-OSS-03",
        "cover": "xy-03-umi-ocr.png",
        "benchmark": "对标闲鱼同类爆款：121 人想要（垂直刚需极高转化）",
        "price_plan": "统一标价 ¥0.10（极致引流冲量；或设直接买 ¥1.00 + 2人小刀价 ¥0.10 防风控）",
        "title": "Umi-OCR离线免费文字识别工具整理包 截图批量转字扫描PDF提取",
        "desc": """【开源免费 · 离线无次数限制】学生党与职场人必备 Umi-OCR 整理合集！

核心亮点：
✅ 100% 本地离线识别，合同与论文不上传云端，更安全
✅ 截图 OCR、批量图片转文字、忽略水印与页眉页脚区域
✅ 扫描版 PDF 批量转可自由复制检索的双层 PDF
✅ 附 Paddle / Rapid 引擎选包避坑指南（仅限 Windows / Linux）
✅ 额外附赠影音图像分类开源效率神器整理目录

【发货方式】
夸克 + UC 双高速通道在线秒发，无需加好友，拍前请确认使用电脑系统。

【说明】
标价仅为收集整理与教程服务费，不代表开源软件本身价值，遵循开源协议。""",
        "delivery_msg": """感谢拍下！【Umi-OCR + 影音图像开源合集】双高速镜像如下（免提取码，手机 App 转存更流畅）：

夸克通道：https://pan.quark.cn/s/48099ddab9f5
UC 通道：https://drive.uc.cn/s/abf08031eeb64?public=1

Umi-OCR 详细选包与防报错图文教程：https://youlihui12-ux.github.io/quark-oss-hub/tools/umi-ocr/""",
    },
    {
        "sku": "XY-OSS-04",
        "cover": "xy-04-oss-pack.png",
        "benchmark": "高转化装机总包（撬动 30% 夸克 / 35% UC 会员分成）",
        "price_plan": "统一标价 ¥0.10（极致引流冲量；或设直接买 ¥1.00 + 2人小刀价 ¥0.10 防风控）",
        "title": "2026新电脑装机必备 14款无广告开源效率神器总整理 Win Mac通用",
        "desc": """【开源 · 合法 · 告别弹窗会员】2026 电脑装机必备 14 款 GitHub 高星开源神器总合集！

一站配齐四大刚需分类：
✅ 效率办公：LocalSend 跨平台互传、思源笔记、ONLYOFFICE、Flow Launcher
✅ 影音图像：Umi-OCR 离线识字、LosslessCut 无损剪辑、OBS 录屏、HandBrake、Upscayl
✅ 系统装机：RustDesk 开源远控、Motrix 高速下载、PeaZip 无广解压、EarTrumpet
✅ 本地 AI：Cherry Studio 多模型桌面端与部署清单

【发货方式】
夸克 + UC 全站总合集双通道在线交付，持续同步更新，无需加好友直接拍！

【说明】
标价仅为全站整理与图文选包教程服务费，所含软件均为公开合法开源项目。""",
        "delivery_msg": """感谢拍下！【2026 全站 14 款开源装机神器总合集】双高速镜像如下（永久免密，任选一个转存即可）：

夸克全站总包：https://pan.quark.cn/s/2df4abd6a190
UC 全站总包：https://drive.uc.cn/s/2f393a8822224?public=1

全站 14 款软件中文图文教程与索引：https://youlihui12-ux.github.io/quark-oss-hub/""",
    },
]


def build_xianyu_kit() -> Path:
    XY_DIR.mkdir(parents=True, exist_ok=True)
    cards = []
    md_lines = [
        "# 闲鱼高转化爆款上架包（基于 goofish.com 头部竞品拆解定制）",
        "",
        "## 核心打法（照搬 1600+ 想要头部大卖实测公式）",
        "1. **黄金定价（全部 ¥0.10 引流）**：全部统一按 **¥0.10** 上架冲量吃后端夸克/UC 拉新（若闲鱼提示直接标 ¥0.10 异常低价，就设成你刚看到的头部同行同款：`直接买 ¥1.00 + 2人小刀价 ¥0.10`，搜索卡片照样显示 ¥0.10！）。",
        "2. **三图防打假组合**：",
        "   - 图 1：下方生成的 `1080×1080` 高点击率主图 PNG；",
        "   - 图 2：截一张你夸克/UC 网盘里 `开源神器库合集` 文件夹列表截图（极大提升真实感）；",
        "   - 图 3：直接传同目录生成的 `xy-notice-slide3.png`（拍前须知 · 开源合规声明图）。",
        "3. **防聊天风控**：尽量通过**闲鱼自动发货工具（如鱼小铺/阿奇索）**或拍下后发交付消息；遇到极个别白嫖申请仅退款，**直接爽快同意保店铺权重**（对方转存夸克/UC 带来的 ¥10~¥14 拉新远高于商品价）。",
        "4. **上新节奏**：每天上架 **2~4 个品**，上架完后记得顺手把发货页/链接留存截图作任推邦推广凭证。",
        "",
    ]

    for item in LISTINGS:
        title_j = html.escape(json.dumps(item["title"], ensure_ascii=False))
        desc_j = html.escape(json.dumps(item["desc"], ensure_ascii=False))
        deliv_j = html.escape(json.dumps(item["delivery_msg"], ensure_ascii=False))
        md_lines.extend(
            [
                f"---",
                f"## {item['sku']} · {item['title']}",
                f"- **竞品参考**：{item['benchmark']}",
                f"- **定价策略**：{item['price_plan']}",
                f"- **主图文件**：`data/xianyu_kit/{item['cover']}` + 通用图 3 `data/xianyu_kit/xy-notice-slide3.png`",
                "",
                "**商品描述**：",
                "```text",
                item["desc"],
                "```",
                "",
                "**拍下自动发货 / 交付话术**：",
                "```text",
                item["delivery_msg"],
                "```",
                "",
            ]
        )

        cards.append(
            f"""
            <div class="card">
              <img class="cover" src="{item['cover']}" alt="{html.escape(item['title'])}" />
              <div class="body">
                <div class="badges">
                  <span class="sku">{item['sku']}</span>
                  <span class="bench">{html.escape(item['benchmark'])}</span>
                </div>
                <h2>{html.escape(item['title'])}</h2>
                <p class="price">{html.escape(item['price_plan'])}</p>
                <div class="btns">
                  <button class="b1" data-v="{title_j}" onclick="cp(this, '商品标题已复制')">1. 复制标题</button>
                  <button class="b2" data-v="{desc_j}" onclick="cp(this, '合规商品描述已复制')">2. 复制描述</button>
                  <button class="b3" data-v="{deliv_j}" onclick="cp(this, '夸克+UC双盘交付话术已复制')">3. 复制发货话术</button>
                </div>
              </div>
            </div>
            """
        )

    (XY_DIR / "README.md").write_text("\n".join(md_lines), encoding="utf-8")

    page = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>闲鱼爆款上架工作台 · 夸克+UC双网盘矩阵</title>
  <style>
    body {{ margin: 0; font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Microsoft YaHei", sans-serif; background: #f1f5f9; color: #0f172a; padding: 24px; }}
    .wrap {{ max-width: 1220px; margin: 0 auto; }}
    .top {{ background: #fff; border: 1px solid #e2e8f0; border-radius: 16px; padding: 20px 24px; margin-bottom: 22px; }}
    .top h1 {{ margin: 0 0 8px; font-size: 1.4rem; }}
    .top p {{ margin: 4px 0; color: #475569; font-size: 0.92rem; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 20px; }}
    .card {{ background: #fff; border: 1px solid #e2e8f0; border-radius: 16px; overflow: hidden; box-shadow: 0 4px 14px rgba(15,23,42,.06); display: flex; flex-direction: column; }}
    .cover {{ width: 100%; aspect-ratio: 1 / 1; object-fit: cover; display: block; }}
    .body {{ padding: 14px 16px; display: flex; flex-direction: column; gap: 8px; flex: 1; }}
    .badges {{ display: flex; flex-wrap: wrap; gap: 6px; }}
    .sku {{ font-size: 0.72rem; font-weight: 700; color: #fff; background: #0f172a; padding: 2px 8px; border-radius: 6px; }}
    .bench {{ font-size: 0.72rem; font-weight: 700; color: #b45309; background: #fef3c7; padding: 2px 8px; border-radius: 6px; }}
    .body h2 {{ margin: 0; font-size: 0.96rem; line-height: 1.45; }}
    .price {{ margin: 0; font-size: 0.82rem; font-weight: 700; color: #dc2626; }}
    .btns {{ margin-top: auto; display: flex; flex-direction: column; gap: 7px; padding-top: 8px; }}
    button {{ border: none; border-radius: 8px; padding: 9px 10px; font-size: 0.84rem; font-weight: 600; cursor: pointer; color: #fff; }}
    .b1 {{ background: #2563eb; }}
    .b2 {{ background: #0f766e; }}
    .b3 {{ background: #0f172a; }}
    .notice-box {{ margin-top: 22px; background: #fff; border: 1px solid #e2e8f0; border-radius: 16px; padding: 18px 22px; display: flex; align-items: center; gap: 20px; flex-wrap: wrap; }}
    .notice-box img {{ width: 220px; border-radius: 12px; border: 1px solid #cbd5e1; }}
    .toast {{ position: fixed; bottom: 24px; left: 50%; transform: translateX(-50%); background: #0f172a; color: #fff; padding: 10px 18px; border-radius: 999px; opacity: 0; transition: opacity .2s; pointer-events: none; }}
    .toast.show {{ opacity: 1; }}
  </style>
</head>
<body>
  <div class="wrap">
    <div class="top">
      <h1>闲鱼高转化爆款上架工作台（已对标 goofish.com 1600+ 想要头部公式）</h1>
      <p>💡 <strong>统一定价（全部 ¥0.10）</strong>：全部按 <strong>¥0.10</strong> 上架冲单吃后端夸克/UC拉新（如果闲鱼限制直接标 0.1，就按头部同款设「直接买 ¥1.00 + 2人小刀价 ¥0.10」，列表页同样显示 ¥0.10！）。</p>
      <p>⚠️ <strong>防封底线</strong>：不在商品页和聊天提微信/QQ；拍下直接发下方「夸克 + UC 双通道交付话术」或对接闲鱼合规自动发货。</p>
    </div>
    <div class="grid">{''.join(cards)}</div>
    <div class="notice-box">
      <img src="xy-notice-slide3.png" alt="拍前须知开源合规声明图" />
      <div>
        <h3>通用图 3：拍前须知 & 合法开源声明图（防职业打假 + 防纠纷）</h3>
        <p style="color:#475569;font-size:0.9rem;">文件位置：<code>data/xianyu_kit/xy-notice-slide3.png</code>，上架这 4 个商品时统一传作第 3 张展示图，照搬闲鱼 4 万单大卖的合规打法。</p>
      </div>
    </div>
  </div>
  <div id="toast" class="toast"></div>
  <script>
    async function cp(btn, msg) {{
      await navigator.clipboard.writeText(JSON.parse(btn.getAttribute('data-v')));
      const t = document.getElementById('toast');
      t.textContent = msg; t.classList.add('show');
      setTimeout(() => t.classList.remove('show'), 2200);
    }}
  </script>
</body>
</html>
"""
    out = XY_DIR / "index.html"
    out.write_text(page, encoding="utf-8")
    return out


if __name__ == "__main__":
    p = build_xianyu_kit()
    print(f"[xianyu] Built Xianyu launch kit at {p}")

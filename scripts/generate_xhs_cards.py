"""Generate a self-contained local Xiaohongshu 3:4 HD PNG card & copy studio (data/xhs_cards/index.html)."""

from __future__ import annotations

import html
import json
from pathlib import Path
from typing import Any

from common import DATA_DIR

XHS_DIR = DATA_DIR / "xhs_cards"

PALETTES = {
    "ai-dev": ("#0f172a", "#1e3a8a", "#38bdf8", "#fde047"),
    "efficiency": ("#064e3b", "#0f766e", "#5eead4", "#fef08a"),
    "media": ("#4c1d95", "#7c3aed", "#ddd6fe", "#fde047"),
    "system": ("#1e293b", "#334155", "#93c5fd", "#86efac"),
}


def _wrap_cn(text: str, width: int = 18, max_lines: int = 3) -> list[str]:
    clean = " ".join(text.split())
    lines: list[str] = []
    buf = ""
    for ch in clean:
        buf += ch
        if len(buf) >= width:
            lines.append(buf)
            buf = ""
            if len(lines) >= max_lines:
                break
    if buf and len(lines) < max_lines:
        lines.append(buf)
    return lines


def _tool_svg(tool: dict[str, Any], site_name: str, wechat_name: str) -> str:
    bg1, bg2, accent, hi = PALETTES.get(tool.get("category", "efficiency"), PALETTES["efficiency"])
    name = html.escape(tool["cn_name"])
    cat = html.escape(tool["category_name"])
    stars = f"GitHub ★ {tool['stars']:,}+"
    platforms = html.escape(" · ".join(tool.get("platforms", ["Windows", "macOS"])[:4]))
    lic = html.escape(str(tool.get("license", "Open Source")))
    summary_lines = _wrap_cn(tool.get("summary", ""), width=19, max_lines=3)
    tags = [html.escape(t) for t in (tool.get("tags") or [])[:3]]

    summary_tspans = "".join(
        f'<text x="84" y="{675 + idx * 54}" font-size="34" fill="#e2e8f0" font-family="PingFang SC, Microsoft YaHei, sans-serif">{html.escape(line)}</text>'
        for idx, line in enumerate(summary_lines)
    )
    tag_pills = ""
    x_pos = 84
    for tg in tags:
        w = max(160, len(tg) * 34 + 48)
        tag_pills += (
            f'<rect x="{x_pos}" y="905" width="{w}" height="64" rx="32" fill="rgba(255,255,255,0.14)"/>'
            f'<text x="{x_pos + w / 2}" y="948" text-anchor="middle" font-size="28" fill="#ffffff" font-weight="600" font-family="PingFang SC, Microsoft YaHei, sans-serif"># {tg}</text>'
        )
        x_pos += w + 18

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1440" viewBox="0 0 1080 1440">
  <defs>
    <linearGradient id="g_{tool['slug']}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{bg1}"/>
      <stop offset="100%" stop-color="{bg2}"/>
    </linearGradient>
  </defs>
  <rect width="1080" height="1440" fill="url(#g_{tool['slug']})"/>
  <circle cx="960" cy="180" r="240" fill="rgba(255,255,255,0.06)"/>
  <circle cx="120" cy="1260" r="280" fill="rgba(255,255,255,0.05)"/>

  <rect x="84" y="96" width="330" height="62" rx="31" fill="{hi}"/>
  <text x="249" y="138" text-anchor="middle" font-size="30" font-weight="800" fill="#0f172a" font-family="PingFang SC, Microsoft YaHei, sans-serif">{cat} · 开源免费</text>

  <text x="84" y="260" font-size="44" font-weight="700" fill="{accent}" font-family="PingFang SC, Microsoft YaHei, sans-serif">别再充冤枉会员了！</text>
  <text x="84" y="388" font-size="96" font-weight="900" fill="#ffffff" font-family="PingFang SC, Microsoft YaHei, sans-serif">{name}</text>
  <text x="84" y="465" font-size="38" font-weight="600" fill="{hi}" font-family="PingFang SC, Microsoft YaHei, sans-serif">{stars}   |   {lic} 开源无广</text>

  <rect x="64" y="535" width="952" height="325" rx="28" fill="rgba(15,23,42,0.45)" stroke="rgba(255,255,255,0.18)" stroke-width="2"/>
  <text x="84" y="605" font-size="32" font-weight="700" fill="{accent}" font-family="PingFang SC, Microsoft YaHei, sans-serif">为什么全网都在换它？</text>
  {summary_tspans}

  {tag_pills}

  <rect x="64" y="1020" width="952" height="130" rx="24" fill="rgba(255,255,255,0.1)"/>
  <text x="104" y="1076" font-size="30" font-weight="700" fill="{hi}" font-family="PingFang SC, Microsoft YaHei, sans-serif">支持系统：{platforms}</text>
  <text x="104" y="1126" font-size="28" fill="#cbd5e1" font-family="PingFang SC, Microsoft YaHei, sans-serif">官方原版同步 · 无流氓捆绑 · 附中文安装避坑教程</text>

  <rect x="64" y="1210" width="952" height="148" rx="28" fill="#ffffff"/>
  <text x="108" y="1272" font-size="34" font-weight="800" fill="#0f172a" font-family="PingFang SC, Microsoft YaHei, sans-serif">📌 完整教程 + 国内高速镜像获取方式</text>
  <text x="108" y="1328" font-size="28" font-weight="600" fill="#2563eb" font-family="PingFang SC, Microsoft YaHei, sans-serif">搜「{html.escape(site_name)}」或评区扣 1 · 公众号「{html.escape(wechat_name)}」回【{name}】</text>
</svg>'''


def build_xhs_studio(
    tools: list[dict[str, Any]],
    collections: list[dict[str, Any]],
    site: dict[str, Any],
    wechat: dict[str, Any],
) -> Path:
    XHS_DIR.mkdir(parents=True, exist_ok=True)
    site_name = site.get("name", "开源神器库")
    wechat_name = wechat.get("account_name", "开源效率研究所")

    items_html = []
    for t in tools:
        svg_str = _tool_svg(t, site_name, wechat_name)
        caption = (
            f"别再花冤枉钱开会员了！这个 GitHub {t['stars']:,}+ Star 的开源神器 {t['cn_name']} 真香😭\n\n"
            f"✅ 核心能力：{t['summary']}\n"
            f"✅ 支持系统：{' / '.join(t.get('platforms', ['Windows', 'macOS']))}\n"
            f"✅ 完全开源免费无广告，我把官方原版安装包 + 中文安装避坑教程都整理好了👇\n\n"
            f"📌 获取方式：\n"
            f"1️⃣ 评论区扣 1 领取\n"
            f"2️⃣ 浏览器搜「{site_name}」或微信搜「{wechat_name}」回复【{t['cn_name']}】自动弹出\n\n"
            f"#免费软件 #开源神器 #效率工具 #AI部署 #{t['cn_name'].replace(' ', '')}"
        )
        caption_json = html.escape(json.dumps(caption, ensure_ascii=False))
        items_html.append(
            f"""
            <div class="studio-card">
              <div class="preview-wrap" id="svg-wrap-{t['slug']}">{svg_str}</div>
              <div class="card-bar">
                <div>
                  <strong>{html.escape(t['cn_name'])}</strong>
                  <span>{html.escape(t['category_name'])} · ★ {t['stars']:,}</span>
                </div>
                <div class="btn-group">
                  <button class="btn-dl" onclick="downloadPng('svg-wrap-{t['slug']}', 'xhs-{t['slug']}.png')">下载 1080×1440 PNG</button>
                  <button class="btn-cp" data-caption="{caption_json}" onclick="copyCaption(this)">复制小红书文案</button>
                </div>
              </div>
            </div>
            """
        )

    page = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>小红书 3:4 爆款图文卡片工作台 · yy的AI部署</title>
  <style>
    body {{ margin: 0; font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Microsoft YaHei", sans-serif; background: #f1f5f9; color: #0f172a; padding: 28px; }}
    .top {{ max-width: 1280px; margin: 0 auto 24px; background: #fff; padding: 20px 24px; border-radius: 16px; border: 1px solid #e2e8f0; }}
    .top h1 {{ margin: 0 0 6px; font-size: 1.45rem; }}
    .top p {{ margin: 0; color: #475569; font-size: 0.92rem; }}
    .grid {{ max-width: 1280px; margin: 0 auto; display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 22px; }}
    .studio-card {{ background: #fff; border-radius: 16px; overflow: hidden; border: 1px solid #e2e8f0; box-shadow: 0 4px 14px rgba(15,23,42,0.06); }}
    .preview-wrap svg {{ width: 100%; height: auto; display: block; }}
    .card-bar {{ padding: 14px 16px; display: flex; flex-direction: column; gap: 10px; }}
    .card-bar strong {{ display: block; font-size: 1rem; }}
    .card-bar span {{ font-size: 0.8rem; color: #64748b; }}
    .btn-group {{ display: flex; gap: 8px; }}
    button {{ flex: 1; border: none; border-radius: 8px; padding: 9px 10px; font-size: 0.84rem; font-weight: 600; cursor: pointer; }}
    .btn-dl {{ background: #0f766e; color: #fff; }}
    .btn-cp {{ background: #2563eb; color: #fff; }}
    .toast {{ position: fixed; bottom: 24px; left: 50%; transform: translateX(-50%); background: #0f172a; color: #fff; padding: 10px 18px; border-radius: 999px; opacity: 0; transition: opacity .2s; pointer-events: none; }}
    .toast.show {{ opacity: 1; }}
  </style>
</head>
<body>
  <div class="top">
    <h1>小红书 3:4 爆款封面导出工作台（共 {len(tools)} 张，专为「yy的AI部署」日更引流设计）</h1>
    <p>100% 本地离线生成：点击任意卡片下方的「下载 1080×1440 PNG」与「复制小红书文案」，30 秒即可发布 1 篇高点击率图文，顺手截图留作任推邦推广凭证。</p>
  </div>
  <div class="grid">
    {''.join(items_html)}
  </div>
  <div id="toast" class="toast"></div>
  <script>
    function toast(msg) {{
      const el = document.getElementById('toast');
      el.textContent = msg;
      el.classList.add('show');
      setTimeout(() => el.classList.remove('show'), 2200);
    }}
    function downloadPng(wrapId, filename) {{
      const svg = document.querySelector('#' + wrapId + ' svg');
      const xml = new XMLSerializer().serializeToString(svg);
      const blob = new Blob([xml], {{ type: 'image/svg+xml;charset=utf-8' }});
      const url = URL.createObjectURL(blob);
      const img = new Image();
      img.onload = () => {{
        const canvas = document.createElement('canvas');
        canvas.width = 1080;
        canvas.height = 1440;
        const ctx = canvas.getContext('2d');
        ctx.drawImage(img, 0, 0, 1080, 1440);
        URL.revokeObjectURL(url);
        const a = document.createElement('a');
        a.download = filename;
        a.href = canvas.toDataURL('image/png');
        a.click();
        toast('已导出高清封面：' + filename);
      }};
      img.src = url;
    }}
    async function copyCaption(btn) {{
      const text = JSON.parse(btn.getAttribute('data-caption'));
      await navigator.clipboard.writeText(text);
      toast('防限流小红书文案已复制到剪贴板');
    }}
  </script>
</body>
</html>
"""
    out = XHS_DIR / "index.html"
    out.write_text(page, encoding="utf-8")
    return out

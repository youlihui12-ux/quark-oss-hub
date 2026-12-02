"""Generate an omni-channel domestic platform distribution hub (data/omni_hub/index.html)."""

from __future__ import annotations

import html
import json
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import DATA_DIR, load_config, load_quark_links

OMNI_DIR = DATA_DIR / "omni_hub"

PLATFORMS = [
    {
        "group": "高百度权重技术/搜索平台（最快拿百度/搜狗/360排名，支持 Markdown 直贴）",
        "items": [
            {"name": "CSDN 写文章", "url": "https://mp.csdn.net/mp_blog/creation/editor", "format": "markdown", "tip": "百度收录最快，适合发完整教程+双网盘镜像"},
            {"name": "知乎写文章", "url": "https://zhuanlan.zhihu.com/write", "format": "markdown", "tip": "百度+知乎站内双搜索流量，转化极高"},
            {"name": "掘金写文章", "url": "https://juejin.cn/editor/drafts/new", "format": "markdown", "tip": "极客/AI部署人群精准，适合 Cherry Studio / Ollama / RustDesk"},
            {"name": "博客园后台", "url": "https://i.cnblogs.com/posts/edit", "format": "markdown", "tip": "老牌高权重技术站，审核宽松收录快"},
            {"name": "思否 SegmentFault", "url": "https://segmentfault.com/write", "format": "markdown", "tip": "适合开源工具和开发者效率神器"},
            {"name": "开源中国 OSChina", "url": "https://my.oschina.net/blog/write", "format": "markdown", "tip": "天然契合 GitHub 开源软件主题"},
        ],
    },
    {
        "group": "公域爆款图文平台（爆发最快，配合 3:4 无水印 PNG + 防限流文案）",
        "items": [
            {"name": "小红书创作后台（yy的AI部署）", "url": "https://creator.xiaohongshu.com/publish/publish", "format": "social", "tip": "优先发任推邦CPE保底贴 + 开源神器爆款图文"},
            {"name": "抖音创作者图文", "url": "https://creator.douyin.com/creator-micro/content/upload", "format": "social", "tip": "直接上传 3:4 封面图发图文笔记，流量池大"},
            {"name": "微信视频号图文", "url": "https://channels.weixin.qq.com/platform/post/create", "format": "social", "tip": "无缝打通微信搜一搜与公众号自动回复"},
            {"name": "B站专栏 / 动态", "url": "https://member.bilibili.com/platform/upload/text/edit", "format": "markdown", "tip": "年轻装机/学生党极多，网盘拉新率高"},
            {"name": "微信公众号后台", "url": "https://mp.weixin.qq.com/", "format": "markdown", "tip": "沉淀私域 + 关键词自动回复发夸克/UC链接"},
        ],
    },
    {
        "group": "资讯流 / 社区 / 电商成交（全网铺量 + 闲鱼一鱼两吃）",
        "items": [
            {"name": "今日头条 / 微头条", "url": "https://mp.toutiao.com/profile_v4/graphic/publish", "format": "news", "tip": "泛科技/办公用户多，微头条起量快"},
            {"name": "百家号创作后台", "url": "https://baijiahao.baidu.com/builder/rc/edit", "format": "news", "tip": "百度亲儿子，直接吃百度 App 信息流"},
            {"name": "知乎搜问题去回答", "url": "https://www.zhihu.com/search?type=content&q=%E5%BC%80%E6%BA%90%E5%85%8D%E8%B4%B9%E8%BD%AF%E4%BB%B6", "format": "qa", "tip": "挑高关注问题粘贴真诚回答，长尾转化极稳"},
            {"name": "闲鱼网页端（yydq）", "url": "https://www.goofish.com/", "format": "xianyu", "tip": "挂 ¥1.99 整理服务，赚商品费+网盘拉新+会员分成"},
            {"name": "任推邦回填中心", "url": "https://dt.bd.cn/", "format": "cpe", "tip": "发完 CPE/千问办公 当天记得去回填拿补贴！"},
        ],
    },
]


def _make_formats(tool: dict[str, Any], site: dict[str, Any], wechat: dict[str, Any]) -> dict[str, str]:
    name = tool["cn_name"]
    slug = tool["slug"]
    stars = tool.get("stars", 0)
    platforms = " / ".join(tool.get("platforms") or ["Windows", "macOS"])
    summary = tool.get("summary", "")
    site_name = site.get("name", "开源神器库")
    base_url = site.get("base_url", "").rstrip("/")
    page_url = f"{base_url}/tools/{slug}/"
    wechat_name = wechat.get("account_name", "开源效率研究所")

    mirrors = tool.get("quark", {}).get("mirrors") or []
    mirror_lines = "\n".join(f"- **{m['label']}**：{m['url']}" for m in mirrors)

    markdown_article = f"""# {tool['title']}

> 开源仓库：`{tool.get('repo', '')}`（GitHub ★ {stars:,}+ | 开源协议：{tool.get('license', 'Open Source')} | 支持：{platforms}）

## 一、为什么推荐 {name}？
{summary}

日常办公和装机最怕遇到广告弹窗和付费墙。**{name}** 作为 GitHub 高星开源免费软件，代码公开透明、无流氓捆绑，非常适合替代昂贵的商业收费软件。

## 二、新手选包与安装避坑指南
- **Windows 用户**：优先选择 `.exe` / `.msi`（x64）安装版，或 `.zip` / `.7z` 绿色便携版（解压即用）。
- **macOS 用户**：Apple 芯片（M1-M4）选 `arm64` / `universal` `.dmg`，Intel 芯片选 `x64`。
- **官方最新版**：`{tool.get('latest_version', 'Latest')}`

## 三、国内高速镜像与官方原版获取
由于 GitHub 海外服务器直连经常超时断流，这里已同步官方原版安装包至国内高速网盘镜像（永久免密，推荐手机 App 扫码或直接转存不限速）：

{mirror_lines}

- **完整图文选包教程与 FAQ**：{page_url}
- **GitHub 官方 Release 核验**：{tool.get('release_url', '')}
"""

    social_post = f"""别再充冤枉会员了！这个 GitHub {stars:,}+ Star 的免费开源神器 {name} 真香😭

✅ 核心解决痛点：{summary}
✅ 支持系统：{platforms}
✅ 完全开源免费（{tool.get('license', 'Open Source')}），无广告无捆绑

很多人去 GitHub 下载老是卡住，我把官方原版安装包（{tool.get('latest_version', '最新版')}）+ 中文避坑教程都整理好了👇

📌 获取方式（防限流，任选其一）：
1️⃣ 评论区扣 1 领安装包
2️⃣ 浏览器搜「{site_name}」看图文教程和高速镜像
3️⃣ 微信搜「{wechat_name}」回复【{name}】自动弹出

#开源软件 #免费神器 #效率工具 #装机必备 #{name.replace(' ', '')}"""

    news_post = f"""【装机必备】别再花钱开会员！GitHub {stars:,}+ 星标开源神器「{name}」免费无广告

平时用电脑办公、学习，很多常用软件动辄一年几百块会员费，还满屏弹窗广告。今天分享一款在开发者圈口碑爆棚的完全免费开源神器 —— {name}。

核心亮点：
1. {summary}
2. 原生支持 {platforms}，采用 {tool.get('license', '开源')} 协议，安全透明无捆绑；
3. 附带官方原版高速镜像与新手安装避坑说明，小白 3 分钟就能上手。

完整图文教程与官方原版高速镜像已整理在「{site_name}」（访问地址：{page_url}），建议先收藏备用！"""

    qa_post = f"""强推一款真正免费无广告的开源替代神器：**{name}**（GitHub 上已经有 **{stars:,}+ Stars**，{tool.get('license', '开源')} 协议，支持 {platforms}）。

**亲测好用的原因**：
{summary}

如果你平时直接上 GitHub 下载经常超时，我把这款软件的 **官方原版高速网盘备份（夸克/UC 双通道永久免密）+ 新手选包和安装避坑图文** 都整理在一页里了，按需自取：
👉 {page_url}"""

    xianyu_post = f"""【标题】{name} 官方原版整理包 + 中文安装避坑教程（支持 {platforms}）
【定价】¥1.99（仅收版本筛选、高速网盘整理与图文教程服务费，软件本身合法开源免费）

【描述】
包含：
1. {name} 最新官方原版安装包（告别 GitHub 断流和山寨捆绑下载站）
2. 新手选包说明 + 常见问题图文排查指南
3. 额外附赠同分类全套免费开源装机神器合集

拍下自动秒发高速网盘链接（夸克/UC 双通道任选），手机电脑都能高速保存！

【自动发货回复】
感谢支持！这是为您整理好的高速合集链接（永久免密，任选一个转存即可）：
{mirror_lines}
完整图文安装教程：{page_url}"""

    return {
        "markdown": markdown_article,
        "social": social_post,
        "news": news_post,
        "qa": qa_post,
        "xianyu": xianyu_post,
    }


def build_omni_hub(tools: list[dict[str, Any]] | None = None) -> Path:
    OMNI_DIR.mkdir(parents=True, exist_ok=True)
    config = load_config()
    site = config.get("site", {})
    wechat = config.get("wechat", {})

    if tools is None:
        from build_site import _load_tools

        tools = _load_tools(config, load_quark_links())

    platform_sections = []
    for grp in PLATFORMS:
        links = "".join(
            f'<a class="plat-btn" href="{p["url"]}" target="_blank" rel="noopener">'
            f'<strong>{html.escape(p["name"])}</strong>'
            f'<span>{html.escape(p["tip"])}</span></a>'
            for p in grp["items"]
        )
        platform_sections.append(
            f'<section class="plat-group"><h3>{html.escape(grp["group"])}</h3><div class="plat-grid">{links}</div></section>'
        )

    tool_rows = []
    for t in tools:
        fmts = _make_formats(t, site, wechat)
        btns = "".join(
            f'<button class="cp-btn cp-{k}" data-text="{html.escape(json.dumps(v, ensure_ascii=False))}" '
            f'onclick="cpText(this, \'{label}\')">{label}</button>'
            for k, label, v in [
                ("md", "复制 CSDN/知乎/掘金/公众号 MD", fmts["markdown"]),
                ("soc", "复制小红书/抖音/视频号防限流文案", fmts["social"]),
                ("news", "复制头条/百家号资讯文案", fmts["news"]),
                ("qa", "复制知乎问答/贴吧/豆瓣推荐", fmts["qa"]),
                ("xy", "复制闲鱼上架+自动发货文案", fmts["xianyu"]),
            ]
        )
        tool_rows.append(
            f"""
            <div class="tool-row">
              <div class="tool-info">
                <strong>{html.escape(t['cn_name'])}</strong>
                <span class="meta">{html.escape(t['category_name'])} · ★ {t['stars']:,} · {' / '.join(t['platforms'][:3])}</span>
              </div>
              <div class="btn-row">{btns}</div>
            </div>
            """
        )

    page = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>国内全平台一键分发工作台 · 开源神器库</title>
  <style>
    body {{ margin: 0; font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Microsoft YaHei", sans-serif; background: #f8fafc; color: #0f172a; padding: 24px; }}
    .wrap {{ max-width: 1240px; margin: 0 auto; }}
    .hero {{ background: linear-gradient(135deg, #0f172a, #1e3a8a); color: #fff; padding: 24px 28px; border-radius: 18px; margin-bottom: 22px; }}
    .hero h1 {{ margin: 0 0 8px; font-size: 1.5rem; }}
    .hero p {{ margin: 4px 0; color: #cbd5e1; font-size: 0.92rem; }}
    .quick-links {{ display: flex; flex-wrap: wrap; gap: 10px; margin-top: 14px; }}
    .quick-links a {{ background: #fde047; color: #0f172a; padding: 8px 14px; border-radius: 10px; font-weight: 700; text-decoration: none; font-size: 0.86rem; }}
    .plat-group {{ background: #fff; border: 1px solid #e2e8f0; border-radius: 16px; padding: 18px 20px; margin-bottom: 18px; }}
    .plat-group h3 {{ margin: 0 0 12px; font-size: 1rem; color: #1e293b; }}
    .plat-grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(230px, 1fr)); gap: 10px; }}
    .plat-btn {{ display: flex; flex-direction: column; gap: 4px; padding: 12px 14px; border-radius: 12px; border: 1px solid #e2e8f0; background: #f8fafc; text-decoration: none; color: #0f172a; transition: .15s; }}
    .plat-btn:hover {{ border-color: #2563eb; background: #eff6ff; }}
    .plat-btn strong {{ font-size: 0.92rem; color: #1d4ed8; }}
    .plat-btn span {{ font-size: 0.78rem; color: #64748b; line-height: 1.4; }}
    .tools-box {{ background: #fff; border: 1px solid #e2e8f0; border-radius: 16px; padding: 20px; }}
    .tools-box h2 {{ margin: 0 0 14px; font-size: 1.15rem; }}
    .tool-row {{ border-top: 1px solid #f1f5f9; padding: 14px 0; display: flex; flex-direction: column; gap: 10px; }}
    .tool-info {{ display: flex; align-items: baseline; gap: 12px; flex-wrap: wrap; }}
    .tool-info strong {{ font-size: 1.04rem; }}
    .tool-info .meta {{ font-size: 0.82rem; color: #64748b; }}
    .btn-row {{ display: flex; flex-wrap: wrap; gap: 8px; }}
    .cp-btn {{ border: none; border-radius: 8px; padding: 8px 12px; font-size: 0.82rem; font-weight: 600; cursor: pointer; color: #fff; }}
    .cp-md {{ background: #2563eb; }}
    .cp-soc {{ background: #e11d48; }}
    .cp-news {{ background: #d97706; }}
    .cp-qa {{ background: #0f766e; }}
    .cp-xy {{ background: #475569; }}
    .toast {{ position: fixed; bottom: 24px; left: 50%; transform: translateX(-50%); background: #0f172a; color: #fff; padding: 10px 18px; border-radius: 999px; opacity: 0; transition: opacity .2s; pointer-events: none; }}
    .toast.show {{ opacity: 1; }}
  </style>
</head>
<body>
  <div class="wrap">
    <div class="hero">
      <h1>国内 16 大平台一键分发指挥台（已同步 {len(tools)} 款开源神器 + 夸克/UC 双网盘链接）</h1>
      <p>工作流：点下方任意平台直达发文页 → 点对应软件的「一键复制」按钮直接粘贴发布（小红书/抖音/视频号封面图请从同项目 3:4 封面工作台一键导出）。</p>
      <div class="quick-links">
        <a href="../cpe_posts/cpe_studio.html" target="_blank">打开任推邦 CPE 保底稿费工作台（今日必发）</a>
        <a href="../xhs_cards/index.html" target="_blank">打开 14 款开源神器 3:4 无水印封面台</a>
        <a href="https://youlihui12-ux.github.io/quark-oss-hub/" target="_blank">访问线上正式网站</a>
      </div>
    </div>

    {''.join(platform_sections)}

    <section class="tools-box">
      <h2>全站 {len(tools)} 款神器 · 5 套平台专属文案一键复制</h2>
      {''.join(tool_rows)}
    </section>
  </div>
  <div id="toast" class="toast"></div>
  <script>
    async function cpText(btn, label) {{
      const txt = JSON.parse(btn.getAttribute('data-text'));
      await navigator.clipboard.writeText(txt);
      const t = document.getElementById('toast');
      t.textContent = '已复制：' + label;
      t.classList.add('show');
      setTimeout(() => t.classList.remove('show'), 2200);
    }}
  </script>
</body>
</html>
"""
    out = OMNI_DIR / "index.html"
    out.write_text(page, encoding="utf-8")
    return out


if __name__ == "__main__":
    p = build_omni_hub()
    print(f"[omni] Built omni-channel hub at {p}")

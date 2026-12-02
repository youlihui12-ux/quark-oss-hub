"""Generate 3 strictly rule-compliant RenTuiBang CPE Xiaohongshu posts + zero-watermark 3:4 HD PNG covers."""

from __future__ import annotations

import html
import json
from pathlib import Path

from common import DATA_DIR

CPE_DIR = DATA_DIR / "cpe_posts"
INVITE_CODE = "3960368"
XHS_NAME = "yy的AI部署"
XHS_ID = "95817439579"

POSTS = [
    {
        "id": "day1-oss-netdisk",
        "schedule": "第 1 篇（今天可发，发完当天提交回填）",
        "title": "普通人用开源工具+网盘整理做副业，我用任推邦跑通了全自动流程",
        "cover_kicker": "AI 部署副业实测 · 0 成本起步",
        "cover_h1": "下班后搞点实在副业",
        "cover_h2": "整理免费开源工具也能变现",
        "cover_bullets": [
            "① 不交学费不屯货，只整理 GitHub 免费神器",
            "② 任推邦接官方网盘任务，拉新转存自动结算",
            "③ 搭好自动更新小站，睡后也能攒长尾流量",
        ],
        "cover_footer": f"实测渠道：任推邦 · 交流邀请码 {INVITE_CODE}",
        "bg": ("#0f172a", "#1e3a8a", "#38bdf8", "#fde047"),
        "body": f"""平时自己折腾本地 AI 部署和各种 GitHub 开源免费软件，经常顺手给身边朋友发安装包。最近才发现，其实把这些免费开源工具整理成清晰合集分享出去，本身就能做成一份很稳的轻量副业。

我自己实测跑下来的完整链路分享给想搞点零花钱的朋友：

1️⃣ 选正规官方渠道接任务
我用的是 任推邦，直接在里面申请网盘拉新这类刚需项目（不用交任何押金或培训费，审核通过后官方按真实转存和拉新数据周四结算）。

2️⃣ 整理真正帮人省钱的合规资料
别去搬运乱七八糟的侵权内容，我就整理大家日常最需要的开源免费软件（比如局域网互传、离线文字识别、无损剪辑、本地 AI 客户端），解决普通人去 GitHub 下载慢的痛点。

3️⃣ 用自动化把流程跑顺
我直接用 GitHub Pages 搭了一个免费的开源神器小站，每天自动更新新工具教程，访客顺手通过网盘转存安装包，平时下班只花十来分钟维护一下就行。

对我这种白天要上班、不想折腾复杂剪辑的人来说，这种方式门槛低、不囤货、长期有复利。如果你也在找靠谱的业余增收路子，可以去了解下 任推邦（注册时可填我的个人邀请码：{INVITE_CODE}），先把免费项目摸一遍再决定要不要深耕。

#任推邦 #副业分享 #AI工具 #开源软件 #打工人搞钱""",
        "pinned_comment": f"很多人问怎么起步：直接去 任推邦 申请正规网盘拉新项目就行（个人邀请码 {INVITE_CODE}），全程不用交一分钱学费。评论区告诉我你平时最常用的电脑工具，我把整理的免费清单发你～",
    },
    {
        "id": "day3-ai-sidehustle",
        "schedule": "第 2 篇（间隔 2 天后发布，严格遵守「2天限发1篇」规则）",
        "title": "实话实说：想靠 AI 工具赚第一笔副业钱，别一上来就瞎买课",
        "cover_kicker": "新手避坑实录 · 真实经验",
        "cover_h1": "AI 副业怎么避坑？",
        "cover_h2": "先跑通 0 成本变现闭环再说",
        "cover_bullets": [
            "① 凡是先收几千块学费的，新手一律绕道",
            "② 选 任推邦 这种透明官方任务，按效果结算",
            "③ 网盘拉新 + AI 办公工具推广，门槛低好上手",
        ],
        "cover_footer": f"亲测整理：任推邦邀请码 {INVITE_CODE}",
        "bg": ("#064e3b", "#0f766e", "#5eead4", "#fde047"),
        "body": f"""刷到太多“学完 AI 课就能躺赚”的广告，作为一个天天在折腾 AI 部署的普通人，今天说几句大实话：新手想在业余时间多一份收入，最重要的不是花钱买课，而是先用 0 成本跑通第一笔正反馈。

我最近把自己的业余时间重新梳理了一下，重点放在「信息差整理 + 官方推广任务」上：

✅ 第一步：挑门槛低、需求真实的任务
在 任推邦 里可以看到不少正规大厂的拉新和工具推广任务，比如网盘拉新、AI 办公工具推广等，价格和结算周期都写得很清楚，不用担心白忙活。

✅ 第二步：结合自己懂的垂直方向做内容
我平时分享本地 AI 部署和电脑提效工具，粉丝刚好有下载和存资料的需求，把资源整理干净再分享，转化非常自然，不会让人觉得在硬广。

✅ 第三步：坚持复盘、把流量沉淀下来
不要指望发一条就暴富，每两天踏实输出一篇对别人真有用的干货笔记，顺便在评论区认真回复大家的问题，账号权重起来了，后面收益会越来越稳。

想从小白开始尝试的朋友，可以先从 任推邦 的新手推荐项目练手（需要邀请码可以填 {INVITE_CODE}），先赚到第一顿奶茶钱，信心就完全不一样了！

#任推邦 #副业避坑 #兼职副业 #AI部署 #普通人搞钱""",
        "pinned_comment": f"记住核心原则：0 成本试错，别交智商税！去 任推邦 看一下新手任务规则（邀请码 {INVITE_CODE}），有不懂的报备步骤直接在评论区问我，看到都会回。",
    },
    {
        "id": "day5-student-worker",
        "schedule": "第 3 篇（再间隔 2 天发布，保持内容差异度 >50%）",
        "title": "学生党/上班族利用碎片时间整理学习与办公资料，也能多一份零花钱",
        "cover_kicker": "碎片时间增收 · 大学生/职场人",
        "cover_h1": "碎片时间别光刷手机",
        "cover_h2": "整理刚需资料也能变现",
        "cover_bullets": [
            "① 电脑里存的实用软件/办公模板别吃灰",
            "② 走 任推邦 官方通道分享，转存就能算收益",
            "③ 每天花 15 分钟维护，零风险积累被动收入",
        ],
        "cover_footer": f"渠道实测：任推邦 · 邀请码 {INVITE_CODE}",
        "bg": ("#3b0764", "#6d28d9", "#ddd6fe", "#fde047"),
        "body": f"""不管是在校大学生还是平时坐办公室的打工人，大家电脑里其实都攒了不少好东西：好用的免费办公插件、无水印录屏工具、离线 OCR 识字软件、或者自己总结的效率工具清单。

以前这些东西分享给同学同事都是纯义务劳动，后来我试着把分享方式换了一下，直接多出了一份稳定的咖啡钱：

🌟 具体怎么操作？
1. 在 任推邦 注册并完成实名，选自己熟悉的网盘资料分享类任务申请权限（全程免费，不需要任何前期投入）。
2. 把自己筛选过、确实好用且无广告的免费软件或公开资料分类放好，整理一份清晰的新手安装说明。
3. 在日常分享经验帖的时候顺手提供整理好的合集，别人省去了到处找资源踩坑的时间，你也能通过官方渠道拿到正常的推广补贴。

这种模式最大的好处是「不伤人脉、不花本钱、时间完全自由」，利用午休或晚上十几分钟就能打理。感兴趣的小伙伴可以先去 任推邦 看看当前开放的任务规则（个人邀请码：{INVITE_CODE}），挑一个最贴合自己平时爱好的方向开始试水！

#任推邦 #大学生副业 #上班族副业 #碎片时间赚钱 #效率工具""",
        "pinned_comment": f"其实每个人电脑里都有别人急需的实用工具清单！在 任推邦 开通正规网盘推广权限后（邀请码 {INVITE_CODE}），整理分享就能累计收益。想知道怎么分类整理转化更高，评论区扣 1 我分享经验～",
    },
]


def _render_cover_svg(post: dict) -> str:
    bg1, bg2, accent, hi = post["bg"]
    bullets = "".join(
        f'<text x="96" y="{735 + i * 95}" font-size="36" font-weight="600" fill="#f8fafc" font-family="PingFang SC, Microsoft YaHei, sans-serif">{html.escape(b)}</text>'
        for i, b in enumerate(post["cover_bullets"])
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1440" viewBox="0 0 1080 1440">
  <defs>
    <linearGradient id="cpe_{post['id']}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{bg1}"/>
      <stop offset="100%" stop-color="{bg2}"/>
    </linearGradient>
  </defs>
  <rect width="1080" height="1440" fill="url(#cpe_{post['id']})"/>
  <circle cx="960" cy="210" r="260" fill="rgba(255,255,255,0.06)"/>
  <circle cx="110" cy="1240" r="240" fill="rgba(255,255,255,0.05)"/>

  <rect x="84" y="108" width="440" height="66" rx="33" fill="{hi}"/>
  <text x="304" y="152" text-anchor="middle" font-size="30" font-weight="800" fill="#0f172a" font-family="PingFang SC, Microsoft YaHei, sans-serif">{html.escape(post['cover_kicker'])}</text>

  <text x="84" y="340" font-size="88" font-weight="900" fill="#ffffff" font-family="PingFang SC, Microsoft YaHei, sans-serif">{html.escape(post['cover_h1'])}</text>
  <text x="84" y="455" font-size="60" font-weight="800" fill="{accent}" font-family="PingFang SC, Microsoft YaHei, sans-serif">{html.escape(post['cover_h2'])}</text>

  <rect x="64" y="610" width="952" height="420" rx="30" fill="rgba(15,23,42,0.45)" stroke="rgba(255,255,255,0.2)" stroke-width="2"/>
  {bullets}

  <rect x="64" y="1140" width="952" height="156" rx="28" fill="#ffffff"/>
  <text x="108" y="1210" font-size="36" font-weight="800" fill="#0f172a" font-family="PingFang SC, Microsoft YaHei, sans-serif">📌 {html.escape(post['cover_footer'])}</text>
  <text x="108" y="1266" font-size="28" font-weight="600" fill="#2563eb" font-family="PingFang SC, Microsoft YaHei, sans-serif">真实经验分享 · 无水印纯干货 · 建议先收藏防走丢</text>
</svg>'''


def build_cpe_studio() -> Path:
    CPE_DIR.mkdir(parents=True, exist_ok=True)
    cards_html = []
    md_lines = [
        f"# 任推邦 CPE 专属即发图文包（账号：{XHS_NAME} / ID：`{XHS_ID}` / 个人邀请码：`{INVITE_CODE}`）",
        "",
        "## 必看结算规则（照做即可稳拿 ¥5/篇 + 转化奖 + 团队裂变分佣）",
        "1. **发帖频率**：每 **2 天限发 1 篇**，留存满 **1 个自然月**（切勿结算后删帖）。",
        "2. **当天回填**：发完立刻到任推邦 `回填中心 -> 任推邦CPE -> 提交回填`，填入：",
        f"   - 作品链接（刚发布的小红书笔记链接）",
        f"   - 自媒体账号 ID：`{XHS_ID}`",
        "   - 小红书主页粉丝量截图（当前 191 粉）",
        "   - 作品发布日期 & 选择推广码",
        "3. **必拿 +¥2 评论维护补贴**：发完立刻把下方【置顶评论】发在自己 1 楼并置顶，及时回复提问、清理竞品评论。",
        "4. **封面零水印**：请打开同目录 `cpe_studio.html` 一键导出 1080×1440 纯净无水印 PNG 封面。",
        "",
    ]

    for idx, p in enumerate(POSTS, 1):
        svg = _render_cover_svg(p)
        full_copy = f"{p['title']}\n\n{p['body']}"
        full_json = html.escape(json.dumps(full_copy, ensure_ascii=False))
        pin_json = html.escape(json.dumps(p["pinned_comment"], ensure_ascii=False))

        md_lines.extend(
            [
                f"---",
                f"## 第 {idx} 套 · {p['schedule']}",
                f"**标题**：{p['title']}",
                "",
                "```text",
                p["body"],
                "```",
                "",
                f"**1 楼置顶钩子评论（拿 +¥2 维护补贴）**：",
                f"> {p['pinned_comment']}",
                "",
            ]
        )

        cards_html.append(
            f"""
            <div class="card">
              <div class="svg-wrap" id="svg-{p['id']}">{svg}</div>
              <div class="meta">
                <span class="tag">{html.escape(p['schedule'])}</span>
                <h2>{html.escape(p['title'])}</h2>
                <div class="actions">
                  <button class="b-png" onclick="dlPng('svg-{p['id']}', 'cpe-{idx}.png')">1. 下载无水印封面 PNG</button>
                  <button class="b-txt" data-v="{full_json}" onclick="cp(this, '已复制标题+正文（含#任推邦与邀请码）')">2. 复制合规正文</button>
                  <button class="b-pin" data-v="{pin_json}" onclick="cp(this, '已复制 1 楼置顶评论（发完记得置顶拿 +¥2）')">3. 复制置顶评论</button>
                </div>
              </div>
            </div>
            """
        )

    (CPE_DIR / "README.md").write_text("\n".join(md_lines), encoding="utf-8")

    studio_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>任推邦 CPE 保底稿费即发工作台 · {XHS_NAME}</title>
  <style>
    body {{ margin: 0; font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Microsoft YaHei", sans-serif; background: #f1f5f9; color: #0f172a; padding: 28px; }}
    .banner {{ max-width: 1180px; margin: 0 auto 24px; background: #fff; border: 1px solid #e2e8f0; border-radius: 16px; padding: 20px 24px; }}
    .banner h1 {{ margin: 0 0 8px; font-size: 1.4rem; }}
    .banner p {{ margin: 4px 0; color: #475569; font-size: 0.92rem; }}
    .grid {{ max-width: 1180px; margin: 0 auto; display: grid; grid-template-columns: repeat(auto-fill, minmax(340px, 1fr)); gap: 22px; }}
    .card {{ background: #fff; border: 1px solid #e2e8f0; border-radius: 16px; overflow: hidden; box-shadow: 0 4px 14px rgba(15,23,42,.06); }}
    .svg-wrap svg {{ width: 100%; height: auto; display: block; }}
    .meta {{ padding: 16px; display: flex; flex-direction: column; gap: 10px; }}
    .tag {{ align-self: flex-start; font-size: 0.76rem; font-weight: 700; color: #0f766e; background: #ccfbf1; padding: 3px 10px; border-radius: 999px; }}
    .meta h2 {{ margin: 0; font-size: 1rem; line-height: 1.45; }}
    .actions {{ display: flex; flex-direction: column; gap: 8px; }}
    button {{ border: none; border-radius: 9px; padding: 10px 12px; font-size: 0.86rem; font-weight: 600; cursor: pointer; }}
    .b-png {{ background: #0f766e; color: #fff; }}
    .b-txt {{ background: #2563eb; color: #fff; }}
    .b-pin {{ background: #0f172a; color: #fff; }}
    .toast {{ position: fixed; bottom: 24px; left: 50%; transform: translateX(-50%); background: #0f172a; color: #fff; padding: 10px 18px; border-radius: 999px; opacity: 0; transition: opacity .2s; pointer-events: none; }}
    .toast.show {{ opacity: 1; }}
  </style>
</head>
<body>
  <div class="banner">
    <h1>任推邦 CPE 即发工作台（账号：{XHS_NAME} · ID：{XHS_ID} · 个人邀请码：{INVITE_CODE}）</h1>
    <p>✅ 已严格按官方结算规范设计：含 <strong>#任推邦</strong> 话题、关键词「任推邦」、无第三方水印 1080×1440 封面、无竞品词、3 篇低重复率 + 置顶评论维护模板。</p>
    <p>⏰ 节奏提醒：<strong>每 2 天发 1 篇</strong>，发布<strong>当天</strong>去任推邦「回填中心 → 任推邦CPE」提交作品链接和粉丝截图，T+5 统计 / T+7 结算（单篇稳拿 ¥5 + 转化奖 + 下级管道分佣）。</p>
  </div>
  <div class="grid">{''.join(cards_html)}</div>
  <div id="toast" class="toast"></div>
  <script>
    function show(m) {{
      const t = document.getElementById('toast');
      t.textContent = m;
      t.classList.add('show');
      setTimeout(() => t.classList.remove('show'), 2400);
    }}
    function dlPng(wrapId, fn) {{
      const svg = document.querySelector('#' + wrapId + ' svg');
      const blob = new Blob([new XMLSerializer().serializeToString(svg)], {{ type: 'image/svg+xml;charset=utf-8' }});
      const url = URL.createObjectURL(blob);
      const img = new Image();
      img.onload = () => {{
        const c = document.createElement('canvas');
        c.width = 1080; c.height = 1440;
        c.getContext('2d').drawImage(img, 0, 0, 1080, 1440);
        URL.revokeObjectURL(url);
        const a = document.createElement('a');
        a.download = fn; a.href = c.toDataURL('image/png'); a.click();
        show('已导出无水印封面：' + fn);
      }};
      img.src = url;
    }}
    async function cp(btn, msg) {{
      await navigator.clipboard.writeText(JSON.parse(btn.getAttribute('data-v')));
      show(msg);
    }}
  </script>
</body>
</html>
"""
    out = CPE_DIR / "cpe_studio.html"
    out.write_text(studio_html, encoding="utf-8")
    return out


if __name__ == "__main__":
    p = build_cpe_studio()
    print(f"[cpe] Built CPE Xiaohongshu studio at {p}")

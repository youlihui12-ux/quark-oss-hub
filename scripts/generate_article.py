"""Generate high-value Chinese SEO tutorial & review articles using OpenAI-compatible LLM APIs."""

from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Any

import requests

from common import CONTENT_DIR, dump_frontmatter, now_cn_date

SYSTEM_PROMPT = """你是一位资深的中文效率软件评测编辑与 SEO 内容专家。
你的任务是根据提供的 GitHub 开源软件真实信息，撰写一篇**高可读性、真正能解决用户痛点、符合搜索引擎收录规范**的中文软件评测与使用教程。

严格遵守以下原则：
1. 只基于真实信息写作，不虚构不存在的功能或参数；明确标注开源协议与适用系统。
2. 标题与小标题要自然融入用户真实搜索意图（如“免费下载”“使用教程”“平替”“开源无广告”等），杜绝生硬堆砌关键词。
3. 内容结构必须包含：
   - 痛点引入与软件一句话定位
   - 核心亮点（3~5 条，结合具体使用场景）
   - 对比同类收费软件的优势与局限（客观诚实，建立公信力）
   - 下载与快速上手步骤（面向普通小白用户，清晰标注安装包后缀选择建议）
   - 适用人群总结
4. 输出严格为 JSON 格式（不要包含 markdown 代码块围栏之外的多余解释），字段如下：
{
  "seo_title": "40字以内的吸引点击SEO标题",
  "summary": "100-140字的Meta Description摘要，包含核心功能与适用平台",
  "tags": ["标签1", "标签2", "标签3", "标签4"],
  "faq": [
    {"q": "常见问题1（如是否免费/安全/支持Mac吗）", "a": "简洁准确的回答"},
    {"q": "常见问题2", "a": "简洁准确的回答"},
    {"q": "常见问题3", "a": "简洁准确的回答"}
  ],
  "body_markdown": "正文 Markdown（从 ## 二级标题开始，不少于 900 字，逻辑清晰、排版舒适）"
}
"""


def _extract_json(text: str) -> dict[str, Any]:
    cleaned = text.strip()
    fence = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", cleaned, re.DOTALL)
    if fence:
        cleaned = fence.group(1)
    return json.loads(cleaned)


def _generate_via_llm(bundle: dict[str, Any]) -> dict[str, Any]:
    base_url = os.getenv("LLM_BASE_URL", "https://api.deepseek.com/v1").rstrip("/")
    api_key = os.getenv("LLM_API_KEY", "").strip()
    model = os.getenv("LLM_MODEL", "deepseek-chat").strip()

    if not api_key or api_key == "sk-your-api-key-here":
        raise RuntimeError("LLM_API_KEY is not configured")

    assets_text = "\n".join(
        f"- {a['name']} ({a['size_mb']})" for a in bundle.get("assets", [])[:6]
    ) or "见 GitHub Releases 页面"

    user_prompt = f"""请为以下开源软件撰写中文评测与下载使用教程：
- 软件名称：{bundle['cn_name']} ({bundle['repo']})
- 所属分类：{bundle['category']}
- 支持平台：{', '.join(bundle['platforms'])}
- GitHub Star 数：{bundle['stars']}
- 开源协议：{bundle['license']}
- 最新版本：{bundle['latest_version']}
- 目标关键词参考：{', '.join(bundle.get('keywords', []))}
- 项目简介：{bundle.get('description', '')}
- 官方安装包列表：
{assets_text}
- README 节选：
{bundle.get('readme_excerpt', '')[:2800]}
"""

    resp = requests.post(
        f"{base_url}/chat/completions",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        json={
            "model": model,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
            "temperature": 0.6,
        },
        timeout=90,
    )
    resp.raise_for_status()
    content = resp.json()["choices"][0]["message"]["content"]
    return _extract_json(content)


def _generate_offline_template(bundle: dict[str, Any]) -> dict[str, Any]:
    """Deterministic fallback generator when LLM_API_KEY is unset or --offline is passed."""
    name = bundle["cn_name"]
    platforms = " / ".join(bundle.get("platforms") or ["Windows", "macOS"])
    stars = bundle.get("stars", 0)
    license_name = bundle.get("license", "Open Source")
    desc = bundle.get("description") or f"{name} 是一款广受好评的开源免费效率软件。"
    keywords = bundle.get("keywords") or [name, "开源免费软件", "效率工具"]
    assets = bundle.get("assets") or []

    asset_lines = "\n".join(
        f"- `{a['name']}`（{a['size_mb']}）" for a in assets[:5]
    ) or "- 请在文末下载卡片中选择对应系统版本安装包。"

    body = f"""## 为什么推荐使用 {name}？

在日常办公与电脑使用中，很多同类商业软件要么弹窗广告不断，要么核心功能被锁在昂贵的会员订阅后面。**{name}** 是一款托管在 GitHub 上的高口碑开源免费工具（目前已累计 **{stars:,}+ Stars**，采用 **{license_name}** 开源协议），原生支持 **{platforms}**，无流氓捆绑，下载即用。

> 官方一句话简介：{desc}

## 核心亮点与使用场景

1. **完全免费开源，安全透明**：源代码托管在 GitHub，社区持续维护更新，无需担心流氓推广或暗藏扣费。
2. **跨平台覆盖广**：支持 {platforms}，无论主力机是 Windows 还是 Mac 都能无缝衔接。
3. **轻量化与高效率**：专注解决核心痛点，资源占用低，适合长期常驻作为装机必备工具。

## 安装包选择与快速上手指南

目前官方最新版本为 **{bundle.get('latest_version', 'Latest')}**，常见安装包说明如下：

{asset_lines}

**新手选包建议**：
- **Windows 用户**：优先选择带 `.exe` 或 `.msi` 后缀的 `x64` 安装包；若希望解压即用不写注册表，可优先选择 `portable` / `.zip` 便携版。
- **macOS 用户**：Apple 芯片（M1/M2/M3/M4）优先选 `arm64` / `universal` 的 `.dmg` 文件；旧款 Intel 芯片选 `x64`。
- **下载速度慢怎么办**：由于 GitHub 服务器位于海外，国内直连偶尔会超时或断流。建议直接通过页面下方的**夸克网盘高速镜像**转存后下载，同时我们也保留了官方 GitHub Release 直链供核验。

## 客观评价：优点与局限

- **优点**：零费用、无广告、无订阅焦虑、社区活跃度高、隐私更有保障。
- **局限**：作为开源项目，部分高级配置需要花 3~5 分钟熟悉界面；大版本升级时建议回本站或官方 Release 页面检查更新。
"""

    return {
        "seo_title": f"{name} 开源免费下载与使用教程：{keywords[0]}（支持 {platforms}）",
        "summary": f"{name} 是一款 GitHub {stars:,}+ Star 的开源免费工具，支持 {platforms}。本文提供 {name} 核心功能评测、新手安装包选择教程及国内高速网盘镜像下载。",
        "tags": list(dict.fromkeys([name, *keywords[:3], "开源免费"])),
        "faq": [
            {
                "q": f"{name} 是完全免费的吗？有广告吗？",
                "a": f"是的，{name} 采用 {license_name} 开源协议，源代码公开透明，无流氓弹窗广告。",
            },
            {
                "q": f"{name} 支持哪些操作系统？",
                "a": f"目前主要支持 {platforms}，具体版本可在下方下载区或官方 Release 页面查看。",
            },
            {
                "q": "国内从 GitHub 下载太慢或打不开怎么办？",
                "a": "可以直接通过本文底部的夸克网盘国内镜像一键转存下载，同时保留官方链接方便对比版本号。",
            },
        ],
        "body_markdown": body,
    }


def generate_article_file(bundle: dict[str, Any], offline: bool = False) -> Path:
    """Generate and write a tool markdown file under content/tools/{slug}.md."""
    CONTENT_DIR.mkdir(parents=True, exist_ok=True)
    if offline:
        generated = _generate_offline_template(bundle)
    else:
        try:
            generated = _generate_via_llm(bundle)
        except Exception as exc:
            print(f"[warn] LLM generation unavailable ({exc}); using offline SEO template.")
            generated = _generate_offline_template(bundle)

    today = now_cn_date()
    meta = {
        "title": generated["seo_title"],
        "slug": bundle["slug"],
        "cn_name": bundle["cn_name"],
        "repo": bundle["repo"],
        "repo_url": bundle["html_url"],
        "release_url": bundle["release_url"],
        "category": bundle["category"],
        "tags": generated.get("tags", []),
        "summary": generated.get("summary", ""),
        "stars": bundle["stars"],
        "license": bundle["license"],
        "latest_version": bundle["latest_version"],
        "platforms": bundle["platforms"],
        "assets": bundle.get("assets", [])[:5],
        "faq": generated.get("faq", []),
        "published_at": today,
        "updated_at": today,
    }

    target = CONTENT_DIR / f"{bundle['slug']}.md"
    target.write_text(dump_frontmatter(meta, generated["body_markdown"]), encoding="utf-8")
    return target

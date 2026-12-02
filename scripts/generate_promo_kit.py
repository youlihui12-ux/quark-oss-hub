"""Generate ready-to-paste Xiaohongshu, Zhihu, and Xianyu promo kits for fast Day-1 traffic."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from common import DATA_DIR

PROMO_DIR = DATA_DIR / "promo_kits"


def generate_promo_kit(tool: dict[str, Any], site: dict[str, Any], wechat: dict[str, Any]) -> Path:
    """Create a compliant, anti-shadowban social promo pack for a single tool."""
    PROMO_DIR.mkdir(parents=True, exist_ok=True)
    name = tool["cn_name"]
    slug = tool["slug"]
    stars = tool.get("stars", 0)
    platforms = " / ".join(tool.get("platforms") or ["Windows", "macOS"])
    summary = tool.get("summary", "")
    tags = tool.get("tags") or [name, "开源免费软件", "效率神器"]
    site_name = site.get("name", "开源神器库")
    base_url = site.get("base_url", "").rstrip("/")
    page_url = f"{base_url}/tools/{slug}/"
    wechat_name = wechat.get("account_name", "开源效率研究所")
    hash_tags = " ".join(f"#{t.replace(' ', '')}" for t in tags[:5])

    content = f"""# {name} · 公域引流爆款文案包（直接复制发布，5 分钟搞定当日流量）

> 目标落地页（已内置夸克 + UC 双网盘永久高速镜像）：{page_url}
> 对应网盘配置：`data/quark_links.yaml` → `{slug}`（或分类总包）
> 💡 任推邦合规提示：发帖后顺手保留 1 张发帖截图作为推广凭证，以备官方抽检。

---

## 1. 小红书图文笔记（防限流软引导版，切勿在正文直接写“网盘/口令/链接”）

**备选标题（3 选 1）**：
1. 别再花冤枉钱开会员了！这个 {stars:,}+ Star 的开源神器 {name} 真香😭
2. 建议全网普及！免费无广告的 {name}，彻底替代收费软件（Win/Mac 都能用）
3. 打工人/学生党装机必看：用完 {name} 才发现以前白充了那么多会员

**正文文案**：
```text
今天挖到一个 GitHub 上 {stars:,}+ Star 的宝藏开源软件 —— {name}！

说白了它最大的优点就三个字：免费、无广、真好用：
✅ 核心能力：{summary}
✅ 支持系统：{platforms}
✅ 完全开源（{tool.get('license', 'Open Source')} 协议），没有流氓弹窗和隐藏扣费

很多小伙伴说去 GitHub 官网下安装包老是断流/打不开，
我把官方最新原版（{tool.get('latest_version', '最新版')}）安装包 + 图文安装避坑教程都打包整理好了👇

📌 获取方式（任选其一，防吞评）：
① 浏览器搜「{site_name}」直接看图文教程和国内高速镜像
② 微信搜「{wechat_name}」回复【{name}】自动弹出安装包

觉得有用的话点个收藏，装机或换电脑的时候随时翻出来用！
{hash_tags} #免费软件 #装机必备 #打工人效率神器
```

**评论区置顶引导（发布后自己抢 1 楼）**：
> 整理好的原版安装包和选包避坑指南我都放进「{wechat_name}」自动回复里了，回【{name}】就能领，不用等 GitHub 龟速下载～

---

## 2. 知乎问答 / 专栏长尾引流版（精准搜索高转化）

**适合回答的问题类型**：
- 「有哪些让你相见恨晚的免费开源软件？」
- 「{tags[1] if len(tags) > 1 else name} 有什么免费无广告的平替软件推荐？」

**回答模板**：
```markdown
强烈推荐开源项目 **{name}**（目前 GitHub 上已有 **{stars:,}+ Stars**，采用 {tool.get('license', '开源')} 协议），支持 **{platforms}**，无广告、不强制登录。

### 为什么推荐它？
{summary}

### 新手避坑与下载方式
直接去 GitHub Releases 可以免费下载官方原版（{tool.get('release_url', '')}）。
如果国内直连 GitHub 较慢或者不知道选哪个后缀的安装包，我把 **最新版本安装包（含国内网盘高速镜像）+ 详细选包和上手图文教程** 整理在了这里，按需自取：

👉 完整教程与高速镜像：{page_url}
```

---

## 3. 闲鱼虚拟整理服务上架文案（一鱼两吃：商品费 + 网盘拉新 + 会员分成）

- **建议定价**：`¥1.99`（设置自动发货，发送你的网盘高速合集链接 + 图文教程页）
- **商品标题**：`{name} 最新原版软件整理合集 + 详细中文安装教程（支持 {platforms}）`
- **商品描述**：
```text
整理不易，本链接收取的是【版本筛选、国内高速镜像整理、新手图文避坑教程】的整理服务费，软件本身为合法开源免费软件！

包含内容：
1. {name} 最新官方原版安装包（支持 {platforms}，告别 GitHub 龟速下载和山寨捆绑站）
2. 新手选包说明 + 常见问题排查图文教程
3. 额外附赠同分类 20+ 款开源免费装机效率神器合集

拍下自动秒发高速网盘链接，手机/电脑都能直接高速保存下载！
```
"""

    target = PROMO_DIR / f"{slug}.md"
    target.write_text(content, encoding="utf-8")
    return target

"""Static SEO site generator: compiles content/tools/*.md, collections, mobile QR cards, and promo kits."""

from __future__ import annotations

import json
import os
import shutil
import sys
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

import markdown
import segno
from jinja2 import Environment, FileSystemLoader, select_autoescape

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import (
    COLLECTIONS_PATH,
    CONTENT_DIR,
    DIST_DIR,
    PENDING_PACK_PATH,
    STATIC_DIR,
    TEMPLATES_DIR,
    load_config,
    load_quark_links,
    load_yaml,
    now_cn_date,
    now_cn_iso,
    parse_frontmatter,
)
from generate_promo_kit import generate_promo_kit


def _qr_data_uri(url: str) -> str:
    """Render a crisp inline SVG data URI QR code for mobile App conversion (3x-10x higher payout)."""
    if not url or "REPLACE_" in url:
        return ""
    qr = segno.make(url, error="m")
    return qr.svg_data_uri(scale=4, border=2, dark="#0f172a", light="#ffffff")


def _normalize_mirrors(entry: dict[str, Any]) -> list[dict[str, str]]:
    mirrors = []
    if entry.get("mirrors"):
        for m in entry["mirrors"]:
            url = str(m.get("url") or "").strip()
            if not url:
                continue
            provider = str(m.get("provider") or "quark").lower()
            provider_short = {"quark": "夸克 App", "uc": "UC 网盘", "xunlei": "迅雷网盘"}.get(
                provider, "网盘 App"
            )
            mirrors.append(
                {
                    "provider": provider,
                    "provider_short": provider_short,
                    "label": str(m.get("label") or "高速网盘转存"),
                    "url": url,
                    "command": str(m.get("command") or "").strip(),
                    "extract_code": str(m.get("extract_code") or "").strip(),
                    "qr_uri": _qr_data_uri(url),
                }
            )
    elif entry.get("quark_url"):
        url = str(entry["quark_url"]).strip()
        mirrors.append(
            {
                "provider": "quark",
                "provider_short": "夸克 App",
                "label": "夸克网盘高速转存",
                "url": url,
                "command": str(entry.get("quark_command") or "").strip(),
                "extract_code": str(entry.get("extract_code") or "").strip(),
                "qr_uri": _qr_data_uri(url),
            }
        )
    return mirrors


def _resolve_quark_entry(tool: dict[str, Any], quark_cfg: dict[str, Any]) -> dict[str, Any]:
    slug = tool["slug"]
    cat = tool.get("category", "efficiency")
    tool_map = quark_cfg.get("tools") or {}
    cat_packs = quark_cfg.get("category_packs") or {}

    if slug in tool_map:
        entry = dict(tool_map[slug])
        mirrors = _normalize_mirrors(entry)
        if mirrors:
            entry["mirrors"] = mirrors
            entry["mode"] = "single"
            entry["is_placeholder"] = any("REPLACE_" in m["url"] for m in mirrors)
            return entry

    fallback = dict(cat_packs.get(cat) or next(iter(cat_packs.values()), {}))
    mirrors = _normalize_mirrors(fallback)
    fallback["mirrors"] = mirrors
    fallback["mode"] = "pack"
    fallback["is_placeholder"] = (not mirrors) or any("REPLACE_" in m["url"] for m in mirrors)
    return fallback


def _resolve_category_pack(cat_slug: str, quark_cfg: dict[str, Any]) -> dict[str, Any]:
    cat_packs = quark_cfg.get("category_packs") or {}
    raw = dict(cat_packs.get(cat_slug) or next(iter(cat_packs.values()), {}))
    raw["mirrors"] = _normalize_mirrors(raw)
    return raw


def _resolve_mega_bundle(quark_cfg: dict[str, Any]) -> dict[str, Any]:
    raw = dict(quark_cfg.get("mega_bundle") or {})
    if not raw.get("enabled"):
        return {"enabled": False, "mirrors": []}
    raw["mirrors"] = _normalize_mirrors(raw)
    return raw


def _load_tools(config: dict[str, Any], quark_cfg: dict[str, Any]) -> list[dict[str, Any]]:
    categories_by_slug = {c["slug"]: c for c in config.get("categories", [])}
    tools: list[dict[str, Any]] = []

    if not CONTENT_DIR.exists():
        return tools

    md_converter = markdown.Markdown(
        extensions=["extra", "tables", "fenced_code", "toc", "sane_lists"],
        extension_configs={"toc": {"permalink": False}},
    )

    for path in sorted(CONTENT_DIR.glob("*.md")):
        raw = path.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(raw)
        slug = meta.get("slug") or path.stem
        cat_slug = meta.get("category") or "efficiency"
        cat_info = categories_by_slug.get(cat_slug, {"slug": cat_slug, "name": cat_slug, "description": ""})

        md_converter.reset()
        html_body = md_converter.convert(body)

        tool = {
            "slug": slug,
            "title": meta.get("title") or slug,
            "cn_name": meta.get("cn_name") or slug,
            "repo": meta.get("repo") or "",
            "repo_url": meta.get("repo_url") or "",
            "release_url": meta.get("release_url") or "",
            "category": cat_slug,
            "category_name": cat_info["name"],
            "tags": meta.get("tags") or [],
            "summary": meta.get("summary") or "",
            "stars": int(meta.get("stars") or 0),
            "license": meta.get("license") or "Open Source",
            "latest_version": meta.get("latest_version") or "Latest",
            "platforms": meta.get("platforms") or ["Windows", "macOS"],
            "assets": meta.get("assets") or [],
            "faq": meta.get("faq") or [],
            "published_at": str(meta.get("published_at") or now_cn_date()),
            "updated_at": str(meta.get("updated_at") or meta.get("published_at") or now_cn_date()),
            "html_body": html_body,
            "url_path": f"/tools/{slug}/",
        }
        tool["quark"] = _resolve_quark_entry(tool, quark_cfg)
        tools.append(tool)

    tools.sort(key=lambda x: (x["published_at"], x["stars"]), reverse=True)
    return tools


def _load_collections(tools: list[dict[str, Any]], quark_cfg: dict[str, Any]) -> list[dict[str, Any]]:
    raw_cfg = load_yaml(COLLECTIONS_PATH)
    tools_by_slug = {t["slug"]: t for t in tools}
    collections: list[dict[str, Any]] = []
    for item in raw_cfg.get("collections", []):
        matched = [tools_by_slug[s] for s in item.get("tool_slugs", []) if s in tools_by_slug]
        if not matched:
            matched = [t for t in tools if t["category"] == item.get("category_pack")][:4]
        pack = _resolve_category_pack(item.get("category_pack", "efficiency"), quark_cfg)
        collections.append(
            {
                **item,
                "tools": matched,
                "pack": pack,
                "count": len(matched),
                "url_path": f"/collections/{item['slug']}/",
            }
        )
    return collections


def _write_pending_pack_report(tools: list[dict[str, Any]]) -> None:
    lines = [
        "# 待配置多网盘链接与公域推广清单",
        "",
        f"最后更新：{now_cn_iso()}",
        "",
        "全站已接入【夸克 + UC】双网盘永久链接并支持手机扫码秒存（拉高移动端高单价拉新率）。",
        "每天挑 1 篇配套的 `data/promo_kits/{slug}.md` 搭配 `data/xhs_cards/index.html` 导出的 3:4 卡片图发到小红书/知乎/闲鱼，即可持续拉升日流量！",
        "",
        "| 软件名称 | Slug | 分类 | Stars | 链接状态 | 配套公域文案 | 官方 Release |",
        "| :--- | :--- | :--- | :---: | :--- | :--- | :--- |",
    ]
    for t in tools:
        q = t["quark"]
        if q["is_placeholder"]:
            status = "待替换真实网盘链接"
        elif q["mode"] == "pack":
            status = "双网盘分类总包计费中"
        else:
            status = "单品多网盘计费中"
        lines.append(
            f"| {t['cn_name']} | `{t['slug']}` | {t['category_name']} | {t['stars']:,} | {status} | `data/promo_kits/{t['slug']}.md` | {t['release_url']} |"
        )

    PENDING_PACK_PATH.parent.mkdir(parents=True, exist_ok=True)
    PENDING_PACK_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _write_sitemap_robots_feed(
    config: dict[str, Any],
    tools: list[dict[str, Any]],
    categories: list[dict[str, Any]],
    collections: list[dict[str, Any]],
) -> None:
    site = config.get("site", {})
    base_url = site.get("base_url", "").rstrip("/")
    today = now_cn_date()

    urls = [(f"{base_url}/", today, "daily", "1.0")]
    for col in collections:
        urls.append((f"{base_url}/collections/{col['slug']}/", today, "weekly", "0.95"))
    for cat in categories:
        urls.append((f"{base_url}/category/{cat['slug']}/", today, "daily", "0.8"))
    for t in tools:
        urls.append((f"{base_url}/tools/{t['slug']}/", t["updated_at"], "weekly", "0.9"))

    sitemap_items = "\n".join(
        f"  <url>\n"
        f"    <loc>{loc}</loc>\n"
        f"    <lastmod>{lastmod}</lastmod>\n"
        f"    <changefreq>{freq}</changefreq>\n"
        f"    <priority>{prio}</priority>\n"
        f"  </url>"
        for loc, lastmod, freq, prio in urls
    )
    sitemap_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{sitemap_items}\n"
        "</urlset>\n"
    )
    (DIST_DIR / "sitemap.xml").write_text(sitemap_xml, encoding="utf-8")

    robots = f"User-agent: *\nAllow: /\n\nSitemap: {base_url}/sitemap.xml\n"
    (DIST_DIR / "robots.txt").write_text(robots, encoding="utf-8")

    def _xml_esc(s: str) -> str:
        return (
            s.replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
            .replace('"', "&quot;")
        )

    rss_items = "\n".join(
        f"    <item>\n"
        f"      <title>{_xml_esc(t['title'])}</title>\n"
        f"      <link>{base_url}/tools/{t['slug']}/</link>\n"
        f"      <guid>{base_url}/tools/{t['slug']}/</guid>\n"
        f"      <description>{_xml_esc(t['summary'])}</description>\n"
        f"      <pubDate>{t['published_at']}</pubDate>\n"
        f"    </item>"
        for t in tools[:25]
    )
    rss_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0">\n'
        "  <channel>\n"
        f"    <title>{_xml_esc(site.get('name', '开源神器库'))}</title>\n"
        f"    <link>{base_url}/</link>\n"
        f"    <description>{_xml_esc(site.get('description', ''))}</description>\n"
        f"    <language>{site.get('language', 'zh-CN')}</language>\n"
        f"{rss_items}\n"
        "  </channel>\n"
        "</rss>\n"
    )
    (DIST_DIR / "feed.xml").write_text(rss_xml, encoding="utf-8")

    indexnow_key = os.getenv("INDEXNOW_KEY", "").strip()
    if indexnow_key:
        (DIST_DIR / f"{indexnow_key}.txt").write_text(indexnow_key, encoding="utf-8")


def build_all() -> None:
    config = load_config()
    quark_cfg = load_quark_links()
    site = config.get("site", {})
    categories = config.get("categories", [])
    wechat = config.get("wechat", {})
    mega_bundle = _resolve_mega_bundle(quark_cfg)
    featured_ai_promo = dict(quark_cfg.get("featured_ai_promo") or {})
    if featured_ai_promo.get("enabled") and featured_ai_promo.get("url"):
        featured_ai_promo["qr_uri"] = _qr_data_uri(str(featured_ai_promo["url"]))
    else:
        featured_ai_promo["enabled"] = False
    partner_invite = dict(quark_cfg.get("partner_invite") or {})
    base_url = site.get("base_url", "").rstrip("/")
    parsed = urlparse(base_url)
    base_path = parsed.path.rstrip("/") if parsed.path and parsed.path != "/" else ""

    tools = _load_tools(config, quark_cfg)
    collections = _load_collections(tools, quark_cfg)

    for t in tools:
        generate_promo_kit(t, site, wechat)

    # Also build private local Xiaohongshu 3:4 visual card studio & omni-channel hub
    try:
        from generate_xhs_cards import build_xhs_studio

        build_xhs_studio(tools, collections, site, wechat)
    except Exception as exc:
        print(f"[warn] XHS card studio skipped: {exc}")

    try:
        from generate_omni_promo import build_omni_hub

        build_omni_hub(tools)
    except Exception as exc:
        print(f"[warn] Omni-channel hub skipped: {exc}")

    if DIST_DIR.exists():
        shutil.rmtree(DIST_DIR)
    DIST_DIR.mkdir(parents=True, exist_ok=True)

    if STATIC_DIR.exists():
        shutil.copytree(STATIC_DIR, DIST_DIR / "assets", dirs_exist_ok=True)

    env = Environment(
        loader=FileSystemLoader(str(TEMPLATES_DIR)),
        autoescape=select_autoescape(["html", "xml"]),
    )

    cat_cards = []
    for c in categories:
        cat_tools = [t for t in tools if t["category"] == c["slug"]]
        cat_cards.append({**c, "count": len(cat_tools), "tools": cat_tools})

    shared_ctx = {
        "site": site,
        "base_url": base_url,
        "base_path": base_path,
        "categories": cat_cards,
        "collections": collections,
        "wechat": wechat,
        "mega_bundle": mega_bundle,
        "featured_ai_promo": featured_ai_promo,
        "partner_invite": partner_invite,
        "global_notice": quark_cfg.get("global_notice", ""),
        "build_date": now_cn_date(),
        "total_tools": len(tools),
    }

    # 1. Homepage
    index_html = env.get_template("index.html").render(
        **shared_ctx,
        tools=tools,
        page_title=f"{site.get('name')} - {site.get('tagline')}",
        page_description=site.get("description", ""),
        canonical_url=f"{base_url}/",
    )
    (DIST_DIR / "index.html").write_text(index_html, encoding="utf-8")

    # 2. Category pages
    cat_tmpl = env.get_template("category.html")
    for cat in cat_cards:
        out_dir = DIST_DIR / "category" / cat["slug"]
        out_dir.mkdir(parents=True, exist_ok=True)
        html = cat_tmpl.render(
            **shared_ctx,
            current_category=cat,
            tools=cat["tools"],
            page_title=f"{cat['name']}开源免费软件合集 - {site.get('name')}",
            page_description=cat["description"],
            canonical_url=f"{base_url}/category/{cat['slug']}/",
        )
        (out_dir / "index.html").write_text(html, encoding="utf-8")

    # 3. High-intent SEO Collection Hub pages (/collections/<slug>/)
    col_tmpl = env.get_template("collection.html")
    for col in collections:
        itemlist_ld = {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": col["title"],
            "description": col["summary"],
            "numberOfItems": len(col["tools"]),
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": idx + 1,
                    "name": t["cn_name"],
                    "url": f"{base_url}/tools/{t['slug']}/",
                }
                for idx, t in enumerate(col["tools"])
            ],
        }
        out_dir = DIST_DIR / "collections" / col["slug"]
        out_dir.mkdir(parents=True, exist_ok=True)
        html = col_tmpl.render(
            **shared_ctx,
            collection=col,
            itemlist_ld_json=json.dumps(itemlist_ld, ensure_ascii=False),
            page_title=f"{col['title']} - {site.get('name')}",
            page_description=col["summary"],
            canonical_url=f"{base_url}/collections/{col['slug']}/",
        )
        (out_dir / "index.html").write_text(html, encoding="utf-8")

    # 4. Individual tool pages
    tool_tmpl = env.get_template("tool.html")
    for tool in tools:
        related = [
            t for t in tools if t["slug"] != tool["slug"] and t["category"] == tool["category"]
        ][:4]
        if len(related) < 3:
            extra = [t for t in tools if t["slug"] != tool["slug"] and t not in related]
            related.extend(extra[: 3 - len(related)])

        software_ld = {
            "@context": "https://schema.org",
            "@type": "SoftwareApplication",
            "name": tool["cn_name"],
            "operatingSystem": ", ".join(tool["platforms"]),
            "applicationCategory": tool["category_name"],
            "softwareVersion": tool["latest_version"],
            "description": tool["summary"],
            "url": f"{base_url}/tools/{tool['slug']}/",
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "CNY"},
        }
        faq_ld = None
        if tool.get("faq"):
            faq_ld = {
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": qa["q"],
                        "acceptedAnswer": {"@type": "Answer", "text": qa["a"]},
                    }
                    for qa in tool["faq"]
                ],
            }

        out_dir = DIST_DIR / "tools" / tool["slug"]
        out_dir.mkdir(parents=True, exist_ok=True)
        html = tool_tmpl.render(
            **shared_ctx,
            tool=tool,
            related_tools=related,
            software_ld_json=json.dumps(software_ld, ensure_ascii=False),
            faq_ld_json=json.dumps(faq_ld, ensure_ascii=False) if faq_ld else "",
            page_title=f"{tool['title']} - {site.get('name')}",
            page_description=tool["summary"],
            canonical_url=f"{base_url}/tools/{tool['slug']}/",
        )
        (out_dir / "index.html").write_text(html, encoding="utf-8")

    # 5. Client-side search index
    search_index = [
        {
            "slug": t["slug"],
            "cn_name": t["cn_name"],
            "title": t["title"],
            "summary": t["summary"],
            "category": t["category"],
            "category_name": t["category_name"],
            "tags": t["tags"],
            "platforms": t["platforms"],
            "stars": t["stars"],
            "url": f"{base_path}/tools/{t['slug']}/",
        }
        for t in tools
    ]
    (DIST_DIR / "search-index.json").write_text(
        json.dumps(search_index, ensure_ascii=False), encoding="utf-8"
    )

    _write_sitemap_robots_feed(config, tools, categories, collections)
    _write_pending_pack_report(tools)

    print(
        f"[build] Generated {len(tools)} tool page(s), {len(collections)} collection hub(s), "
        f"{len(categories)} category page(s), and {len(tools)} social promo kit(s) in {DIST_DIR}"
    )


if __name__ == "__main__":
    build_all()

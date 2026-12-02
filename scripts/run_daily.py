"""Daily automation orchestrator: fetch -> AI write -> build static site -> SEO push."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from dotenv import load_dotenv

# Ensure sibling imports work regardless of cwd
sys.path.insert(0, str(Path(__file__).resolve().parent))

from build_site import build_all
from common import load_config, load_registry, now_cn_date, save_registry
from fetch_tools import select_candidates
from generate_article import generate_article_file
from submit_seo import submit_urls


def main() -> None:
    load_dotenv()
    config = load_config()
    default_limit = int(config.get("pipeline", {}).get("daily_limit", 2))

    parser = argparse.ArgumentParser(description="Run daily OSS tool SEO & Quark site pipeline.")
    parser.add_argument("--limit", type=int, default=default_limit, help="How many new tools to publish")
    parser.add_argument("--repo", type=str, default="", help="Optional specific owner/repo to publish")
    parser.add_argument("--offline", action="store_true", help="Force offline template without calling LLM")
    parser.add_argument("--build-only", action="store_true", help="Skip fetching/writing and only rebuild site")
    parser.add_argument("--skip-seo", action="store_true", help="Skip IndexNow/Baidu URL submission")
    args = parser.parse_args()

    new_urls: list[str] = []
    base_url = config.get("site", {}).get("base_url", "").rstrip("/")

    if not args.build_only and args.limit > 0:
        print(f"[pipeline] Fetching up to {args.limit} candidate open-source tool(s)...")
        candidates = select_candidates(limit=args.limit, explicit_repo=args.repo or None)
        registry = load_registry()
        published = registry.setdefault("published", {})

        for bundle in candidates:
            print(f"[pipeline] Generating article for {bundle['cn_name']} ({bundle['repo']})...")
            md_path = generate_article_file(bundle, offline=args.offline)
            slug = bundle["slug"]
            published[slug] = {
                "repo": bundle["repo"],
                "cn_name": bundle["cn_name"],
                "category": bundle["category"],
                "published_at": now_cn_date(),
                "latest_version": bundle["latest_version"],
                "release_url": bundle["release_url"],
            }
            new_urls.append(f"{base_url}/tools/{slug}/")
            print(f"[pipeline] Wrote {md_path}")

        save_registry(registry)

    print("[pipeline] Building static SEO site into dist/ ...")
    build_all()

    if not args.skip_seo and new_urls:
        submit_urls(new_urls)

    print(f"[pipeline] Done! Newly generated articles: {len(new_urls)}")


if __name__ == "__main__":
    main()

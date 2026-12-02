"""Submit newly published or all site URLs to IndexNow (Bing/Yandex) and Baidu Search Console."""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path
from urllib.parse import urlparse

import requests
from dotenv import load_dotenv

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import COLLECTIONS_PATH, CONTENT_DIR, load_config, load_yaml


def collect_all_site_urls() -> list[str]:
    config = load_config()
    base_url = config.get("site", {}).get("base_url", "").rstrip("/")
    urls = [f"{base_url}/"]
    col_cfg = load_yaml(COLLECTIONS_PATH)
    for col in col_cfg.get("collections", []):
        urls.append(f"{base_url}/collections/{col['slug']}/")
    for cat in config.get("categories", []):
        urls.append(f"{base_url}/category/{cat['slug']}/")
    if CONTENT_DIR.exists():
        for path in sorted(CONTENT_DIR.glob("*.md")):
            urls.append(f"{base_url}/tools/{path.stem}/")
    return urls


def submit_urls(urls: list[str]) -> dict[str, str]:
    results: dict[str, str] = {}
    if not urls:
        print("[seo] No URLs to submit.")
        return results

    config = load_config()
    base_url = config.get("site", {}).get("base_url", "").rstrip("/")
    if not base_url or "example.github.io" in base_url or "your-domain.com" in base_url:
        print("[seo] Skipping submission: please set your real site.base_url in config.yaml first.")
        return results

    # 1. IndexNow (Bing / Yandex / Seznam / Naver)
    indexnow_key = os.getenv("INDEXNOW_KEY", "").strip()
    if indexnow_key:
        host = urlparse(base_url).netloc
        payload = {
            "host": host,
            "key": indexnow_key,
            "keyLocation": f"{base_url}/{indexnow_key}.txt",
            "urlList": urls,
        }
        try:
            resp = requests.post("https://api.indexnow.org/indexnow", json=payload, timeout=20)
            msg = f"HTTP {resp.status_code} {resp.text.strip()}".strip()
            print(f"[seo] IndexNow submitted {len(urls)} URL(s): {msg}")
            results["indexnow"] = msg
        except Exception as exc:
            print(f"[seo] IndexNow push failed: {exc}")
            results["indexnow"] = f"error: {exc}"
    else:
        print("[seo] INDEXNOW_KEY not set; skipping IndexNow push.")

    # 2. Baidu Link Push API
    baidu_push_url = os.getenv("BAIDU_PUSH_URL", "").strip()
    if baidu_push_url:
        try:
            resp = requests.post(
                baidu_push_url,
                data="\n".join(urls).encode("utf-8"),
                headers={"Content-Type": "text/plain"},
                timeout=20,
            )
            msg = f"HTTP {resp.status_code} {resp.text.strip()}".strip()
            print(f"[seo] Baidu submitted {len(urls)} URL(s): {msg}")
            results["baidu"] = msg
        except Exception as exc:
            print(f"[seo] Baidu push failed: {exc}")
            results["baidu"] = f"error: {exc}"
    else:
        print("[seo] BAIDU_PUSH_URL not set; skipping Baidu push.")

    return results


def main() -> None:
    load_dotenv()
    parser = argparse.ArgumentParser(description="Push site URLs to IndexNow / Baidu.")
    parser.add_argument("--all", action="store_true", help="Push all published site URLs")
    parser.add_argument("urls", nargs="*", help="Explicit URLs to push")
    args = parser.parse_args()

    target_urls = collect_all_site_urls() if args.all else list(args.urls)
    submit_urls(target_urls)


if __name__ == "__main__":
    main()

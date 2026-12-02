"""Submit newly published URLs to IndexNow (Bing/Yandex) and Baidu Search Console."""

from __future__ import annotations

import os
from urllib.parse import urlparse

import requests

from common import load_config


def submit_urls(urls: list[str]) -> None:
    if not urls:
        print("[seo] No new URLs to submit.")
        return

    config = load_config()
    base_url = config.get("site", {}).get("base_url", "").rstrip("/")
    if not base_url or "example.github.io" in base_url or "your-domain.com" in base_url:
        print("[seo] Skipping submission: please set your real site.base_url in config.yaml first.")
        return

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
            resp = requests.post("https://api.indexnow.org/indexnow", json=payload, timeout=15)
            print(f"[seo] IndexNow response: HTTP {resp.status_code}")
        except Exception as exc:
            print(f"[seo] IndexNow push failed: {exc}")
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
                timeout=15,
            )
            print(f"[seo] Baidu push response ({resp.status_code}): {resp.text}")
        except Exception as exc:
            print(f"[seo] Baidu push failed: {exc}")
    else:
        print("[seo] BAIDU_PUSH_URL not set; skipping Baidu push.")

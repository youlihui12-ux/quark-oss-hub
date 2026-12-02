"""Fetch candidate open-source desktop/utility tools from GitHub API."""

from __future__ import annotations

import base64
import os
import sys
from datetime import datetime, timedelta, timezone
from typing import Any

import requests

from common import (
    SEED_REPOS_PATH,
    infer_platforms,
    load_config,
    load_registry,
    load_yaml,
    slugify,
)

GITHUB_API = "https://api.github.com"
INSTALLER_EXTS = (".exe", ".msi", ".dmg", ".pkg", ".appimage", ".deb", ".apk", ".zip", ".7z")


def _headers() -> dict[str, str]:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "quark-oss-hub-bot/1.0",
    }
    token = os.getenv("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def _get_json(url: str, params: dict[str, Any] | None = None) -> Any:
    resp = requests.get(url, headers=_headers(), params=params, timeout=20)
    resp.raise_for_status()
    return resp.json()


def fetch_repo_bundle(
    repo_full_name: str,
    category: str = "efficiency",
    slug: str | None = None,
    cn_name: str | None = None,
    keywords: list[str] | None = None,
) -> dict[str, Any]:
    """Fetch repository metadata, latest release installer assets, and README excerpt."""
    repo_data = _get_json(f"{GITHUB_API}/repos/{repo_full_name}")

    release_tag = "Latest"
    release_url = f"https://github.com/{repo_full_name}/releases"
    assets: list[dict[str, str]] = []
    try:
        rel = _get_json(f"{GITHUB_API}/repos/{repo_full_name}/releases/latest")
        release_tag = rel.get("tag_name") or "Latest"
        release_url = rel.get("html_url") or release_url
        for item in rel.get("assets", [])[:15]:
            name = item.get("name", "")
            if name.lower().endswith(INSTALLER_EXTS):
                assets.append(
                    {
                        "name": name,
                        "url": item.get("browser_download_url", ""),
                        "size_mb": f"{round((item.get('size', 0)) / (1024 * 1024), 1)} MB",
                    }
                )
    except requests.HTTPError:
        # Some repos publish releases without /latest tag; fallback gracefully
        pass

    readme_excerpt = ""
    try:
        readme_json = _get_json(f"{GITHUB_API}/repos/{repo_full_name}/readme")
        encoded = readme_json.get("content", "")
        if encoded:
            decoded = base64.b64decode(encoded).decode("utf-8", errors="ignore")
            readme_excerpt = decoded[:4000]
    except Exception:
        readme_excerpt = repo_data.get("description") or ""

    repo_name = repo_data.get("name") or repo_full_name.split("/")[-1]
    topics = repo_data.get("topics") or []
    license_info = repo_data.get("license") or {}
    license_name = license_info.get("spdx_id") or license_info.get("name") or "Open Source"

    return {
        "repo": repo_full_name,
        "slug": slug or slugify(repo_name),
        "cn_name": cn_name or repo_name,
        "repo_name": repo_name,
        "category": category,
        "keywords": keywords or topics[:5],
        "description": repo_data.get("description") or "",
        "homepage": repo_data.get("homepage") or "",
        "html_url": repo_data.get("html_url") or f"https://github.com/{repo_full_name}",
        "stars": int(repo_data.get("stargazers_count") or 0),
        "license": license_name,
        "topics": topics,
        "latest_version": release_tag,
        "release_url": release_url,
        "assets": assets[:8],
        "platforms": infer_platforms(assets, topics),
        "readme_excerpt": readme_excerpt,
    }


def select_candidates(limit: int = 2, explicit_repo: str | None = None) -> list[dict[str, Any]]:
    """Pick next unpublished open-source software candidates."""
    registry = load_registry()
    published_repos = {v.get("repo", "").lower() for v in registry.get("published", {}).values()}
    published_slugs = set(registry.get("published", {}).keys())

    if explicit_repo:
        return [fetch_repo_bundle(explicit_repo)]

    seed_cfg = load_yaml(SEED_REPOS_PATH)
    config = load_config()
    pipeline_cfg = config.get("pipeline", {})
    min_stars = int(pipeline_cfg.get("min_stars", 1500))
    max_age_days = int(pipeline_cfg.get("max_repo_age_days", 730))
    cutoff = datetime.now(timezone.utc) - timedelta(days=max_age_days)

    selected: list[dict[str, Any]] = []

    # 1. Consume curated seed repos first
    for item in seed_cfg.get("repos", []):
        if len(selected) >= limit:
            break
        repo = item["repo"]
        slug = item.get("slug") or slugify(repo.split("/")[-1])
        if repo.lower() in published_repos or slug in published_slugs:
            continue
        try:
            bundle = fetch_repo_bundle(
                repo_full_name=repo,
                category=item.get("category", "efficiency"),
                slug=slug,
                cn_name=item.get("cn_name"),
                keywords=item.get("keywords"),
            )
            selected.append(bundle)
            published_repos.add(repo.lower())
            published_slugs.add(slug)
        except Exception as exc:
            print(f"[warn] Failed to fetch seed repo {repo}: {exc}", file=sys.stderr)

    # 2. Fallback to GitHub discovery queries once seed list is exhausted
    if len(selected) < limit:
        for q_item in seed_cfg.get("discovery_queries", []):
            if len(selected) >= limit:
                break
            query = q_item["query"]
            category = q_item.get("category", "efficiency")
            try:
                res = _get_json(
                    f"{GITHUB_API}/search/repositories",
                    params={"q": query, "sort": "stars", "order": "desc", "per_page": 20},
                )
            except Exception as exc:
                print(f"[warn] Discovery query failed ({query}): {exc}", file=sys.stderr)
                continue

            for repo_obj in res.get("items", []):
                if len(selected) >= limit:
                    break
                full_name = repo_obj.get("full_name", "")
                slug = slugify(repo_obj.get("name", ""))
                stars = int(repo_obj.get("stargazers_count") or 0)
                pushed_at = repo_obj.get("pushed_at", "")
                if full_name.lower() in published_repos or slug in published_slugs:
                    continue
                if stars < min_stars:
                    continue
                if pushed_at:
                    pushed_dt = datetime.fromisoformat(pushed_at.replace("Z", "+00:00"))
                    if pushed_dt < cutoff:
                        continue
                try:
                    bundle = fetch_repo_bundle(full_name, category=category, slug=slug)
                    # Only accept real downloadable software with installer assets
                    if not bundle.get("assets"):
                        continue
                    selected.append(bundle)
                    published_repos.add(full_name.lower())
                    published_slugs.add(slug)
                except Exception as exc:
                    print(f"[warn] Skipped discovered repo {full_name}: {exc}", file=sys.stderr)

    return selected


if __name__ == "__main__":
    import json

    items = select_candidates(limit=1)
    print(json.dumps(items, ensure_ascii=False, indent=2))

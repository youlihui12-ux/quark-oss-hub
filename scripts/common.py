"""Shared utilities, path constants, config & frontmatter helpers."""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Any

import yaml

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
CONTENT_DIR = ROOT_DIR / "content" / "tools"
TEMPLATES_DIR = ROOT_DIR / "templates"
STATIC_DIR = ROOT_DIR / "static"
DIST_DIR = ROOT_DIR / "dist"

CONFIG_PATH = ROOT_DIR / "config.yaml"
QUARK_LINKS_PATH = DATA_DIR / "quark_links.yaml"
COLLECTIONS_PATH = DATA_DIR / "collections.yaml"
SEED_REPOS_PATH = DATA_DIR / "seed_repos.yaml"
REGISTRY_PATH = DATA_DIR / "registry.json"
PENDING_PACK_PATH = DATA_DIR / "pending_pack.md"

CN_TZ = timezone(timedelta(hours=8))


def now_cn_date() -> str:
    return datetime.now(CN_TZ).strftime("%Y-%m-%d")


def now_cn_iso() -> str:
    return datetime.now(CN_TZ).strftime("%Y-%m-%dT%H:%M:%S+08:00")


def load_yaml(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def load_config() -> dict[str, Any]:
    return load_yaml(CONFIG_PATH)


def load_quark_links() -> dict[str, Any]:
    return load_yaml(QUARK_LINKS_PATH)


def load_registry() -> dict[str, Any]:
    if not REGISTRY_PATH.exists():
        return {"published": {}, "last_run": ""}
    with REGISTRY_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_registry(registry: dict[str, Any]) -> None:
    REGISTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    registry["last_run"] = now_cn_iso()
    with REGISTRY_PATH.open("w", encoding="utf-8") as f:
        json.dump(registry, f, ensure_ascii=False, indent=2)


def slugify(text: str) -> str:
    slug = text.strip().lower()
    slug = re.sub(r"[^a-z0-9\-]+", "-", slug)
    slug = re.sub(r"-{2,}", "-", slug).strip("-")
    return slug or "tool"


def parse_frontmatter(raw: str) -> tuple[dict[str, Any], str]:
    """Parse YAML frontmatter delimited by --- lines."""
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", raw, re.DOTALL)
    if not match:
        return {}, raw
    meta = yaml.safe_load(match.group(1)) or {}
    body = match.group(2).strip()
    return meta, body


def dump_frontmatter(meta: dict[str, Any], body: str) -> str:
    fm = yaml.safe_dump(
        meta,
        allow_unicode=True,
        sort_keys=False,
        default_flow_style=False,
        width=120,
    ).strip()
    return f"---\n{fm}\n---\n\n{body.strip()}\n"


def infer_platforms(assets: list[dict[str, str]], topics: list[str]) -> list[str]:
    found: list[str] = []
    haystack = " ".join([a.get("name", "").lower() for a in assets] + [t.lower() for t in topics])
    checks = [
        ("Windows", [".exe", ".msi", "win64", "win32", "windows"]),
        ("macOS", [".dmg", ".pkg", "macos", "darwin", "osx", "apple-silicon"]),
        ("Linux", [".appimage", ".deb", ".rpm", "linux"]),
        ("Android", [".apk", "android"]),
        ("iOS", [".ipa", "ios"]),
    ]
    for label, patterns in checks:
        if any(p in haystack for p in patterns):
            found.append(label)
    return found or ["Windows", "macOS"]

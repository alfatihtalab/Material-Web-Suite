from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

from .models import NavItem, SiteConfig, ThemeConfig


def load_yaml(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as file:
        data = yaml.safe_load(file) or {}
    if not isinstance(data, dict):
        raise ValueError(f"Expected mapping at {path}")
    return data


def load_site_config(path: Path) -> SiteConfig:
    data = load_yaml(path)
    theme_data = data.get("theme", {}) or {}
    theme = ThemeConfig(
        name=theme_data.get("name", "material"),
        accent=theme_data.get("accent", "indigo"),
        logo_text=theme_data.get("logo_text", data.get("site_name", "Material Web")),
        announcement=theme_data.get("announcement"),
        enable_search=bool(theme_data.get("enable_search", True)),
        enable_theme_toggle=bool(theme_data.get("enable_theme_toggle", True)),
    )
    nav = [NavItem(title=item["title"], url=item["url"]) for item in data.get("nav", [])]
    return SiteConfig(
        site_name=data["site_name"],
        site_tagline=data.get("site_tagline", ""),
        site_description=data.get("site_description", ""),
        site_url=data.get("site_url", "http://127.0.0.1:8000"),
        theme=theme,
        nav=nav,
        social=data.get("social", {}),
        footer_columns=data.get("footer_columns", []),
    )

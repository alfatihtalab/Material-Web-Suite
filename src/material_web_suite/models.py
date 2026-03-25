from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass(slots=True)
class NavItem:
    title: str
    url: str


@dataclass(slots=True)
class ThemeConfig:
    name: str = "material"
    accent: str = "indigo"
    logo_text: str = "Material Web"
    announcement: str | None = None
    enable_search: bool = True
    enable_theme_toggle: bool = True


@dataclass(slots=True)
class SiteConfig:
    site_name: str
    site_tagline: str
    site_description: str
    site_url: str
    theme: ThemeConfig = field(default_factory=ThemeConfig)
    nav: list[NavItem] = field(default_factory=list)
    social: dict[str, str] = field(default_factory=dict)
    footer_columns: list[dict[str, Any]] = field(default_factory=list)


@dataclass(slots=True)
class Page:
    source_path: Path
    title: str
    slug: str
    template: str
    description: str
    meta: dict[str, Any]
    markdown_body: str
    html_body: str
    url: str
    output_path: Path

    @property
    def search_text(self) -> str:
        return " ".join(
            part for part in [self.title, self.description, self.markdown_body] if part
        )

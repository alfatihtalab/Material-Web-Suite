from __future__ import annotations

import json
import re
import shutil
from dataclasses import asdict
from pathlib import Path
from typing import Any

import markdown
import yaml
from jinja2 import Environment, FileSystemLoader, select_autoescape

from .config import load_site_config
from .models import Page, SiteConfig

FRONT_MATTER_PATTERN = re.compile(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", re.DOTALL)


class SiteBuilder:
    def __init__(self, project_root: Path) -> None:
        self.project_root = project_root
        self.content_dir = project_root / "content"
        self.templates_dir = project_root / "templates"
        self.assets_dir = project_root / "assets"
        self.output_dir = project_root / "site"
        self.site_config = load_site_config(self.content_dir / "site.yml")
        self.environment = Environment(
            loader=FileSystemLoader(str(self.templates_dir)),
            autoescape=select_autoescape(["html", "xml"]),
            trim_blocks=True,
            lstrip_blocks=True,
        )
        self.environment.filters["tojson_pretty"] = lambda value: json.dumps(value, indent=2)

    def build(self) -> None:
        self._prepare_output_dir()
        pages = self._load_pages()
        self._copy_assets()
        self._render_pages(pages)
        self._write_search_index(pages)

    def _prepare_output_dir(self) -> None:
        if self.output_dir.exists():
            shutil.rmtree(self.output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def _copy_assets(self) -> None:
        if not self.assets_dir.exists():
            return
        destination = self.output_dir / "assets"
        shutil.copytree(self.assets_dir, destination, dirs_exist_ok=True)

    def _load_pages(self) -> list[Page]:
        pages_dir = self.content_dir / "pages"
        pages: list[Page] = []
        md = markdown.Markdown(extensions=["extra", "admonition", "tables", "toc"])
        for source_path in sorted(pages_dir.rglob("*.md")):
            frontmatter, body = self._parse_front_matter(source_path.read_text(encoding="utf-8"))
            slug = frontmatter.get("slug") or ("" if source_path.stem == "index" else source_path.stem)
            output_path = self.output_dir / slug / "index.html" if slug else self.output_dir / "index.html"
            url = "/" if not slug else f"/{slug}/"
            html_body = md.reset().convert(body)
            page = Page(
                source_path=source_path,
                title=frontmatter.get("title", source_path.stem.replace("-", " ").title()),
                slug=slug,
                template=frontmatter.get("template", "page-default.html"),
                description=frontmatter.get("description", ""),
                meta=frontmatter,
                markdown_body=body,
                html_body=html_body,
                url=url,
                output_path=output_path,
            )
            pages.append(page)
        return pages

    def _render_pages(self, pages: list[Page]) -> None:
        for page in pages:
            template = self.environment.get_template(page.template)
            page.output_path.parent.mkdir(parents=True, exist_ok=True)
            page.output_path.write_text(
                template.render(
                    site=self.site_config,
                    page=page,
                    pages=pages,
                    navigation=self.site_config.nav,
                    active_url=page.url,
                    year=2026,
                ),
                encoding="utf-8",
            )

    def _write_search_index(self, pages: list[Page]) -> None:
        index = [
            {
                "title": page.title,
                "url": page.url,
                "description": page.description,
                "content": page.search_text,
            }
            for page in pages
        ]
        index_path = self.output_dir / "assets" / "search-index.json"
        index_path.parent.mkdir(parents=True, exist_ok=True)
        index_path.write_text(json.dumps(index, indent=2), encoding="utf-8")

    @staticmethod
    def _parse_front_matter(raw_text: str) -> tuple[dict[str, Any], str]:
        match = FRONT_MATTER_PATTERN.match(raw_text)
        if not match:
            return {}, raw_text
        frontmatter_raw, body = match.groups()
        data = yaml.safe_load(frontmatter_raw) or {}
        if not isinstance(data, dict):
            raise ValueError("Front matter must be a mapping")
        return data, body.strip()


def build_site(project_root: Path) -> None:
    SiteBuilder(project_root=project_root).build()

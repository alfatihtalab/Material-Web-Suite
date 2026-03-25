# Material Web Suite Guide

## Purpose

This repository is a website-focused alternative to a docs theme workflow. The visual direction is influenced by the premium, product-like treatment seen around the Material for MkDocs homepage and its documented customization approach, including custom page templates and extra assets.

## What is included

- A Python static-site builder
- A Material-inspired default homepage
- Product, pricing, company, and content-page templates
- A responsive navigation system
- Theme toggle and search overlay
- Example content for local testing

## Local usage

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
material-web build
material-web serve
```

## Customizing pages

Each page is a Markdown file with YAML front matter.

Example:

```yaml
---
title: Product template
template: page-product.html
description: Product page description.
---
```

The `template` field selects the Jinja template. Additional front-matter keys are available inside that template through `page.meta`.

## Best-practice UI/UX principles used here

- strong headline hierarchy,
- narrow readable text widths,
- obvious primary and secondary actions,
- consistent card padding and radius,
- restrained color usage with one clear accent,
- responsive layouts that collapse cleanly.

## Extending the system

You can add more templates by creating a new HTML file in `templates/` and referencing it from a page front matter block.

You can also:

- add more CSS tokens or color themes,
- add a blog or portfolio template,
- add page scaffolding commands,
- add image assets to `assets/media/`.

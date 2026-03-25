# Material Web Suite

A Python static-site starter for polished marketing and product websites.

It is inspired by the visual confidence of the Material for MkDocs homepage and customization model, but it is purpose-built for websites rather than documentation. Material for MkDocs supports custom landing pages and theme extension through templates and extra assets, which informed the design direction used here.

## Features

- Material-inspired default homepage for product websites
- Multiple page templates: home, product, pricing, company, content
- Python CLI for build and local serve
- Jinja templates + Markdown content + YAML front matter
- Theme toggle and lightweight client-side search
- Clean generated static output for local testing or deployment

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip3 install -e .
material-web build
material-web serve
```

Open `http://127.0.0.1:8000`.

## Structure

```text
material-web-suite/
├── assets/
├── content/
├── docs/
├── src/material_web_suite/
├── templates/
└── site/
```

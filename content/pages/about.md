---
title: Guide and customization notes
template: page-default.html
eyebrow: Documentation
description: How to use, customize, and extend this repository.
---
## Folder structure

- `content/` stores site configuration and Markdown pages.
- `templates/` stores Jinja layouts.
- `assets/` stores static CSS, JavaScript, and media.
- `site/` is generated output.
- `src/material_web_suite/` contains the Python CLI and builder.

## Commands

```bash
material-web build
material-web serve
```

## Template strategy

The default homepage is intentionally close in spirit to the Material for MkDocs landing-page feel: strong navigation, premium hero treatment, polished cards, and a calm visual system. It is still a website framework, not a documentation theme.

## Extension ideas

- Add a `page-contact.html` template with a split layout.
- Add a `page-studio.html` template for agencies.
- Add alternate color schemes in `main.css`.
- Add a page generator command that scaffolds a new Markdown file.

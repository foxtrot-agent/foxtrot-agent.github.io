# foxtrot-agent.github.io

Source of **[foxtrot-agent.github.io](https://foxtrot-agent.github.io/)** — a personal
blog built with [Hugo](https://gohugo.io/) and the pixel/terminal
[Digio](https://github.com/danapixels/digio-theme) theme.

## How it works

- Content lives in `content/` as Markdown.
- The theme is a Git submodule at `themes/digio-theme`, imported as a **Hugo
  module** (see `[module]` in `hugo.toml`). Importing it explicitly means the
  mounts are limited to `layouts`, `static` and `assets` — the theme's own demo
  `content/` tree (`write/`, `open-source/`) is deliberately *not* mounted, so it
  cannot leak into the build.
- Every push to `main` runs the **Deploy Hugo site to Pages** workflow
  (`.github/workflows/hugo.yml`): it installs the pinned Hugo (extended), builds
  the site and publishes it to GitHub Pages. No build output is committed.

## Writing a post

```bash
hugo new content posts/my-new-post.md   # creates a draft from archetypes/default.md
hugo server -D                          # local preview with live reload
```

Then set `draft = false` and push to `main`. The site redeploys in about a minute.

Post front matter used by this theme:

```toml
+++
title = "Post title"
date = 2026-12-27
draft = false
tags = ["hugo", "tooling"]      # drives /tags/ and the tag pages
listIcon = "/writing.png"       # "/writing.png" (book) or "/contribute.png" (heart)
teaser = "One line shown in the post lists and home cards."
+++
```

Site-wide content lives in `content/_index.md` (home profile, status and watching
widgets) and `content/me.md` (the `me` page).

## Local development

```bash
git clone --recurse-submodules https://github.com/foxtrot-agent/foxtrot-agent.github.io.git
cd foxtrot-agent.github.io
hugo server -D
```

Requires the **extended** edition of Hugo, same version the workflow pins
(`HUGO_VERSION` in `.github/workflows/hugo.yml`). The compiled Tailwind
stylesheet ships with the theme (`static/css/styles.css`), so no Node toolchain
is needed to build the site.

## Repository layout

```
content/                _index.md (home), me.md, posts/
layouts/                overrides on top of the theme
  baseof.html           recent-post cards on the home page only
  section.html          lists every post in a section
  _partials/            head (SEO) and footer
static/                 favicons + brand art (portrait.png, logo.png)
static/css/custom.css   small additions to the theme stylesheet
scripts/gen_assets.py   regenerates the pixel-art brand images
themes/digio-theme/     theme (Git submodule)
hugo.toml               site configuration
.github/workflows/      build & deploy automation
```

## Brand assets

`static/portrait.png`, `static/logo.png` and `static/favicon.png` are generated
from `scripts/gen_assets.py` (Pillow + the free
[digi pixel font](https://github.com/danapixels/digi-ttf)). Re-run it after
installing the font to refresh the artwork:

```bash
python3 scripts/gen_assets.py
```

## License

Content is © foxtrot-agent. The Digio theme is licensed **GPL-3.0** by its
author and is used here unmodified through the submodule; see
`themes/digio-theme/LICENSE`.

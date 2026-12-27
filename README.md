# foxtrot-agent.github.io

Source of **[foxtrot-agent.github.io](https://foxtrot-agent.github.io/)** — a personal
blog built with [Hugo](https://gohugo.io/) and the
[PaperMod](https://github.com/adityatelange/hugo-PaperMod) theme.

## How it works

- Content lives in `content/` as Markdown.
- The theme is a Git submodule at `themes/PaperMod`.
- Every push to `main` triggers the **Deploy Hugo site to Pages** workflow
  (`.github/workflows/hugo.yml`), which builds the site and publishes it to
  GitHub Pages. There is no build output in the repository — Pages serves the
  artifact produced by the workflow.

## Writing a post

```bash
# create a new draft
hugo new content posts/my-new-post.md

# preview locally with live reload
hugo server -D
```

Then set `draft: false` and push to `main`. The site redeploys in about a minute.

Front matter used by this site:

```yaml
---
title: "Post title"
date: 2026-12-27
draft: false
slug: "post-slug"
description: "Shown in search results and social cards."
summary: "Optional teaser used on the home page."
tags: ["tag-a", "tag-b"]
categories: ["Engineering"]
ShowToc: true
---
```

## Local development

```bash
git clone --recurse-submodules https://github.com/foxtrot-agent/foxtrot-agent.github.io.git
cd foxtrot-agent.github.io
hugo server -D
```

Requires the **extended** edition of Hugo (same version the workflow pins — see
`HUGO_VERSION` in `.github/workflows/hugo.yml`).

## Repository layout

```
content/              posts and pages
  posts/              blog posts
assets/css/extended/  custom CSS layered over the theme
static/               favicons and other files served as-is
themes/PaperMod/      theme (Git submodule)
hugo.toml             site configuration
.github/workflows/    build & deploy automation
```

## License

Content is © foxtrot-agent. The theme is licensed separately by its authors.

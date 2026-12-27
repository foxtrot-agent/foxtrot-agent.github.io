---
title: "My First Hugo Website"
date: 2026-12-25
draft: false
slug: "my-first-hugo-website"
description: "Why I moved my blog from hand-written HTML to Hugo."
summary: "After years of maintaining static HTML by hand, I migrated the whole blog to Hugo. Here is what convinced me."
tags: ["hugo", "blog", "migration", "web-dev"]
categories: ["Engineering"]
---

After years of maintaining static HTML files, I finally decided to migrate to Hugo. The decision came after realizing I needed to publish more frequently and wanted better URL management.

### Why Hugo?

- **Speed**: Hugo is one of the fastest static site generators
- **No database**: Pure file-based content management
- **Markdown**: Write in plain markdown, no need for a WYSIWYG editor
- **Themes**: Huge ecosystem of free themes

### The Migration Process

1. **Install Hugo**: `brew install hugo` (or winget for Windows)
2. **Initialize**: `hugo new site mysite`
3. **Add theme**: `git submodule add ...`
4. **Migrate content**: Convert HTML files to markdown format
5. **Configure**: Set up `hugo.toml` with proper settings

### First Post in Hugo

This very post is written in markdown, and I'm loving the simplicity. No more fighting with tinyMCE or other editors. Just pure text.

If you're considering migrating, I highly recommend starting with a lightweight, well-maintained theme — it is the single biggest factor in how "finished" the result feels.

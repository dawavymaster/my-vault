> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "StyLua"
tags: [tool, source/repo]
url: https://github.com/JohnnyMorganz/StyLua
category: "formatter"
stars: 2322
pushed_at: 2026-10-12
status: active
license: MPL-2.0
checked: 2026-10-24
---

# StyLua

Fast opinionated formatter for Lua and Luau.

## Facts (checked 2026-10-24)

- Repo or page: https://github.com/JohnnyMorganz/StyLua
- Stars: 2322 · Last push: 2026-10-12 · Status: active · License: MPL-2.0

## Claude can use it?

- Verdict: CLI-usable
- `stylua src/`, `stylua --glob '**/*.luau' -- src`. Build with `cargo install stylua --features luau`; the default build is Lua 5.1 only. Rewrites files in place: commit first.
- Checked from the README on 2026-10-24. Not run here.

## Safety

none beyond installing the binary; rewrites files in place, so use version control

## Related

- [[Tools Hub]]

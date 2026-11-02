> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Zap"
tags: [tool, source/repo]
url: https://github.com/red-blox/zap
category: "networking (code generator)"
stars: 190
pushed_at: unknown
status: unknown
license: MIT
checked: 2026-10-25
---

# Zap

Fast networking code generator for Roblox remotes with typed events. Alternative to hand-written RemoteEvent wiring; compare with [[Tool - blink]].

## Facts (checked 2026-10-25)

- Repo: https://github.com/red-blox/zap
- Stars: 190 (read from the repo page) · License: MIT · Last push: unknown

## Claude can use it?

- **Verdict:** unclear. It is a code generator. Check the README for the exact CLI command before relying on it. Not run here.

## Safety

- Review the generated Luau before use. Remotes are a server-trust boundary: validate every argument on the server (see the vault's Roblox security notes).
- Pin a release version.

## Left out on purpose (from the same search)

- InputContextHandler: 1 star, 9 commits, single author.
- ParallelPath: 0 stars, new, single author.
- Pooler: 5 stars.
- LocalAudio: 8 stars, hard-codes a ReplicatedStorage path.
- RX-Camera: no license.

## See also

- [[Tool - blink]]


## Related

- [[Tools Hub]]

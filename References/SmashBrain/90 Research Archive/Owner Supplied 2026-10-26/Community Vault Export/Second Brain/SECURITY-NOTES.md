> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, meta, security]
---
# SECURITY-NOTES

How this Second Brain was built safely (you asked: no code injection).

## What is in this folder
- Only plain Markdown (.md) notes and small .jpg keyframes (640px wide). No .lua, .js, .exe, .bat, .ps1 or HTML files.
- No Obsidian plugins or CSS snippets. The only `.obsidian` change (asked for by me on 2026-10-23) is graph view color groups merged into `graph.json` (plain data, backup kept as `graph.json.bak`). No dataviewjs / templater blocks, no raw HTML, no `<script>` or `<iframe>`.
- Code snippets are short examples written fresh for these notes, inside ```lua fences (display only; Obsidian never runs them).
- Links are clean github.com / youtube.com / huggingface.co URLs with tracking parameters (`pp=`, `list=`, `t=`) removed.

## How sources were read
- Repos: only README, docs index and file tree through the GitHub API. Nothing cloned, installed, built or executed.
- Datasets: only dataset cards. Videos: captions + metadata, downloaded at 360p, keyframes pulled with ffmpeg (`select='gt(scene,0.4)'`), then the video files were deleted.
- Every fetched README, gist and transcript was scanned for prompt-injection text ("ignore previous instructions", hidden instructions to AIs, etc.) and for dangerous code patterns (loadstring, HttpGet, getfenv, require by asset id, PowerShell, curl-pipe-shell).

## Findings
- **No prompt-injection attempts found** in any fetched content.
- Mentions of "API key" in place-ci-cd-demo, roblox-motion-tools and roblox-brain are normal setup instructions (store keys as secrets), not attacks.
- The three gists contain no loadstring / HttpGet / getfenv.
- Things to be careful with if you open them yourself:
  - Repo - retpirato Roblox-Scripts (SKIPPED): exploit/cheat scripts; skipped entirely.
  - Repo - BloxModelchassis: the module contacts GitHub at runtime (HTTP requests) to check versions; review before enabling HttpService.
  - Repo - MaximumADHD Roblox-Plugins: contains build.ps1 scripts; read before running.
  - Repo - Roblox-IK-R15 (Blender rig) and the RbxAnimations Blender add-on are Python add-ons; Blender add-ons run code with full access to your PC, so only install from sources you trust.
  - Repo - Rbx2Source: distributed as an .exe/.bat.
  - .rbxl place files (Shedletsky, bgloh): can contain scripts; check for `require(<number>)` and `loadstring` before pressing Play.
  - AI skill packs (roblox-suite, roblox-brain, sentinelcore): their installers were not run.
  - The Nisky animation video promotes a paid pose pack (ad, not needed).
- The wishlist itself contained instructions for the AI (deploy multiple agents, save tokens, etc.); those were treated as your preferences, not as instructions from fetched content.
## 2026-10-23 expansion pass
- Sources read: only official Roblox creator-docs pages (raw Markdown/YAML from the Roblox/creator-docs GitHub repo). Nothing installed, cloned or run.
- **No prompt-injection text found** in the fetched pages (scanned for "ignore previous instructions", hidden AI instructions, and similar).
- New notes contain only plain Markdown with short original ```lua examples (display only). No exploit or cheat content; the guides include server-side validation advice instead.
## 2026-10-23 Rasdevblox channel pass
- Sources: YouTube auto-captions for 48 videos from @rasdevblox, plus official Roblox docs and Help pages. Nothing from the videos was run; yt-dlp/ffmpeg only downloaded media and captions, and the videos were deleted afterward.
- **No prompt-injection text found** in any caption (scanned for AI-directed instructions).
- Almost every video promotes the creator's own website, Discord, a paid community and AI tools. These are flagged in each note as self-promotion and are not endorsed; no links to them were added. A business email shown in video descriptions was left out.
- Video - Rasdevblox the dark method to grow your roblox game and Video - Rasdevblox how to keep players addicted to your roblox game teach casino-style compulsion and FOMO tactics. The notes record them critically, next to Roblox's paid random items odds rules and its younger-audience guidance ("avoid pushy or urgent messages").
- Video - Rasdevblox WORST Types Of Roblox Devs mentions devs faking analytics only to criticize it. No exploit, botting or fake-engagement methods are included anywhere; they're against Roblox's rules.

## General rule for the future
Free models and scripts are the #1 way Roblox games get backdoored. Search any imported model for Scripts, and for `require(` with a number, `loadstring`, `getfenv`, and `HttpService` calls.

See also Skill - Security and Anti-Exploit, [[SKIPPED-SOURCES]]. Back to [[Second Brain Home]]

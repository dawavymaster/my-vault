> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# AI Roblox workflow from a YouTube transcript (owner, 2026-10-10)

Summary of a creator's Claude Code workflow the owner sent, and what we take from it.

- Skills per discipline (code, UI, map, VFX, sound, animation, 3D models) with tested scripts inside; every failure becomes a written rule so it never repeats. -> We build our own: roblox-ui-checker, roblox-map-checker (2026-10-10), more to follow.
- Roblox Studio's built-in MCP (play-mode tools) + code lives in files synced with Rojo; game rules as plain-number modules testable OUTSIDE Studio; four checks before Studio: Rojo build, tests, linter (selene), formatter (StyLua). -> Would cut our Studio crashes (pure tests run locally with Lune). Needs the owner's OK to install Rojo/Lune/Selene/StyLua (open-source GitHub tools).
- Images: Cloudflare Workers AI (FLUX schnell, free tier) for icons/art. Needs a free Cloudflare account + API token from the owner.
- 3D: image -> mesh with an open-source MIT model (Hi3DGen-style) on Kaggle's free GPU (30 h/week), then Blender decimates (~600k -> 6-10k tris) and bakes detail into a texture; hard-edged props built directly in Blender; Open Cloud uploads. Needs a free Kaggle account + API token. Check model licences.
- UI from one spec -> preview image + UI file + builder script; "depth stack" on every panel/button (blue-shifted shadow, gradient face, top lift, same-thickness outline); checker at 4 screen sizes (thumb-size taps, no touching, centred within 1.5 px, min text size, no stray frames). Train the style on top games' UI.
- Maps: measurable checks with raycasts + real movement numbers (floating parts, unstandable tops, unreachable/should-not-reach spots, pits, sight lines, overlaps, uneven rings, short falls); meshes instead of plain parts; tri budgets checked before import.
- VFX: harvest free toolbox VFX packs into classified building blocks, combine; "phase freeze" (fire, wait, freeze particles, screenshot start/middle/end). Scan packs for scripts (code-injection rule).
- Sound: a classified library of existing sounds combined (API upload limits).
- Animation: poses as data -> Blender R15 animation -> contact sheet reviewed.

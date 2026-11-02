> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-roblox-api
source: "Google Drive folder 'aihivemind' (brain/roblox_api), imported 2026-10-23, scrubbed"
---
# Highlight Instance (Outlines and Fills)
Skills: [[skill_roblox_api]] (+ [[skill_vfx_particles]], [[skill_ui_gui]])
Source: `roblox-docs/ui/highlighting-objects/`
- Insert a Highlight under a Model or BasePart (or set Adornee). It draws a fill over the object plus an outline.
- FillColor + FillTransparency: 0 = solid silhouette, 0.5 = tinted, 1 = no fill (outline only).
- OutlineColor + OutlineTransparency: 0 = crisp edge, 1 = no outline.
- DepthMode = AlwaysOnTop shows through walls (wallhack/ally markers); Occluded hides parts behind geometry.
- Yellow outline only = "you can interact"; full fill = "selected/x-ray".
- Engine limit: about 31 Highlights rendered at once, so add/remove them dynamically (e.g. only for the nearest item).
- Toggle `Enabled` instead of destroying for hover effects.
- HSP: faint outline (OutlineTransparency 0.6, FillTransparency 1, Occluded) on pickup items; AlwaysOnTop red for the monster during a scare/reveal.
Related: [[d_buttons_world_guis_prompts]] · [[horror_lighting_moods]]

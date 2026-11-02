> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/1ForeverHD/TopbarPlus"
---
# Repo - TopbarPlus

**Source:** https://github.com/1ForeverHD/TopbarPlus

## What it is
Make topbar icons (buttons in the top bar) with labels, captions, dropdowns, menus and themes. v3.5.0, by ForeverHD (HD Admin). Docs at nanoblox.com/topbarplus.

## Key concepts and lessons
- Get it from the Creator Store, Wally or the Releases .rbxm and put it in ReplicatedStorage.
- Chainable API: `Icon.new():setLabel():setImage():setDropdown{}`.
- Use for Shop / Settings / Inventory buttons that match Roblox's own UI.

## APIs and patterns
- Icon.new(), :setLabel, :setImage, :setCaption, :setDropdown, :bindEvent

## Snippet (written for this vault, not copied)
```lua
local Icon = require(ReplicatedStorage.TopbarPlus.Icon)
Icon.new():setLabel("Shop"):setCaption("Open the shop")
```

## Skills
- Skill - UI and GUI

## Related
- [[Repo - Fusion]]
- [[Repo - Cmdr]]

## In my existing vault
- Roblox Topbar
- UI and UX

Back to Second Brain Home

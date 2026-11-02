> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Thumb Zones

Thumb zones are the screen areas a player's thumbs can reach comfortably while holding a phone in landscape; layout should put frequent actions there and rare ones elsewhere.

- **Landscape grip:** both thumbs rest near the bottom corners. The easiest reach is the lower-left and lower-right arcs; the top centre is the hardest.
- **Already taken:** Roblox's default thumbstick (bottom-left) and jump button (bottom-right). Do not put your buttons under them.
- **Conventions:**
  - Main action buttons (attack, collect, sell) just above or beside the jump button on the right.
  - Menu buttons (shop, pets, rebirth) in a column on the left edge, mid-height.
  - Read-only info (currency, quests) at the top, where reaching is not needed.
- **Gotchas:**
  - Tablets are held differently and have larger reach gaps; test them too.
  - Portrait-locked games flip the rules: bottom centre is easiest.
  - Custom mobile buttons can be made with ContextActionService `BindAction(..., true)`, which positions them near the jump button.

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[Mobile UI Design]] · [[Touch Target Size]] · [[Simulator HUD Layout]] · [[GuiInset and Safe Areas]]

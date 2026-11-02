> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-ui-gui
source: "Google Drive folder 'aihivemind' (brain/ui_gui), imported 2026-10-23, scrubbed"
---
# TopbarPlus Topbar Icons
Skills: [[skill_ui_gui]] (+ [[skill_hud_design]])
Source: `1ForeverHD/TopbarPlus/docs/api.md, features.md, installation.md`
- Adds buttons next to Roblox's topbar that match the native look (v3 matches new Roblox topbar). Client-only.
- Install: package model or `.rbxm` into ReplicatedStorage; or Wally. Don't edit its code (breaks package link/updates).
- Chainable API: `Icon.new():setImage(id):setLabel("Shop"):align("Right"):bindToggleItem(shopFrame)`.
- `bindToggleItem(gui)` shows/hides a frame when icon is selected; `bindToggleKey(Enum.KeyCode.B)` adds a hotkey; `setCaption("Shop")` shows hover tip.
- Per-state looks: most setters take iconState ("Selected"/"Deselected"), e.g. different image when open.
- `setDropdown({icons})` for a vertical list, `setMenu({icons})` for a horizontal expand, `setFixedMenu` always open.
- `notify()` shows a stacking red badge (new items, unread quests). `oneClick(true)` = button that never stays selected.
- `setCloseOnOutsideClick`, `setDestroyOnRespawn(false)` for persistent icons; `modifyTheme` for colors/corners.
- Overflow + gamepad/console navigation are handled for you.
- HSP: one Right-aligned "Settings" icon + "Shop" with notice badge; keep topbar to 2-3 icons.
Related: [[k_library_picker_map]] · [[a_simulator_hud_layout]] · [[h_cross_platform_accessible_ui]]

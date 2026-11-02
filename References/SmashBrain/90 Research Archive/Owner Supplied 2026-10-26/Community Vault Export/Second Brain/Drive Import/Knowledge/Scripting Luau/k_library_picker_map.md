> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-scripting-luau
source: "Google Drive folder 'aihivemind' (brain/scripting_luau), imported 2026-10-23, scrubbed"
---
# Roblox Library Picker (which lib for which job)
Skills: [[skill_scripting_luau]] (+ [[skill_studio_workflow]], [[skill_ui_gui]])
Source: `Sleitnick/Knit, Quenty/NevermoreEngine, dphfox/Fusion, Roblox/react-lua, Roblox/dash, MadStudioRoblox/ProfileStore, evaera/Cmdr, 1ForeverHD/TopbarPlus, AlexanderLindholt/TweenPlus, Roblox/jest-roblox`
- Game structure: plain ModuleScripts with Init/Start (no framework) is now the default advice. Knit is ARCHIVED (author says modules already do services; Knit hurts types/intellisense). Don't start new games on Knit.
- Big shared codebase: Nevermore (ServiceBag + Maid + Binder + Rx). Powerful but heavy; uses string `require("Name")` via its loader.
- Player data: ProfileStore (session locking, autosave every 300s, Mock store for tests). Successor of ProfileService.
- Reactive UI: Fusion (Luau-native, scopes, springs) for small/medium teams; React Luau (Roblox's React 17 port, hooks) for big apps or React devs.
- Topbar buttons: TopbarPlus (`Icon.new():setLabel()...` chainable, dropdowns, menus, console support).
- Admin/debug console: Cmdr (typed args, autocomplete, server BeforeRun hooks for permission).
- Tweens beyond TweenService (Pivot/Scale/attributes, Bezier, Oklab colors, replicated server tweens): Tween+.
- Table utils (map/filter/groupBy/debounce/throttle/pretty): Roblox `dash` (rotriever) - often a few lines of your own code is enough.
- Tests: Jest Roblox (`describe/it/expect`, `.spec.luau`), runs in Studio or Open Cloud Luau Execution.
- Networking: any lib is just a wrapper on RemoteEvent/UnreliableRemoteEvent/RemoteFunction; whatever you pick, add runtime type checks on the server.
- HSP: plain modules + ProfileStore + TopbarPlus + Cmdr (gated) is enough; skip big frameworks.
Related: [[k_service_lifecycle_patterns]] · [[k_maid_binder_cleanup]] · [[k_profilestore_player_data]] · [[k_reactive_ui_fusion_react]] · [[f_core_scripting_patterns]]
Linked from: [[k_cmdr_admin_console]] · [[k_rojo_wally_project_setup]] · [[k_topbarplus_icons]]

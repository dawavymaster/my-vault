> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-roblox-api
source: "Google Drive folder 'aihivemind' (brain/roblox_api), imported 2026-10-23, scrubbed"
---
# Client Basics: Input, Text Filtering, Loading Screens, Teams
Skills: [[skill_roblox_api]] (+ [[skill_ui_gui]] [[skill_hud_design]])
Source: `creator-docs/content/en-us/input/{index,mouse-and-keyboard,gamepad,mobile}.md, ui/text-filtering.md, players/{loading-screens,teams}.md`
- UserInputService.InputBegan(input, gameProcessed): skip when gameProcessed (typing in chat/TextBox).
- Mouse: MouseIconEnabled = false to hide; MouseBehavior LockCenter/LockCurrentPosition for shooters, reset to Default for menus.
- Gamepad defaults: ButtonA jump/confirm, ButtonB back, Thumbstick1 move, Thumbstick2 camera, L2/R2 aim/fire. Haptics via HapticEffect (Type e.g. GameplayExplosion):Play().
- Any player-written or generated text shown to others: server TextService:FilterStringAsync(text, userId) -> GetNonChatStringForBroadcastAsync (everyone) or GetNonChatStringForUserAsync (one viewer). Also filter stored names (pets) when loading. Wrap in pcall.
- Loading screen: LocalScript in ReplicatedFirst, parent your ScreenGui to PlayerGui, call ReplicatedFirst:RemoveDefaultLoadingScreen(), wait game.Loaded if not game:IsLoaded(), then fade out.
- Teams: Team objects in Teams service with unique TeamColor; untick AutoAssignable for special teams; SpawnLocation Neutral = false + matching TeamColor for team spawns.
Related: [[g_input_action_system]] · [[b_input_prompts_platform]] · [[h_cross_platform_accessible_ui]]

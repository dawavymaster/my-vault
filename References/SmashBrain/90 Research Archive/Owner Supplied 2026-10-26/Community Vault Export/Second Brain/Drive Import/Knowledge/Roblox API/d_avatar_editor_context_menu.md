> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-roblox-api
source: "Google Drive folder 'aihivemind' (brain/roblox_api), imported 2026-10-23, scrubbed"
---
# AvatarEditorService and Avatar Context Menu
Skills: [[skill_roblox_api]] (+ [[skill_avatar_characters]])
Source: `roblox-docs/avatar/avatar-editor-service/`, `avatar/context-menu/`, `avatar/avatar-iec/`
- AvatarEditorService lets a game read and change the player's avatar but each step shows a Roblox prompt: Access Items, Equip Avatar with Items, Save Avatar Character (outfit).
- Always handle Cancel results; never assume permission.
- Avatar Context Menu (click another player): sections are name header (A), action list (B), single action (C).
- Customize via StarterGui:SetCore("AvatarContextMenuTheme", {...}) for colors, fonts, images; add actions with "AddAvatarContextMenuOption".
- A user selector carousel lets clicker pick among overlapping players.
- In-experience avatar creation: PromptCreateAvatarAsync with a creation token; player leaves to Avatar Creator after a confirm dialog.
Related: [[d_avatar_setup_tool]] · [[d_buttons_world_guis_prompts]]

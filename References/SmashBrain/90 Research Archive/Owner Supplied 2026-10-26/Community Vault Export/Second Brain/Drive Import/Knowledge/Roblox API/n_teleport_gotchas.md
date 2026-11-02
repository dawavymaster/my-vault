> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-roblox-api
source: "Google Drive folder 'aihivemind' (brain/roblox_api), imported 2026-10-23, scrubbed"
---
# Teleport Gotchas
Skills: [[skill_roblox_api]] (+ [[skill_game_design]])
Source: `nonlooped/roblox-suite/roblox-teleport/SKILL.md`
- Teleport = new character in new server; save to DataStore and reload, never carry live state.
- Finish critical saves before calling TeleportAsync; BindToClose on source can race.
- Max 50 players per TeleportAsync call; batch larger groups.
- Group teleports only within the same universe.
- Default loading message gone, `CustomizedTeleportUI` dead: use `TeleportService:SetTeleportGui` / ReplicatedFirst loading screen.
- Follow friend: `player.FollowUserId` -> `GetPlayerPlaceInstanceAsync` -> `TeleportToPlaceInstance` (fails for reserved servers; returns JobId not access code).
- Console with cross-play off can split one reserved server into several sharing PrivateServerId.
- HSP lobby -> forest: reserved server per party, pass round settings via TeleportOptions:SetTeleportData (treat as untrusted).
Related: hsp_lobby (not imported) · [[f_rounds_teams_loop]] · [[n_datastore_rules_gotchas]]

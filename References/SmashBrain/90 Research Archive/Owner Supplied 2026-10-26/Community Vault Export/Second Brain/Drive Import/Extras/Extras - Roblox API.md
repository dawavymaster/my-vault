> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - extras
  - topic-roblox-api
---
# Extras - Roblox API

Added on top of the Drive notes in [[skill_roblox_api]]: fixes I checked against create.roblox.com/docs, gaps I filled, and an original example.

## Fixes, checks and gaps
- **Verified vs create.roblox.com/docs (Oct 2026):** the MemoryStore limits in [[j_memory_stores_messaging_http]] (64 KB + 1.2 KB × users; 1000 + 120 × users units/min; 1M items, 100 MB, 32 KB value) match the docs exactly.
- **Gap filled:** `Highlight` has a limit of 31 shown at once on a client. Reuse one Highlight and change its `Adornee`, don't create one per object.
- **Gap filled:** always filter player-typed text shown to others with `TextService:FilterStringAsync` (TextChatService already does it for chat).

## Original Luau example
```lua
-- Server: filter a pet name before showing it to everyone
local TextService = game:GetService("TextService")
local function filterForAll(player: Player, text: string): string?
	local ok, res = pcall(TextService.FilterStringAsync, TextService, text, player.UserId)
	if not ok then return nil end
	local ok2, out = pcall(res.GetNonChatStringForBroadcastAsync, res)
	return ok2 and out or nil
end
```

## Links
Drive hub: [[skill_roblox_api]] · Second Brain: Skill - Scripting (Luau) · Skill - Networking and Client-Server · Second Brain Home · Index: [[Drive Import Home]]

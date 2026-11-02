> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/Sleitnick/Knit"
---
# Repo - Knit

**Source:** https://github.com/Sleitnick/Knit

## What it is
Sleitnick's lightweight game framework: Services on the server, Controllers on the client, with automatic networking between them. **Now archived (no longer maintained)**, still widely used and good to understand.

## Key concepts and lessons
- One server script and one client script bootstrap everything: create Services/Controllers, then `Knit.Start()`.
- Services expose `Client` tables; the client calls them like normal functions (Knit builds the remotes).
- Install from the Roblox library model or Wally (`sleitnick/knit@^1`).
- Since it's archived, prefer simple ModuleScript services or newer tools for new projects.

## APIs and patterns
- `Knit.CreateService{Name=..., Client={}}`
- `Knit.GetService(name)`
- `Knit.Start():andThen(...)`

## Snippet (written for this vault, not copied)
```lua
local Coins = Knit.CreateService { Name = "CoinService", Client = {} }
function Coins.Client:Get(player) return getCoins(player) end
```

## Skills
- Skill - Frameworks
- Skill - Networking and Client-Server
- Skill - Scripting (Luau)

## Related
- [[Repo - NevermoreEngine]]
- [[Repo - red (event library)]]

## In my existing vault
- Scripting and Architecture
- ModuleScripts
- RemoteEvents

Back to Second Brain Home

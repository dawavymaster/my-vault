> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/matyasjay/campingsite"
---
# Repo - matyasjay campingsite

**Source:** https://github.com/matyasjay/campingsite

## What it is
A small published Roblox game (light a campfire by chopping trees and mining rocks) set up as a Rojo learning sandbox.

## Key concepts and lessons
- Loop: gather logs (chop trees) + stone/flint (mine rocks), deposit on the firepit, fire lights, then the round resets.
- Shows a tiny but complete game loop with tools, signage-based tutorial and a reset state.
- Rojo project with `build/working.rbxl` / `latest.rbxl`: the sync-from-files workflow on a real game.

## APIs and patterns
- Tools in StarterPack
- round reset pattern

## Snippet (written for this vault, not copied)
```lua
-- round reset idea
local function resetRound()
  for _, tree in TreesFolder:GetChildren() do tree:SetAttribute("HP", 3) end
end
```

## Skills
- Skill - Game Design
- Skill - Tooling (Rojo, CI, Testing)
- Skill - Map Building

## Related
- [[Repo - Rojo]]

## In my existing vault
- Rojo
- Game Dev Playbook
- Core Loop Design

Back to Second Brain Home

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - extras
  - topic-audio-sfx
---
# Extras - Audio SFX

Added on top of the Drive notes in [[skill_audio_sfx]]: fixes I checked against create.roblox.com/docs, gaps I filled, and an original example.

## Fixes, checks and gaps
- **Gap filled:** play 2D UI sounds with `SoundService:PlayLocalSound(sound)` from a LocalScript, so only that player hears the click.
- **Gap filled:** for very common hits, reuse a few Sound objects (a small pool). Spawning a new `Sound` for every bullet makes garbage and can cut out other sounds.
- **Tip:** put all SFX in `SoundGroup`s (Music, SFX, UI) so a settings slider can change one `Volume`.

## Original Luau example
```lua
-- LocalScript: volume slider target
local SoundService = game:GetService("SoundService")
local groups = { Music = SoundService:WaitForChild("Music"), SFX = SoundService:WaitForChild("SFX") }
local function setVolume(name: string, v: number)
	groups[name].Volume = math.clamp(v, 0, 1)
end
setVolume("Music", 0.4)
```

## Links
Drive hub: [[skill_audio_sfx]] · Second Brain: Skill - Studio Basics · Skill - Game Design · Second Brain Home · Index: [[Drive Import Home]]

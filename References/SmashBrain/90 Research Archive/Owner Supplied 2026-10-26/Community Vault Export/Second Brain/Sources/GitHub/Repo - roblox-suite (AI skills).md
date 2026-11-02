> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/nonlooped/roblox-suite"
---
# Repo - roblox-suite (AI skills)

**Source:** https://github.com/nonlooped/roblox-suite

## What it is
A skill set for AI coding agents writing Luau, focused on picking current APIs. Each skill cites official docs with review dates.

## Key concepts and lessons
- Main lesson: AIs often suggest **deprecated APIs**, e.g. `Humanoid:LoadAnimation` (use `Animator:LoadAnimation`) or `SetAsync` where concurrent writes can overwrite data (use `UpdateAsync`).
- Covers server authority, persistence, gameplay, presentation and Studio workflows.
- Installed with `npx`; this vault only summarizes it (nothing installed).

## APIs and patterns
- Animator:LoadAnimation
- DataStore:UpdateAsync

## Snippet (written for this vault, not copied)
```lua
store:UpdateAsync(key, function(old)
  old = old or { Coins = 0 }
  old.Coins += 10
  return old
end)
```

## Skills
- Skill - AI-Assisted Dev
- Skill - Scripting (Luau)
- Skill - Data Saving

## Related
- [[Repo - TabooHarmony roblox-brain]]
- [[Repo - sentinelcore roblox-skills]]

## In my existing vault
- Luau Deprecated wait spawn delay
- DataStore UpdateAsync
- Claude Technical Notes
- AI Game Dev Methods 2026-10-10

Back to Second Brain Home

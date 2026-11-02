> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Obby Genre
Obbies (obstacle courses) are jump-and-dodge games with checkpoints. They are cheap to build, easy to understand and a classic entry point for young players.

- **What it is:** stages of jumps, kill bricks, moving parts and conveyors, each ending in a checkpoint. Variants: tower obbies, "difficulty chart" obbies, troll obbies, 2-player obbies.
- **How to use:** save the highest stage reached; respawn players at their checkpoint using a SpawnLocation or by moving the character on CharacterAdded. Ramp difficulty in a sawtooth (hard stage, then easy rest stage).
- **Gotchas:** mobile players have worse precision, so test every jump on touch. Moving platforms need server-owned physics or the player slides off. Avoid invisible kill parts; they feel unfair.
- **Monetization fit:** skip-stage developer products, gravity/speed coils, trails, and rewarded "skip" options.

```lua
plr.CharacterAdded:Connect(function(c)
  c:PivotTo(checkpoints[stage[plr]].CFrame + Vector3.yAxis*3)
end)
```

## Links
[[Game Design]] · [[Difficulty Curves]] · [[Map Design and Spawn Placement]] · [[Juice and Game Feel]] · [[Kid-Friendly Design and Reading Level]] · [[Developer Products]] · [[Roblox Physics]] · [[Roblox Wiki]]

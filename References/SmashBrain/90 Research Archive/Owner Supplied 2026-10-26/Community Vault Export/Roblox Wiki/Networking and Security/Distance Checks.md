> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Distance Checks

Verify on the server that a player is physically near what they are interacting with.

- Compare the character's root position to the target's position with a generous max range (lag moves characters a few studs).
- Use for: collecting coins, hitting enemies, opening chests, using shops, ProximityPrompt-like actions fired by remotes.
- On a [[ProximityPrompts]], only `Triggered` has an engine distance check. Hold and end events do not, and a client can still fire `Triggered` after moving an unanchored prompt onto themselves. See [[Client Triggered Instances]].
- Touched events fire on the server too, but exploiters can fake touches with owned parts; still check distance for valuable rewards.

```lua
local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
if not root or (root.Position - target.Position).Magnitude > 15 then return end
```

## Links
[[Networking and Security]] · [[Server Sanity Checks]] · [[Teleport Detection]] · [[Remote Argument Validation]] · [[ProximityPrompts]] · [[Client Triggered Instances]] · [[Latency Compensation]] · [[Roblox Wiki]]

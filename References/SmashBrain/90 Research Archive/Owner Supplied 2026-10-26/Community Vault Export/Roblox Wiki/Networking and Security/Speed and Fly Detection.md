> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Speed and Fly Detection

Server-side checks that compare a character's movement over time against what the game allows.

- The official movement page says a single distance-over-time sample flags honest players on bad connections. Average over time, and use a leaky bucket so a lag burst is allowed and a sustained cheat is not. See [[Movement Validation]].
- Project onto XZ for ground movement so a jump is not scored as a teleport.
- Sample `HumanoidRootPart.Position` on the server and compare horizontal distance to what WalkSpeed plus your own abilities can explain.
- Fly check: time spent airborne (raycast down finds no floor) longer than any jump/fall could last.
- Whitelist legit movement you cause yourself (dashes, launch pads, vehicles, server teleports) by setting a grace flag.
- Response options: rubber-band back to last good position, then escalate. See [[Anti-Cheat Design]].
- False positives anger real players; high ping makes movement bursty. See [[Replication Lag]].

```lua
local flat = (pos - lastPos) * Vector3.new(1, 0, 1)
local over = flat.Magnitude / dt - humanoid.WalkSpeed
bucket = math.max(0, bucket - decay * dt) + math.max(0, over)
```

## Links
[[Networking and Security]] · [[Movement Validation]] · [[Physics Exploits]] · [[Teleport Detection]] · [[Server Sanity Checks]] · [[Anti-Cheat Design]] · RunService · [[Roblox Wiki]]

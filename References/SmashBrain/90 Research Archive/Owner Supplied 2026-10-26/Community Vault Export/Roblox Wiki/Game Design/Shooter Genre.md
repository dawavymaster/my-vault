> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Shooter Genre
Shooters (FPS and third-person) are skill-based PvP games built on tight weapon feel, maps with clear lanes and fast respawns.

- **What it is:** round-based or deathmatch modes, weapon loadouts, unlockable skins, often ranked play.
- **How to use:** clients raycast for instant feedback; the server re-checks the shot (origin near the character, rate of fire, line of sight) before applying damage. Add hit markers, kill sounds and recoil for feel.
- **Gotchas:** shooters are the top target for aimbots and remote spam; server checks and rate limits are required. Keep weapons in ReplicatedStorage but damage logic only on the server. Mobile needs auto-fire or a big fire button.
- **Monetization fit:** cosmetic skins and cases (paid random items need odds shown), battle pass.

```lua
local r = workspace:Raycast(origin, dir*range, params)
if r and r.Instance:IsDescendantOf(target) then -- apply damage server-side
```

## Links
[[Game Design]] · [[PvP vs PvE Design]] · [[Map Design and Spawn Placement]] · [[Sound Design for Feedback]] · [[Battle Pass Design]] · [[Server Authority]] · [[Exploits and Cheaters]] · [[Roblox Wiki]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Racing Genre
Racing games on Roblox range from car racers and drift games to "race clicker" and speed simulators where the race is the payoff for training.

- **What it is:** a track, a start countdown, checkpoints in order, a finish, and a reward based on placing or distance.
- **How to use:** validate checkpoint order on the server (touch events from the client are spoofable). Use `VehicleSeat` or constraint-based cars; network ownership goes to the driver for smooth control.
- **Gotchas:** driver-owned physics means exploiters can teleport cars, so sanity-check speed and checkpoint timing. Short races (under 2 minutes) suit mobile sessions. Rubber-banding or catch-up boosts keep last place engaged.
- **Monetization fit:** car skins, faster cars as passes (careful with pay-to-win), trails, nitro products.

```lua
if cpIndex ~= progress[plr] + 1 then return end -- out-of-order touch
```

## Links
[[Game Design]] · [[PvP vs PvE Design]] · [[Difficulty Curves]] · [[Map Design and Spawn Placement]] · [[Roblox Physics]] · [[Exploits and Cheaters]] · [[Roblox Wiki]]

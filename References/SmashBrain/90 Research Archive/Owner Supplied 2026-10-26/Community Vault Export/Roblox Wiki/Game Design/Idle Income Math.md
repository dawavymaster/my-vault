> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Idle Income Math
Idle income math describes how passive currency per second is calculated and stacked: base rates from generators times multipliers from upgrades, pets, rebirths and boosts.

- **Formula:** `income = (sum of generator rates) * product of multipliers`. Keep additive bonuses inside one category (all pet bonuses add) and multiply across categories (pets * rebirth * pass).
- **Payback time:** `cost / incomeGain` in seconds. Good idle design keeps the cheapest upgrade's payback between about 30 seconds and a few minutes.
- **How to use:** tick income on the server once per second (or compute on demand from timestamps), not every frame. Send the client the rate, and let it animate the counter locally.
- **Gotchas:** stacked multiplicative boosts from many sources explode; budget the total max multiplier in a spreadsheet. Floats lose precision above about 9e15.

```lua
local mult = (1 + petBonus) * rebirthMult * (has2x and 2 or 1)
data.Cash += baseRate * mult -- once per second
```

## Links
[[Game Design]] · [[Offline Earnings]] · [[Exponential Cost Curves]] · [[Rebirth Systems]] · [[Balancing Spreadsheets]] · [[Idle and Incremental Genre]] · RunService · [[Roblox Wiki]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Variable Ratio Reward Schedules
A variable ratio schedule rewards after an unpredictable number of actions, like a random drop. Psychology research shows it produces the most persistent behaviour, which is why eggs and loot feel compelling.

- **Types:** fixed ratio (every 10 clicks), fixed interval (every 5 minutes), variable ratio (random chance per action), variable interval (random timing, e.g. surprise events).
- **How to use:** mix them: fixed rewards for reliable progress (upgrades, playtime gifts), variable ones for excitement (eggs, crits, rare spawns). Pity systems cap the worst streaks.
- **Ethics:** variable ratio rewards tied to real money are where games can harm players, especially kids. Keep paid randomness transparent, bounded and optional.
- **Gotchas:** pure randomness with no fixed progress feels like a slot machine and players burn out.

```lua
if rng:NextNumber() < 0.05 then giveBonus(plr) end -- 5% surprise per action
```

## Links
[[Game Design]] · [[Eggs and Gacha]] · [[Gacha Odds Display and Pity]] · [[Loss Aversion and Ethics]] · [[Playtime Rewards]] · [[Daily Login Rewards]] · [[Pricing Psychology]] · [[Roblox Wiki]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Balancing Spreadsheets
A balancing spreadsheet models the economy before players touch it: costs, income, multipliers and the expected time to each unlock. It catches dead zones and runaway numbers early.

- **Columns:** step/level, cost, income per second at that point, time to afford (`cost / income`), cumulative time, multiplier sources.
- **How to use:** simulate a "typical" player (some upgrades, a few pets) and a "whale" (all passes). Check the free player still reaches key milestones in reasonable time. Export the final numbers into a ModuleScript config so code and sheet stay in sync.
- **Gotchas:** real players do not play optimally; add slack. Compare the model with live analytics after launch (average time to first rebirth) and retune. Keep one source of truth; hand-copied numbers drift.

```
Level | Cost  | Income/s | Seconds
1     | 10    | 1        | 10
2     | 15    | 1.5      | 10
3     | 23    | 2.2      | 10
```

## Links
[[Game Design]] · [[Exponential Cost Curves]] · [[Idle Income Math]] · [[Progression Pacing]] · [[Difficulty Curves]] · [[Rebirth Systems]] · Analytics · [[Roblox Wiki]]

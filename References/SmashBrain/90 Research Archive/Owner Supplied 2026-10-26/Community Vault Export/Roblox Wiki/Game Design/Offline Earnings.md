> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Offline Earnings
Offline earnings pay players for time away, based on their income rate when they left. A "Welcome back! You earned 12.4K" popup is a strong return hook.

- **What it is:** on leave, save `lastSeen = os.time()` and income per second; on join, pay `rate * awaySeconds * efficiency`, capped.
- **How to use:** cap at a few hours (e.g. 8h) and use reduced efficiency (e.g. 25 to 50%) so active play stays better. Sell longer caps or 2x offline as a pass.
- **Gotchas:** use server `os.time()` only. If save failed on leave, `lastSeen` may be stale; that can over-pay, so the cap matters. Do not pay offline earnings to players flagged as data-load failures.

```lua
local away = math.clamp(os.time() - data.lastSeen, 0, 8*3600)
local earned = data.ratePerSec * away * 0.5
```

## Links
[[Game Design]] · [[Idle Income Math]] · [[Idle and Incremental Genre]] · [[Tycoon Genre]] · [[Gardening and Farming Genre]] · DataStoreService · Retention · [[Roblox Wiki]]

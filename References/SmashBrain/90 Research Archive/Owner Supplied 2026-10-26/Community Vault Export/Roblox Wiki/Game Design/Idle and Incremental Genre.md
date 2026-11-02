> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Idle and Incremental Genre
Incremental (idle) games are about numbers growing on their own, with players making efficient upgrade choices and prestiging to grow faster next run.

- **What it is:** generators produce currency per second; currency buys more generators and multipliers; prestige resets for a permanent boost. Roblox versions usually add an avatar, pets and a shared map.
- **How to use:** each generator tier should be about 10x more productive and cost more than 10x the previous, so older tiers stay briefly relevant. Show income per second and time-to-next-upgrade.
- **Gotchas:** compute income from timestamps, not by adding every frame. Numbers outgrow `2^53` precision; switch to a mantissa/exponent format or log values for very large games. Format numbers (1.2K, 3.4M).
- **Hooks:** offline earnings, milestones that double a generator's output, rebirth layers.

```lua
local function fmt(n)
  local s={"","K","M","B","T","Qa"}; local i=1
  while n>=1000 and i<#s do n/=1000; i+=1 end
  return string.format("%.1f%s", n, s[i])
end
```

## Links
[[Game Design]] · [[Idle Income Math]] · [[Exponential Cost Curves]] · [[Offline Earnings]] · [[Rebirth Systems]] · [[Simulator Genre]] · [[Roblox Wiki]]

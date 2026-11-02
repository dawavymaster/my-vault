> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Analytics Progression Events

Progression events track how players move through levels, zones, quests or rebirths, so you can see where they stall or fail.

- **API**:
  - `AnalyticsService:LogProgressionStartEvent(player, pathName, level, levelName?, customFields?)`
  - `LogProgressionCompleteEvent(...)` and `LogProgressionFailEvent(...)` with the same shape
  - or the general `LogProgressionEvent(player, pathName, Enum.AnalyticsProgressionType.Complete, level, ...)`

```lua
AnalyticsService:LogProgressionCompleteEvent(player, "Worlds", 3, "Lava World")
```

- **Server only.**
- **Uses**: find the level where completion rate collapses (a difficulty or cost wall), tune [[Progression Pacing]] and [[Rebirth Systems]].
- **Path names**: one per track ("Worlds", "Rebirths", "Quests"); keep it few.
- **Gotchas**: log Start before Complete/Fail for rates to make sense; levels are numbers, so stay consistent.
- For first-time-only steps use the [[Onboarding Funnel]].

## Links
[[Analytics and Growth]] | [[Analytics Custom Events]] | [[Analytics Economy Events]] | [[Analytics Funnels]] | [[Cohort Analysis]] | [[Roblox Wiki]]

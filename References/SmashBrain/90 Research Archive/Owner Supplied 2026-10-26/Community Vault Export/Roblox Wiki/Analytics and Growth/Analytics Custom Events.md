> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Analytics Custom Events

> [!success] Checked 2026-10-22
> [LogCustomEvent](https://create.roblox.com/docs/reference/engine/classes/AnalyticsService#LogCustomEvent). `value` is a number. `customFields` is optional. Field value rules are on [[Analytics Custom Fields]].

Custom events let you count or sum anything that isn't a funnel, economy or progression event, such as "BossKilled" or "PetEquipped". They chart in Creator Hub > Analytics > Custom.

- **API**: `AnalyticsService:LogCustomEvent(player, eventName, value?, customFields?)`. `value` is a number and defaults to 1. `customFields` defaults to nil.
- **Cap**: an experience can track up to 100 custom event names. Do not put ids or player names in the name. Checked 2026-10-22 on [custom events](https://create.roblox.com/docs/production/analytics/custom-events).
- **Fields**: only `CustomField01` through `CustomField03` count. The class page caps unique value combinations at 8,000 per experience. See [[Analytics Custom Fields]].

```lua
local AnalyticsService = game:GetService("AnalyticsService")
AnalyticsService:LogCustomEvent(player, "BossKilled", 1, {
	[Enum.AnalyticsCustomFieldKeys.CustomField01.Name] = "LavaGolem",
})
```

- **Server only.**
- **Naming**: short, stable PascalCase names. Prefer the typed APIs when they fit: [[Analytics Economy Events]], [[Analytics Progression Events]], [[Analytics Funnels]].

## Links
[[Analytics and Growth]] | [[Analytics Custom Fields]] | [[Analytics Economy Events]] | [[Analytics Progression Events]] | [[Creator Hub Analytics Overview]] | Analytics | [[Roblox Wiki]]

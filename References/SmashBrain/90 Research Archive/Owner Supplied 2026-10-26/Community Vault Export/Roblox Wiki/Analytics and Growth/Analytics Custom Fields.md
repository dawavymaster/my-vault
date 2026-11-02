> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Analytics Custom Fields

> [!success] Checked 2026-10-22
> [Custom fields](https://create.roblox.com/docs/production/analytics/custom-fields). A field value must be a string. [LogCustomEvent](https://create.roblox.com/docs/reference/engine/classes/AnalyticsService#LogCustomEvent) defaults `customFields` to nil.

Custom fields are up to three extra string tags you attach to AnalyticsService events so you can break down charts (by item, map, variant, class).

- **Keys**: `Enum.AnalyticsCustomFieldKeys.CustomField01`, `CustomField02`, `CustomField03` (use `.Name` as the table key).

```lua
local fields = {
	[Enum.AnalyticsCustomFieldKeys.CustomField01.Name] = "VariantB",
	[Enum.AnalyticsCustomFieldKeys.CustomField02.Name] = "Mobile",
}
AnalyticsService:LogCustomEvent(player, "RoundWon", 1, fields)
```

- **Value type**: each field value must be a string. Pass a boolean or a number as a string. The page does not publish a character cap.
- **Not required**: the `customFields` dictionary defaults to nil, so an event can omit it. A dimension name inside the value is not required. Any key other than the three `.Name` strings is ignored.
- **Works on**: custom, economy, progression and funnel events ([[Analytics Custom Events]], [[Analytics Economy Events]], [[Analytics Progression Events]], [[Analytics Funnels]]).
- **Cardinality**: the class page allows 8,000 unique combinations of the three field values per experience. Combinations past that are not charted as their own rows. Never put user ids, timestamps, or free text in a field. Checked 2026-10-22 on [AnalyticsService](https://create.roblox.com/docs/reference/engine/classes/AnalyticsService).
- **Good uses**: A/B variant label ([[Experience Experiments AB Testing]]), platform, map name, pet rarity.
- **Gotchas**: keep field meaning fixed per event (Field01 always = variant).

## Links
[[Analytics and Growth]] | [[Analytics Custom Events]] | [[Experience Experiments AB Testing]] | [[Cohort Analysis]] | Analytics | [[Roblox Wiki]]

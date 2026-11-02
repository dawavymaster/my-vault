> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# LocalizationService

LocalizationService handles translating your experience into other languages using localization tables and Roblox's automatic translation.

- Auto-translation can translate UI strings captured by the text capture tool, set up in Creator Hub > Localization.
- `LocalizationTable` instances hold keys and translations per locale.
- `GetTranslatorForPlayerAsync(player)` yields until that player's cloud localization table has loaded, then returns a Translator. `FormatByKey` is the call for a keyed string. The sync `GetTranslatorForPlayer` does not make that wait. `GetTableEntries` also does not yield, and it omits the cloud table if that table has not loaded yet. Checked 2026-10-22 on [LocalizationService](https://create.roblox.com/docs/reference/engine/classes/LocalizationService).
- `RobloxLocaleId` is the player's Roblox language. `SystemLocaleId` is the locale the local player has set. `GetCountryRegionForPlayerAsync(player)` is the country.
- Set `GuiObject.AutoLocalize = false` on numbers, names and other text that should not be translated.
- Leave room in UI: some languages are 30-50% longer than English.

```lua
local LS = game:GetService("LocalizationService")
local ok, tr = pcall(LS.GetTranslatorForPlayerAsync, LS, player)
label.Text = ok and tr:FormatByKey("Greeting", {name = player.DisplayName}) or "Hi"
```

## Links
[[Engine Services]] - Localization - PolicyService - [[ScreenGuis]] - [[Discovery Algorithm]] - [[Roblox Wiki]]

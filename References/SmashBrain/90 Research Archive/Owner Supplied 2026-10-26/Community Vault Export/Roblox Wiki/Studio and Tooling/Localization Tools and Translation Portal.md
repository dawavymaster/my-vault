> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Localization Tools and Translation Portal

Roblox can translate your game's text for players in other languages, using automatic capture, automatic machine translation, and a portal where you or translators edit strings.

- **Automatic Text Capture (ATC)**: while people play, Roblox collects on-screen UI strings into the experience's cloud localization table.
- **Automatic translation**: turn on per language in Creator Hub > Localization; Roblox machine-translates captured strings.
- **Translation portal**: Creator Hub > experience > Localization lets you review, edit, add languages, and add translators (users or groups).
- **In code**: GuiObjects have `AutoLocalize` (on by default). For dynamic text, use `LocalizationService:GetTranslatorForPlayerAsync(player)` and `translator:FormatByKey("Shop_Buy", {price = 50})`.
- **LocalizationTable**: put one in LocalizationService to ship hand-made translations; export/import CSV in Studio.
- **Gotchas**:
  - Strings built with concatenation (`"You have " .. n .. " coins"`) translate badly; use keys with parameters.
  - Turn AutoLocalize off for player names and numbers that shouldn't change.
  - Translated text is often longer; give labels room.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Creator Hub Dashboard]] | [[ScreenGuis]] | [[Text Filtering]] | [[Discovery Algorithm]] | [[UI Layouts]]

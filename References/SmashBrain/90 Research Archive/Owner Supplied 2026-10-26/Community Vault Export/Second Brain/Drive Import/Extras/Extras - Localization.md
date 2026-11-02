> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - extras
  - topic-localization
---
# Extras - Localization

Added on top of the Drive notes in [[skill_localization]]: fixes I checked against create.roblox.com/docs, gaps I filled, and an original example.

## Fixes, checks and gaps
- **Gap filled:** turn on automatic text capture and auto-translation in Creator Hub > Localization, then fix the important strings by hand.
- **Gap filled:** for text built in code, use a Translator so numbers and names are inserted correctly.

## Original Luau example
```lua
-- LocalScript
local LocalizationService = game:GetService("LocalizationService")
local ok, translator = pcall(function()
	return LocalizationService:GetTranslatorForPlayerAsync(game.Players.LocalPlayer)
end)
local label = script.Parent
if ok then
	label.Text = translator:FormatByKey("CoinsEarned", { amount = 50 }) -- key in your localization table
end
```

## Links
Drive hub: [[skill_localization]] · Second Brain: Skill - UI and GUI · Second Brain Home · Index: [[Drive Import Home]]

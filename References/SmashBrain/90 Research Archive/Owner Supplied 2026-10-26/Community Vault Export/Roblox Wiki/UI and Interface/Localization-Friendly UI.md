> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Localization-Friendly UI

Localization-friendly UI survives translation: text can grow, scripts can change, and nothing important is baked into images.

- **Room to grow:** translations such as German or Portuguese often run about 30% longer than English. Use `AutomaticSize`, flexible [[UI Layouts]], and [[TextScaled]] with a sensible [[UITextSizeConstraint]] minimum.
- **No text in images:** keep words in TextLabels so Roblox's automatic translation and LocalizationTables can translate them.
- **Auto-translation:** Roblox can auto-translate in-experience strings it captures; `GuiBase2d.AutoLocalize` controls it per object. Set false on numbers, player names and codes.
- **Manual control:** LocalizationService with `GetTranslatorForPlayerAsync` and `Translator:FormatByKey` for strings built in code.
- **Formatting:** build strings with keys and parameters, not by gluing English fragments ("You have {n} coins"), since word order differs.
- **Gotchas:**
  - Number formats differ (1,000.5 vs 1.000,5); abbreviations like K/M are fine but keep them consistent.
  - Some fonts lack glyphs for other scripts and fall back ([[Roblox Fonts and FontFace]]).
  - Icons next to labels help players who cannot read the language at all.

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[TextScaled]] · [[UITextSizeConstraint]] · [[UI Layouts]] · [[Roblox Fonts and FontFace]] · [[UI Accessibility]] · [[Discovery Algorithm]]

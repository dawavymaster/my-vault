> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-localization
source: "Google Drive folder 'aihivemind' (brain/localization), imported 2026-10-23, scrubbed"
---
# Localization Workflow on Roblox
Skills: [[skill_localization]] (+ [[skill_ui_gui]], [[skill_publishing_growth]])
Source: `roblox-docs/localization/*`, `feeds/localization`
- Turn on Automatic Text Capture (Studio Localization Tools or Creator Hub > Localization > Settings) to collect UI strings while people play; "Use Translated Content" to show them.
- Add languages in Creator Hub; Automatic Translation (with monthly quota) fills strings, game name/description, badges, passes, products.
- Edit any string manually and lock it so auto updates don't overwrite; translation history shows who/what changed it.
- Invite translators by username or group; download contribution reports.
- Dynamic text: use parameters like {NumJewels:int} with a format specifier so numbers/dates localize ("1 234,50").
- Localized images: swap image assets per locale (Jewels / Jolas / Joyas logo) via LocalizationService.
- Leave room in UI: translated text runs ~30% longer; use TextScaled or size constraints, two-line labels.
- Embedded LocalizationTable CSV import/export for offline editing.
Related: [[h_cross_platform_accessible_ui]] · [[h_publishing_flow_reach]]

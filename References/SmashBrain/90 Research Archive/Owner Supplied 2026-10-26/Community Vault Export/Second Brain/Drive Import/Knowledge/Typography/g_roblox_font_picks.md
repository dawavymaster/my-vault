> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-typography
source: "Google Drive folder 'aihivemind' (brain/typography), imported 2026-10-23, scrubbed"
---
# Roblox Built-in Font Picks by Mood
Skills: [[skill_typography]] (+ [[skill_ui_gui]], [[skill_horror_design]])
Source: `roblox-docs/engine-api/enums/Font`, `engine-api/datatypes/Font`
- Clean UI body: BuilderSans (Roblox default, has Medium/Bold/ExtraBold); also Nunito, Ubuntu, Roboto, Arimo.
- Numbers/HUD: RobotoMono, Code, Builder Mono for timers and stats (fixed width stops jitter).
- Horror: Creepster (dripping title only), SpecialElite (typewriter notes/clues), GrenzeGotisch (old gothic), IndieFlower/PatrickHand/Kalam (handwritten diary pages), AmaticSC (thin scrawl).
- Fun/cartoon: FredokaOne, LuckiestGuy, Bangers, DenkOne, Cartoon.
- Sci-fi: Michroma, SciFi, Sarpanch, Jura, Arcade, TitilliumWeb.
- Fantasy/classic: Fondamento, Garamond, Merriweather, Bodoni, Antique.
- Use Font datatype (Font.new(family, weight, style)) for weights; old Enum.Font only picks fixed faces.
- Rule: one display font for titles, one readable font for body; never body text in Creepster.
- HSP: SpecialElite for ranger logs, handwritten font for found notes, BuilderSans for menus.
Related: [[horror_ui_style]] · [[ui_theme_system]] · [[g_ui_flex_layout_safe_areas]]

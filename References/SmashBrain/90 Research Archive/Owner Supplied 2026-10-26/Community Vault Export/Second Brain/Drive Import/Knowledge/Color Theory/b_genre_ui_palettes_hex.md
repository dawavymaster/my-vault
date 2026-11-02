> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-color-theory
source: "Google Drive folder 'aihivemind' (brain/color_theory), imported 2026-10-23, scrubbed"
---
# Genre UI Palettes (8-token hex sets)
Skills: [[skill_color_theory]] (+ [[skill_ui_gui]], [[skill_hud_design]])
Source: `rai/style-refs/*/mockup-palette.png` (hex sampled from swatches)
- Every theme = 8 tokens: Bg, Bg2, Panel, Panel2, Stroke, Accent, Accent2, Text. Store them in one ModuleScript `Theme` table and read Color3.fromHex() everywhere.
- Anime: 1A0B2E 3B0F5C 120A22 241040 | stroke FF3D81, acc FF3D81, acc2 FFD400, text FFFFFF.
- Candy: FF9AD5 FFB86B FFF0F8 FFD9EC | D6247A, FF4D9A, 4DE1C4, 8A1F58. Cartoon: B58BFF 7D5BE6 FFF6FB FFE0F0 | FFFFFF, FF7AB8, 5DE0C8, 4A2A6B.
- Cyberpunk: 07040F 1B0836 120A24 1C1038 | FF2BD6, FF2BD6, 21F0FF, E8F6FF. Space: 05010F 1A1244 0F0C2A 191540 | 7C6CFF, 7C6CFF, FFD166, E9E6FF.
- Dark pro: 0F1115 181B22 1C2028 262B36 | 3A4152, 4F8CFF, 3ECF8E, E8ECF4. Speed: 0A0C1A 171236 161A33 22284D | 00E5FF, FF7A1A, 00E5FF, EAF6FF.
- Glass: 6A8CFF A46BFF EEF2FF DFE6FF | FFFFFF, 5B7CFF, FF7AB8, 232A55. Kawaii: FFD6EA D6E4FF FFFFFF FFE9F4 | FF9CCC, FF9CCC, A8E6CF, 7A4A6A.
- Medieval: 3B2A1A 22160C E8D5A8 D6BD8A | 4A2F14, A8321F, C9A227, 3A2410. Pirate: 0D5A73 06293A F1DEB0 DFC88E | 3A2412, C4381F, F0B429, 3A2412. Western: C98A4B 7A4A22 F3DFB9 E2C690 | 4A2A12, B5451B, 2F6B4F, 4A2A12.
- Simulator: 6FD3FF 38A8F0 FFFDF4 FFEEB8 | 2A2F55, FFC83D, 6BE56B, 2A2F55. Tycoon: 3ECF8E 1C8C63 FFFFFF E4FFE9 | 14513A, FFCD1F, 2F9BFF, 14513A.
- Sports: 0E1B3D 071029 FFFFFF DFE6F5 | 0B1226, E63946, 3A86FF, 0B1226. Winter: BFE6FF 7FB7E6 FFFFFF E6F4FF | 2A5D8F, FF5A5A, 2A9D8F, 1F4468.
- Tower defense: 2B3A22 16200F 1D2616 2A381F | 9BD04A, E6A31A, 9BD04A, EEF7D9. Retro pixel: 1B1B3A 0D0D22 2B2B5E 3A3A7A | FFFFFF, FF5252, FFD93D, FFFFFF.
- Pattern: dark themes = near-black bg + 1-2 neon accents; bright themes = light panel + dark navy/brown stroke used also as text (one ink color).
- Paper themes (medieval/pirate/western) reuse the stroke as text and put parchment panels on a dark or saturated bg for contrast.
- Locked state is always a neutral grey (~8A8F99) in every theme, so "locked" reads the same across games.
Related: [[ui_theme_system]] · [[b_one_layout_many_skins]] · [[horror_ui_style]]
Linked from: [[b_genre_ui_style_catalog]] · [[c_ui_material_themes]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-ui-gui
source: "Google Drive folder 'aihivemind' (brain/ui_gui), imported 2026-10-23, scrubbed"
---
# Settings Panel and Notification Toasts
Skills: [[skill_ui_gui]] (+ [[skill_design_general]])
Source: `previews/minimal-user-interface/05.png, 06.png` · `previews/mobile-user-interface/10.png` · `previews/minimal-user-interface/08.png`
- Clean settings layout = two columns: label left (TextXAlignment Left), control right (slider, toggle, dropdown, checkbox). Rows of equal height (~36px), thin divider lines.
- Typical rows: Volume, Music, Notifications (toggle), Quality (dropdown Low/Med/High), Subtitles (checkbox). Footer: Reset (outline) + Save (filled accent).
- Mobile variant: big +/- steppers beside a segmented bar instead of a thin slider (easier on touch).
- Button hierarchy by style, not size: Primary = filled accent, Secondary = outline only, Danger = red outline/fill. Keep one primary per panel.
- Toasts: dark pill with icon + short text ("Update available", "Progress saved"), slide in from top-right, auto-hide after 2-3 s. Tween Position + GroupTransparency on a CanvasGroup.
- Dark minimal palette: bg #12161C, panel #1B2028, stroke #2E3540, accent blue #3D8BFF, danger #E04848, text #E6E9EE. Use UIStroke 1px and UICorner 4-6px.
- Pair every click with a soft UI sound (see audio note).
- HSP: settings should include Brightness/Gamma slider and Subtitles; horror players change these often.
Related: [[c_ui_kit_anatomy]] · [[ui_theme_system]] · [[c_sfx_library_taxonomy]]

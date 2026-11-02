> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-ui-gui
source: "Google Drive folder 'aihivemind' (brain/ui_gui), imported 2026-10-23, scrubbed"
---
# 9-Slice Scalable Frames
Skills: [[skill_ui_gui]] (+ [[skill_design_general]])
Source: `roblox-docs/ui/9-slice/`
- 9-slice cuts an image into 9 parts: 4 corners stay fixed, 4 edges stretch one way, the center stretches both ways. Corners never distort when the panel resizes.
- Setup on ImageLabel/ImageButton: Image = rbxassetid, ScaleType = Slice, then SliceCenter = Rect (min x,y, max x,y in source pixels).
- Use Studio's 9-slice editor (the "..." on SliceCenter): drag red guides or type Left/Right/Top/Bottom offsets (e.g. 155/175/121/134 on a 256x256 art).
- Guides must sit just inside the decorative corners; too tight and corners stretch, too loose and edges look blurry.
- SliceScale shrinks/enlarges the corner size without new art.
- One small panel texture can then make buttons, dialogs and tooltips of any size: saves texture memory.
- HSP: one worn-paper or rusted-metal 9-slice for all notes and dialogs.
Related: [[d_ui_layouts_flex_scroll]] · [[ui_theme_system]] · [[horror_ui_style]]
Used in: [[lesson_flat_detail_layers]]
Linked from: [[c_ui_kit_anatomy]]

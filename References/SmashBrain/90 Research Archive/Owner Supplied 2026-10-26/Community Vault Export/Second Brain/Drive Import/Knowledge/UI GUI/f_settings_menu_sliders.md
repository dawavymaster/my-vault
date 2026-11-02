> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-ui-gui
source: "Google Drive folder 'aihivemind' (brain/ui_gui), imported 2026-10-23, scrubbed"
---
# Settings Menu with Volume Sliders (UIDragDetector)
Skills: [[skill_ui_gui]] (+ [[skill_hud_design]] [[skill_audio_sfx]])
Source: `roblox-docs/tutorials/interactive-ui`, `roblox-docs/tutorials/add-2D-audio`
- Gear ImageButton (top bar) opens SettingsMenu Frame; close X button hides it.
- SettingsMenu: UIAspectRatioConstraint 2.5 FitWithinMaxSize, UICorner 0.1, UISizeConstraint Min 350,0 Max 800,inf.
- Panel: BackgroundColor dark, BackgroundTransparency 0.5 over gameplay.
- Each slider row: UIListLayout horizontal; Icon + SliderFrame (UICorner, UIStroke) > InnerFill + Handle.
- Handle gets UIDragDetector: DragStyle TranslateLine, BoundingUI = SliderFrame, DragRelativity Absolute.
- Accent pink (255,0,125) for stroke/fill; different color per slider (music blue, SFX pink).
- Shared ModuleScripts in ReplicatedStorage: SliderController, StatefulObjectController.
- Button states: default, hover, pressed, focus, selected - give each a visual change (+ click sound via AudioPlayer->Wire->AudioDeviceOutput).
Related: [[f_hud_meter_build]] · [[ui_theme_system]] · [[b_one_layout_many_skins]]
Linked from: [[f_audio_api_2d_3d]] · [[i_sound_object_rolloff]]

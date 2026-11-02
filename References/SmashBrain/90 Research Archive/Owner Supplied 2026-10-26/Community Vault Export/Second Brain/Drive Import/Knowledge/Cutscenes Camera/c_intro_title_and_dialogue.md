> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-cutscenes-camera
source: "Google Drive folder 'aihivemind' (brain/cutscenes_camera), imported 2026-10-23, scrubbed"
---
# Intro Screens, Title Cards and Dialogue Boxes
Skills: [[skill_cutscenes_camera]] (+ [[skill_ui_gui]] · [[skill_audio_sfx]])
Source: `previews/intro/` · `previews/cutscene/` · `previews/cinematic/` · `previews/visual-novel-user-interface/`
- Title screen pattern: large game title one side, Play/Options/Quit stacked under or on the right, animated background (bokeh particles, slow camera pan, drifting fog).
- Studio logo reveal: logo centered on dark bg, light sweep or glow ring, 2-3 s, then fade to title; skippable.
- Intro uses a dedicated music cue that matches the first frame of the title screen (hit on the logo).
- Cinematic intro art: hero silhouette walking toward a lit horizon, backlight + smoke = instant epic tone.
- Background plates (tavern, cathedral, ruins, snowy town) behind dialogue = cheap cutscene. In Roblox: fixed Camera CFrame on a built set + tween slowly 2-5 studs.
- Dialogue box: bottom 25% of screen, name plate tab on top-left of box, portrait on side, text typewriter (reveal 30-50 chars/s with MaxVisibleGraphemes), click to skip, choice buttons stacked above box.
- Layered portraits (base + expression masks) let one character show many moods.
- Emotion bubbles (heart, sweat, !, ?) over pixel characters show mood without text.
- Trailers/titles use letterbox bars (two black Frames tween in from top/bottom) to signal "cutscene now".
- HSP: intro = radio static + ranger station at dusk, slow dolly; letterbox for scripted scares.
Related: [[thumb_horror_patterns]] · [[horror_lighting_moods]] · [[c_ui_material_themes]] · [[c_sfx_library_taxonomy]]
Linked from: [[i_camera_settings_scripting]] · [[n_camera_scripting_rules]]

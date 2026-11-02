> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-animation
source: "Google Drive folder 'aihivemind' (brain/animation), imported 2026-10-23, scrubbed"
---
# Tweens + Procedural Effects
Skills: [[skill_animation]] (+ [[skill_ui_gui]], [[skill_scripting_luau]])
Source: `AlexanderLindholt/TweenPlus/documentation; ve1yn/EasyMath/EasyMath/Modules/Tween.lua`
- TweenService can't tween model Pivot, Scale, attributes, NumberSequence/ColorSequence, strings. Tween+ can: `Tween(obj, {Pivot = cf, Color = c}, {Time=1, EasingStyle="Quad", EasingDirection="Out"})`.
- Tween+ defaults: Time 1, Linear, EasingDirection In (not Out!), RepeatCount 0, Reverses false; `FPS` option limits update rate (cheap far-away tweens).
- Oklab color lerp avoids muddy gray midpoints (red->green); use for UI color fades.
- Bezier paths: move along curved control points (camera fly-bys, swinging lanterns).
- Effect loop pattern (EasyMath): per object keep a table of named effects with `update(dt)`; one Heartbeat loop runs all; loop stops itself when the table is empty.
- Named effects replace each other (setting "Rotate" again overrides), so no stacked spinners.
- Hover bob: `offset = sin(t * speed) * amount` added to a stored base CFrame each frame; keep base, don't add to current (drift).
- Fade a whole tree: collect all descendants with Transparency/BackgroundTransparency/TextTransparency/ImageTransparency, tween each.
- Clean up: stop effects when object is destroyed (weak table or Destroying event) or loops leak.
Related: [[k_custom_camera_rig]] · [[k_networking_libs_lessons]] · [[e_animation_editor_curves_ik]]
Linked from: [[k_ui_particles_2d]]

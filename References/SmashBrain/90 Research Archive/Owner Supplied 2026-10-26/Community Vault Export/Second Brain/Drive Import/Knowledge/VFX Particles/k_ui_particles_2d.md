> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-vfx-particles
source: "Google Drive folder 'aihivemind' (brain/vfx_particles), imported 2026-10-23, scrubbed"
---
# 2D Particles Inside UI
Skills: [[skill_vfx_particles]] (+ [[skill_ui_gui]])
Source: `themwsama/Particle-UI-Module/README.md` (README only, no code in repo)
- ParticleEmitter only works in 3D; for menus/HUD you fake it with ImageLabels spawned in a Frame.
- Config mirrors ParticleEmitter: Texture, LifeTime, Rate, Size (number/range/NumberSequence), Transparency, Color (ColorSequence), Speed, SpeedAngle, Acceleration, Rotation, RotSpeed.
- Ranges as Vector2(min,max) -> random per particle; sequences -> evaluate over lifetime.
- Position can be a UDim2 or a pair = spawn area rectangle.
- Flipbook: sprite sheet + ImageRectOffset/ImageRectSize stepping (layout rows x cols, framerate).
- Burst (reward pop, coin collect) vs continuous Rate (menu ambience, embers).
- Build your own: pool ImageLabels, one RenderStepped loop moves all, destroy/return at end of life.
- Keep count low (<100) and use ClipsDescendants frame; many GUI objects cost CPU on mobile.
- HSP: slow drifting dust/ash specks on main menu, low alpha (0.6-0.9 transparency).
Related: [[c_reward_celebration_vfx]] · [[particle_texture_basics]] · [[k_tween_procedural_effects]]

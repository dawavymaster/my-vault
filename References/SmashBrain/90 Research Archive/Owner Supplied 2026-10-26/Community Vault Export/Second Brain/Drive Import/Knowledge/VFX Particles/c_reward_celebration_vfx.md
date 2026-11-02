> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-vfx-particles
source: "Google Drive folder 'aihivemind' (brain/vfx_particles), imported 2026-10-23, scrubbed"
---
# Reward and Celebration VFX
Skills: [[skill_vfx_particles]] (+ [[skill_progression_economy]] · [[skill_ui_gui]])
Source: `previews/vfx-confetti/` · `previews/sprite-sheet-effects/09.png, 10.png` · `previews/idle-user-interface/` · `previews/tycoon-user-interface/`
- Reward moment stack: burst of confetti/stars, rising god-rays behind the item, coin fountain, scale-pop of the item (0 -> 1.2 -> 1.0 in 0.3 s, Back easing).
- Confetti: mixed-color small rectangles, Rotation + RotSpeed random, Drag 2-4, gravity down; burst Emit(40-80) once.
- Level-up: upward chevrons/arrows + ring expanding from feet + glow pillar; gold/yellow palette.
- Coin burst for idle/tycoon: coins arc out then fly to the currency counter on HUD (tween UI image along a path), counter number ticks up.
- Paper-cutout style celebration (flat shapes, few frames) fits cozy/casual games.
- In UI use a CanvasGroup with rotating ray ImageLabel behind the reward icon.
- HSP: horror games should use small, quiet rewards (soft chime, faint glow) so tension is kept.
Related: [[c_vfx_category_taxonomy]] · [[c_ui_kit_anatomy]]
Linked from: [[k_ui_particles_2d]]

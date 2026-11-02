> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-animation
source: "Google Drive folder 'aihivemind' (brain/animation), imported 2026-10-23, scrubbed"
---
# Core Animation Set and Combat Juice
Skills: [[skill_animation]] (+ [[skill_combat]], [[skill_vfx_particles]], [[skill_audio_sfx]])
Source: `animations/*`, `visual-refs/animation-refs/*.mp4`
- Minimum character set (from sprite refs): Idle, Walk, Run, Jump, Attack, Slide, Hurt, Death. Make these before extras.
- Idle breathing: tiny up/down torso bob 1-2 studs*0.05, 2-3s loop, Priority=Idle.
- Run cycle: lean body forward ~10-15°, arms pump opposite to legs; Priority=Movement.
- Punch/sword combos: 3-4 hit chain, each hit has windup (slow) → strike (2-3 frames, fast) → recovery; pass AnimationEvent markers to spawn VFX/SFX on the strike frame.
- Spell cast: raise staff, hold charge pose (loop), release; play charge sound + magic circle during hold.
- Dash/slide: low crouch pose, speed lines + trail, short body velocity burst.
- Video refs show the pro recipe: animation + VFX + SFX together — knockback ragdoll, blood/dust burst, camera shake on hit, white slash streak across screen.
- Moon Animator / Animation Editor: keyframe big poses first, then easing (Cubic/Elastic out) — snappy, not linear.
- UI animation: button hover = scale 1→1.08 with TweenService 0.1s Back easing; pressed = scale 0.95 + darker color; tab switch = slide + fade 0.15s.
- HSP: monster attack = long slow windup, sudden fast strike, heavy sound; player hurt = stumble + camera shake.
Related: [[a_combat_vfx_pack_catalog]] · [[a_cutscene_and_dialogue_refs]] · [[a_sfx_library_categories]]
Linked from: [[i_scripting_animations_defaults]] · [[i_trails_setup]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-animation
source: "Google Drive folder 'aihivemind' (brain/animation), imported 2026-10-23, scrubbed"
---
# Combat and Character Animation Sets
Skills: [[skill_animation]] (+ [[skill_combat]] · [[skill_avatar_characters]])
Source: `previews/animation-combat/` · `previews/animation/` · `previews/animated/` · `previews/sprite-sheet-animation/`
- Minimum combat set (motion pack standard): idle, strike (light/heavy), block, dodge, hit-react, death. Add per weapon: unarmed, dagger, one-hand sword.
- Pro libraries ship 170-340 clips per weapon style, but a Roblox game needs ~10-15 well-made ones.
- Root motion vs in-place: Roblox Animator plays in-place; move the HumanoidRootPart from script during dashes/lunges, don't bake travel into the clip.
- Mannequin-colored previews (one flat color + gray floor grid) make poses easy to read; test your rigs the same way.
- Pose readability: strong silhouettes, wide stance on strikes, anticipation frame before each hit, short hold on impact.
- Sprite/pixel animation counts: idle 4-6 frames, walk 6-8, attack 4-6, hit 2-3. Same rhythm works as keyframe count guide for blocky R6 rigs.
- Character packs pair each character with the same animation set, so share one AnimationController set across NPC types.
- Stylized 3D chibi packs (big head, small body) read well at Roblox camera distance.
- HSP: player needs idle, walk, run, crouch, flashlight raise, hurt; monster needs idle, stalk, lunge, attack.
Related: [[c_hit_impact_vfx]] · [[lesson_blender_blocky_character]] · [[model_making]]
Linked from: [[n_animation_audio_gotchas]]

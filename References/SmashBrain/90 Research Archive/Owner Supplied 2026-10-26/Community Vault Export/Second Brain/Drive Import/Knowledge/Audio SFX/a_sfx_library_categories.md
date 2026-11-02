> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-audio-sfx
source: "Google Drive folder 'aihivemind' (brain/audio_sfx), imported 2026-10-23, scrubbed"
---
# SFX Library Categories to Collect
Skills: [[skill_audio_sfx]] (+ [[skill_combat]], [[skill_ui_gui]])
Source: `sfx/01-button-click`, `sfx/14-sword-swing-whoosh`, `sfx/15-sword-hit-metal`, `sfx/27-spell-cast-charge`
- Packs group sounds as: UI (clicks, toggles, taps, confirm/back), weapons (swing whoosh, hit metal, bow, axe), magic (charge, cast, impact), sci-fi swords.
- UI: short (<0.15s), dry, consistent pitch family; separate sounds for hover, click, confirm, error, purchase.
- Swing whoosh + hit metal are separate: play whoosh on swing start, impact only on confirmed hit.
- Spell: charge loop while holding + release burst; fade loop out with TweenService on Volume.
- Randomize PlaybackSpeed 0.9-1.1 per play to avoid repetition fatigue.
- Put sounds in SoundGroups (UI, SFX, Music, Ambient) so settings sliders control each.
- Spatial sounds: parent Sound to a Part/Attachment; RollOffMaxDistance ~60-120 for combat.
- Free/licensed packs need re-upload via Asset Manager; check licence before use.
- HSP: prioritize ambient forest loop, footsteps per material, door creak, radio static, monster stinger.
Related: [[a_combat_animation_juice]] · [[a_combat_vfx_pack_catalog]]
Linked from: [[i_sound_object_rolloff]]

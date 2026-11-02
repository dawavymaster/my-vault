> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-audio-sfx
source: "Google Drive folder 'aihivemind' (brain/audio_sfx), imported 2026-10-23, scrubbed"
---
# SFX Library Checklist (categories a game needs)
Skills: [[skill_audio_sfx]] (+ [[skill_ui_gui]] · [[skill_horror_design]])
Source: `previews/sound-effects-*/` · `previews/music/` · `previews/cinematic/`
- UI sounds list (retro RPG pack is a good checklist): hover, confirm, decline/back, buy, sell, equip, use item, save, pause, error, notification. Give each a different pitch/shape so players learn them.
- Keep UI sounds short (<0.3 s) and quiet (Volume 0.3-0.5); vary PlaybackSpeed 0.95-1.05 to avoid repetition.
- Whoosh family: light swing, heavy swing, fireball, energy/anime, bubble. Play whoosh on swing start, impact on hit frame.
- Impact/hit & punch: layer a thump (low) + crack (high). Swords add scabbard draw/sheathe and armor/shield clank.
- Voice packs: damage grunts, encounter phrases per NPC, announcer lines, "sneak failed" reactions. Short barks make NPCs feel alive; randomize from 3-5 variants.
- Ambience: looped beds (city, nature, wind, drone) + one-shot sweeteners. Horror packs: old locations, creaks, distant drones, PSX-style lo-fi.
- Vehicle: engine loop (pitch by speed), tyres, crashes, doors, horns, sirens, fly-by.
- Music: separate menu loop, explore loop, tension, chase; cinematic trailer cues for intros.
- Roblox: SoundGroups (Music, SFX, UI, Ambience) wired to settings sliders; 3D sounds parented to Parts with RollOffMaxDistance set.
- HSP: forest bed (wind + insects) by day, drone + distant cracks at night; footsteps per material.
Related: [[c_settings_and_notifications_ui]] · [[c_hit_impact_vfx]] · [[horror_ui_extras]]
Linked from: [[c_intro_title_and_dialogue]]

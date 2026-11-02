> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-audio-sfx
source: "Google Drive folder 'aihivemind' (brain/audio_sfx), imported 2026-10-23, scrubbed"
---
# Audio Bus Structure and Sidechain Ducking
Skills: [[skill_audio_sfx]] (+ [[skill_horror_design]])
Source: `roblox-docs/resources/beyond-the-dark/sound-design`, `resources/mystery-of-duvall-drive/designing-dark-soundscapes`, `studio/explorer` (SoundService-*)
- Build a mixer tree of SoundGroups in SoundService: Master > Groups (Ambience, Foley, Music, Objects) > Buses (Footsteps, Doors, Creatures, Announcements).
- Set each Sound.SoundGroup to its bus so one volume slider/effect controls the category.
- Priority tiers (Duvall Drive): MainOut > High (GUI, ProgressionCues), Medium (CharacterMovement, Physics, Props), Low (AmbienceBeds, Drones, Music, SpotAmbience).
- Sidechain ducking: CompressorSoundEffect on the low bus with SideChain = the important bus; ex values Threshold -43, Ratio ~36, Attack 0.1, Release 0.25. Ambience dips when key sounds play.
- Sound emitters: parent sounds to parts/attachments in the world (fish tank, river, rain) for 3D falloff; group by area (Exterior/Interior/Attic folders).
- Room tone: EqualizerSoundEffect / Reverb per room; ReverbSoundEffect on a cave SoundGroup.
- Effects stack on Sounds too: ChorusSoundEffect for sci-fi hums.
- HSP: duck forest ambience under monster cues and UI warnings; separate Footsteps bus to fake surface types.
Related: [[horror_lighting_moods]] · [[g_duvall_house_production]]
Linked from: [[i_sound_object_rolloff]] · [[n_animation_audio_gotchas]]

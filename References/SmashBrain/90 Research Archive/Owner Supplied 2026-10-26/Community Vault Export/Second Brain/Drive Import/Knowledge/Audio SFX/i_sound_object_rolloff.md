> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-audio-sfx
source: "Google Drive folder 'aihivemind' (brain/audio_sfx), imported 2026-10-23, scrubbed"
---
# Sound Object Placement and Roll-Off
Skills: [[skill_audio_sfx]] (+ [[skill_horror_design]], [[skill_ui_gui]])
Source: `creator-docs/content/en-us/sound/objects.md`, `.../sound/groups.md`, `.../sound/dynamic-effects.md`
- Where the `Sound` lives decides type: in a Part = positional (size matters), in an Attachment = point source, in SoundService/Workspace = flat background (no pan).
- Volumetric audio (SoundService.VolumetricAudio = Enabled): standing inside a part with a Sound surrounds you - rain zones, concerts.
- `Volume` 0-10, multiplicative; rarely need above 2.
- `RollOffMinDistance` = full volume radius; `RollOffMaxDistance` = fade end.
- `RollOffMode`: Inverse (sharp early fade, realistic), Linear (even fade, silent at max), InverseTapered and LinearSquare (approach silence at max). Low max distance with Inverse/Linear cuts off abruptly.
- `PlaybackSpeed` 2 = double speed and 1 octave up; random 0.9-1.1 hides repeated SFX.
- `TimePosition` jumps within the track; `Looped` for music/ambience.
- UI clicks: Sound in SoundService, LocalScript on button `Activated`, wait `sound.Loaded` if not `IsLoaded`.
- SoundGroup `Volume` multiplies children (0-10) - master Music/SFX sliders. Effects (Reverb, EQ, Echo, Compressor...) go in a Sound or SoundGroup.
- Doc gotcha: sample `if musicTrack not musicTrack.IsPlaying` is missing `and`.
- HSP: forest ambience = big volumetric part; monster growl Attachment, Inverse, Min 10 / Max 120.
Related: [[f_audio_api_2d_3d]] · [[g_audio_bus_sidechain_mix]] · [[a_sfx_library_categories]] · [[f_settings_menu_sliders]]

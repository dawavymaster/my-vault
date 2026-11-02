> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-animation
source: "Google Drive folder 'aihivemind' (brain/animation), imported 2026-10-23, scrubbed"
---
# Animation and Audio Gotchas
Skills: [[skill_animation]] (+ [[skill_audio_sfx]] [[skill_npcs_ai]])
Source: `nonlooped/roblox-suite/roblox-animation`, `roblox-audio`, `sentinelcore/roblox-skills/roblox-animations`
- Load via `Animator:LoadAnimation`, never Humanoid (deprecated). AnimationController needs an Animator child.
- Player character anims: LocalScript (replicates from owner). NPC anims: server Script so all see them.
- Give idle/move/action different AnimationPriority; fade in actions (`Play(0.1)`) to avoid snaps.
- Use `GetMarkerReachedSignal("Hit")` for timing, not polling TimePosition. Markers need re-upload after adding.
- `Stopped` firing instantly = zero-length or Looped wrong. Preload anims to avoid first-play hitch.
- New audio graph: AudioPlayer -> Wire -> AudioEmitter (parented to a part/attachment for 3D) or AudioDeviceOutput. No Wire = silence.
- AudioEmitter under SoundService does nothing for 3D. DistanceAttenuation is a curve (NumberSequence), not one number.
- `SoundService.AmbientReverb` only affects legacy Sound objects.
- Gameplay outcomes never trust client audio state; preload key SFX for mobile.
- Third-party audio IDs may be permission-locked; own or grant your assets.
Related: [[f_audio_api_2d_3d]] · [[g_audio_bus_sidechain_mix]] · [[e_animation_editor_curves_ik]] · [[c_combat_animation_sets]]

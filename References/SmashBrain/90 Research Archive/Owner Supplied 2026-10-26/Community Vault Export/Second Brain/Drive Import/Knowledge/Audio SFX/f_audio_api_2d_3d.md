> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-audio-sfx
source: "Google Drive folder 'aihivemind' (brain/audio_sfx), imported 2026-10-23, scrubbed"
---
# New Audio API: 2D UI Sounds and 3D Positional Sound
Skills: [[skill_audio_sfx]] (+ [[skill_ui_gui]])
Source: `roblox-docs/tutorials/add-2D-audio`, `roblox-docs/tutorials/add-3D-audio`, `roblox-docs/tutorials/add-voice-chat`, `roblox-docs/tutorials/add-text-to-speech`
- 2D UI sound: AudioPlayer -> Wire -> AudioDeviceOutput, placed under the ScreenGui/button.
- Play on button state changes (hover, press) for tactile UI.
- 3D: AudioEmitter on a part + AudioListener on camera/character; volume falls off with distance.
- Voice chat scripts (team chat, time-based chat) live in ServerScriptService; push events from ReplicatedStorage.
- Text-to-speech: AudioTextToSpeech can voice NPC/prop lines.
- SoundRandomizer script varies pitch/clip so repeated sounds feel natural.
- HSP: 3D emitters on radio, wind, distant creature calls.
Related: [[f_settings_menu_sliders]]
Linked from: [[i_sound_object_rolloff]] · [[n_animation_audio_gotchas]]

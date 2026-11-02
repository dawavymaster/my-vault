> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# VoiceChatService Audio API

> [!success] Released
> Checked 2026-10-22. [Audio objects](https://create.roblox.com/docs/audio/objects).

`VoiceChatService` is the switch for the microphone path that the new audio graph uses.

- `UseAudioApi = Enabled` is required before `AudioDeviceInput` and [[Audio Speech to Text]] see the mic.
- `EnableDefaultVoice` defaults to on. Turning a microphone on then also broadcasts spatial voice. Turn this off when you only want speech-to-text or a local mic effect.
- Who is allowed to use voice, and what you must not do with it, is [[Voice Chat Policy]]. This note is only the API switch.
- `SoundService.ListenerLocation` still decides where the listener sits. See [[Audio 2D and 3D Wiring]]. `Default` parents that listener to the camera when voice chat is enabled.

Do not record or forward raw microphone audio off Roblox. The policy note is the rule. The API will not stop you from wiring a mic into a system you should not build.

## Links
[[Audio Speech to Text]] · [[Audio Objects]] · [[Voice Chat Policy]] · SoundService · [[Engine Services]]

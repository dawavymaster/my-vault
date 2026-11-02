> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# VoiceChatService

> [!success] Checked 2026-10-22
> [VoiceChatService](https://create.roblox.com/docs/reference/engine/classes/VoiceChatService). The class page does not mark this service or its own members deprecated. Who may use voice is [[Voice Enabled Check]].

`VoiceChatService` is the high-level voice setup. The class page publishes four properties and two methods, and no events of its own.

- `UseAudioApi` is an `AudioApiRollout`. `Enabled` parents an `AudioDeviceInput` to each voice-eligible `Player`, an `AudioEmitter` to that player's `Character`, and an `AudioListener` to `Workspace.CurrentCamera`. `Disabled` keeps voice on an internal-only system. `Automatic` currently means `Disabled`. The same paragraph says that in the future `Automatic` will mean `Enabled`.
- `EnableDefaultVoice` makes each voice-eligible player heard through their character. With `UseAudioApi` enabled, turning this off removes that default setup and leaves `AudioDeviceInput` working. With `UseAudioApi` disabled, turning this off disables voice chat. See [[VoiceChatService Audio API]].
- `DefaultDistanceAttenuation` is the curve for those generated emitters. It applies only when `EnableDefaultVoice` and `UseAudioApi` are both enabled. The page does not list the enum values.
- `EnableVoiceVolumeControls` is a `RolloutState`. `Enabled` shows Roblox's global voice slider and per-user volume controls. `Disabled` hides them. Creators can still build their own. `Default` follows the feature default, and the page does not say which state that is. If `UseAudioApi` is disabled, this property does nothing and the built-in controls stay hidden.
- The property dump marks all four `ReadOnly` and `ReadSafe`. `UseAudioApi`, `EnableDefaultVoice`, and `DefaultDistanceAttenuation` have PluginSecurity read and write. `EnableVoiceVolumeControls` has RobloxScriptSecurity read and write. All four can load and save. The descriptions talk about turning `EnableDefaultVoice` off. They do not say a normal game script can write it.
- `IsVoiceEnabledForUserIdAsync` yields a boolean and can throw if the HTTP call fails. A client may check only the local player. A server may check only players in that server. Security is `None`. Thread safety is `Unsafe`.
- `GetChatGroupsAsync` is server-only, yields, and has the same security and thread safety. It takes the players to evaluate and returns a sorted array of arrays of chat-group id strings. Players who share an id are eligible to voice chat, based on age-check status, voice eligibility, and communication settings. Ids belong to this universe, can change, and must not be stored after the user leaves. The page does not say the outer array lines up with the input list, and it does not say the sort key. Studio runs this only in Team Test. The place must enable Chat & Voice Groups APIs under Experience Settings > Communication, and you must agree to the Roblox Terms of Use.

## Links
[[Voice Enabled Check]] · [[VoiceChatService Audio API]] · [[Audio Speech to Text]] · [[Audio Emitter and Listener]] · [[Audio Objects]] · SoundService · [[Engine Services]]

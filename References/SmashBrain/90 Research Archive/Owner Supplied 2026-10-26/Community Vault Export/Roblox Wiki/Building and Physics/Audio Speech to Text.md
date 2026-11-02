> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Audio Speech to Text

> [!success] Released
> Checked 2026-10-22. [Audio objects](https://create.roblox.com/docs/audio/objects).

`AudioSpeechToText` turns microphone audio into text. The audio has to follow Community Standards.

Setup from the guide:

1. `VoiceChatService.UseAudioApi = Enabled`.
2. Under SoundService: `AudioDeviceInput`, `AudioSpeechToText` with `Enabled` on, and a Wire from the input to the speech object.
3. At runtime set `AudioDeviceInput.Player` to the local player. That chooses whose microphone is captured.

Turning the microphone on also turns on spatial voice, because `VoiceChatService.EnableDefaultVoice` defaults to on. Set that property off if you want speech-to-text without broadcasting the voice. See [[Voice Chat Policy]].

Language detection is automatic. The guide lists Arabic, Chinese Simplified, Chinese Traditional, English, French, German, Indonesian, Italian, Japanese, Korean, Polish, Portuguese, Spanish, Russian, Turkish, Thai, and Vietnamese.

Match phrases loosely yourself: lowercase, strip punctuation, split on spaces, then compare to a word list. The engine does not ship a command parser.

The resulting text is still user text. Filter it before other players can see it. See [[Text Filtering]].

## Links
[[Audio Objects]] · [[Voice Chat Policy]] · [[Text Filtering]] · [[TextChatService]] · [[Building and Physics]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Audio Text to Speech

> [!success] Released
> Checked 2026-10-22. [Audio objects](https://create.roblox.com/docs/audio/objects).

`AudioTextToSpeech` turns a string into a voice. The text has to follow Community Standards. The cap is **300 characters per request**.

2D path: `AudioTextToSpeech`, `AudioDeviceOutput`, and a Wire from the speech object to the output, all under SoundService.

3D path: the same listener setup as [[Audio 2D and 3D Wiring]], then `AudioTextToSpeech`, `AudioEmitter`, and a Wire from speech to emitter, parented under the speaking part.

`VoiceId` picks the voice. The guide's English set is 1 British male, 2 British female, 3 and 5 US male, 4 and 6 US female, 7 Australian male, 8 Australian female, 9 and 10 retro, 11 host. Other listed ids: Spanish 101/102, German 201/202, Italian 301/302, French 401/402, Mandarin 501/502, Hindi 601/602, Japanese 701/702, Arabic 801/802, Korean 901/902, Portuguese 1001/1002.

`AutoLocalize` translates the input into the player's language and picks a matching voice. Reused lines can be baked with `AssetService:CreateAssetAsync()` so you are not synthesizing the same sentence on every join.

Do not pipe player-written text into TTS without [[Text Filtering]] first.

## Links
[[Audio Objects]] · [[Audio 2D and 3D Wiring]] · [[Text Filtering]] · [[AssetService]] · LocalizationService · [[Building and Physics]]

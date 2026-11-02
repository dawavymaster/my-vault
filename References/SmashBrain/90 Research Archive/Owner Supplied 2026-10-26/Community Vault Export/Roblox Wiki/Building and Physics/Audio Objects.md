> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Audio Objects

> [!success] Current audio graph
> Checked 2026-10-22. [Audio objects](https://create.roblox.com/docs/audio/objects). The docs now discourage `Sound`, `SoundGroup`, and `SoundEffect` in favor of this graph. Existing [[Sound Objects and 3D Audio]] still play.

Audio is a graph of producers, effects, consumers, and wires.

| Object | Job |
|---|---|
| `AudioPlayer` | Loads `Asset` and plays it. `AssetId` is deprecated. `Play()` and `Stop()` replicate from the server. |
| `AudioEmitter` | Broadcasts from its parent. Silent unless that parent is an Attachment, a Camera, or a PVInstance. |
| `AudioListener` | Hears emitters. Silent unless its parent is an Attachment, a Camera, or a PVInstance. |
| `AudioDeviceOutput` | The player's speakers or headphones. |
| `AudioDeviceInput` | The player's microphone. |
| `AudioTextToSpeech` | Writes speech from a string. See [[Audio Text to Speech]]. |
| `AudioSpeechToText` | Writes text from a microphone. See [[Audio Speech to Text]]. |
| `Wire` | Carries one pin to another. A cycle leaves `Connected` false. See [[Audio Wire]]. |

Effects sit on the wire path. The guide names `AudioEqualizer`, `AudioCompressor`, and `AudioReverb` as the examples (muffled rain, a volume ceiling, room reflections). The reverb class ranges are [[AudioReverb]].

Nothing is heard until a Wire connects a producer to something that ends at an `AudioDeviceOutput`. Parenting an `AudioPlayer` to a part does not by itself make 3D sound. That path is [[Audio 2D and 3D Wiring]]. Occlusion, diffraction, and echo are the global switch on [[Acoustic Simulation]].

## Links
[[Audio Wire]] · [[Audio Emitter and Listener]] · [[AudioReverb]] · [[Audio 2D and 3D Wiring]] · [[Audio Text to Speech]] · [[Audio Speech to Text]] · [[Sound Objects and 3D Audio]] · SoundService · [[Building and Physics]]

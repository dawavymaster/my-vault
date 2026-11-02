> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Audio 2D and 3D Wiring

> [!success] Released
> Checked 2026-10-22. [Audio objects](https://create.roblox.com/docs/audio/objects).

## 2D

Non-directional. Same volume everywhere. Under `SoundService`:

1. `AudioPlayer` with `Asset`, `Looping`, and `Volume`. `AssetId` is deprecated. `Volume` is 0 to 10 and `PlaybackSpeed` is 0 to 20. Checked 2026-10-22 on [AudioPlayer](https://create.roblox.com/docs/reference/engine/classes/AudioPlayer).
2. `AudioDeviceOutput`.
3. A `Wire` whose `SourceInstance` is the player and whose `TargetInstance` is the output.

## 3D

Directional. Six pieces: player, emitter, listener, device output, and two wires.

1. Set `SoundService.ListenerLocation` before you rely on a listener.
   - `Default` parents a listener to `Workspace.CurrentCamera` in experiences that enable voice chat.
   - `None` creates nothing. Make the listener yourself.
   - `Character` parents it to the local character.
   - `Camera` parents it to `CurrentCamera`.
2. `Character` or `Camera` also creates an `AudioDeviceOutput` under SoundService at runtime, and wires the listener to it.
3. Under the part that should speak: `AudioPlayer`, `AudioEmitter`, and a Wire from the player to the emitter.
4. `DistanceAttenuation` is not a script property. `DistanceAttenuationMode` defaults to `Custom`, and `SetDistanceAttenuation` is the curve in that mode. Any other mode ignores that curve and uses `DistanceAttenuationBounds`, which defaults to 4 through 10000. The audio-objects guide's example curve is half volume at 50 studs and silence at 70. That example is not a limit.

Call `AudioPlayer:Play()` from a script once the wire exists. Cosmetic one-shots still belong on the client. The asset must be public or shared with the experience, same as a Sound. See [[Audio Asset Privacy]].

## Links
[[Audio Objects]] · [[Audio Emitter and Listener]] · [[Audio Wire]] · [[Sound Objects and 3D Audio]] · [[Audio Asset Privacy]] · [[Building and Physics]]

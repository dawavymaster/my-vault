> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Sound Objects and 3D Audio

A Sound plays an audio asset. Where you parent it decides whether it is 2D (everywhere) or 3D (heard from a position, quieter with distance).

- **Basics:** `SoundId`, `Volume`, `PlaybackSpeed`, `Looped`, `Play()`, `Stop()`, `Ended`, `IsLoaded`/`Loaded`.
- **2D:** parent to SoundService, a ScreenGui or the camera for music and UI clicks. `SoundService:PlayLocalSound(sound)` for one-off client sounds.
- **3D:** parent to a BasePart or [[Attachments|Attachment]]. Tune `RollOffMinDistance`, `RollOffMaxDistance`, `RollOffMode` (Inverse, Linear, InverseTapered, LinearSquare).
- **Mixing:** put sounds in SoundGroups (Music, SFX) for volume sliders and effects (reverb, EQ).
- **New audio graph:** [[Audio Objects]] replace this for new work. The current docs discourage `Sound`, `SoundGroup`, and `SoundEffect`. Existing sounds keep playing.
- **Gotcha:** audio assets must be public or permitted for your experience, or they silently fail.
- **Tip:** play cosmetic sounds on the client to save bandwidth.

## Links
[[Building and Physics]] · [[Audio Objects]] · [[Audio 2D and 3D Wiring]] · [[Attachments]] · [[Animator and AnimationTrack]] · [[ParticleEmitters]] · [[Client-Server Model]] · [[Roblox Wiki]]

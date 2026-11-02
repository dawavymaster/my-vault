> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Audio Emitter and Listener

> [!success] Checked 2026-10-22
> [AudioEmitter](https://create.roblox.com/docs/reference/engine/classes/AudioEmitter) and [AudioListener](https://create.roblox.com/docs/reference/engine/classes/AudioListener).

An emitter broadcasts every stream wired to its `Input`. A listener records nearby emitters on its `Output`. Position defaults to the parent. The parent has to be an `Attachment`, a `Camera`, or a `PVInstance`. Any other parent makes the emitter silent or the listener hear nothing.

They hear each other only when `AudioInteractionGroup` matches. The pages do not say what an empty group does.

`DistanceAttenuationMode` defaults to `Custom`. In that mode, `SetDistanceAttenuation` is the curve. Any other mode ignores that curve and uses `DistanceAttenuationBounds`, which defaults to 4 through 10000. The page does not name the unit. The `DistanceAttenuation` property itself is not script-readable. Angle curves use `SetAngleAttenuation`. Keys are 0 to 180 and volumes are 0 to 1.

`SimulationFidelity` is deprecated. If the emitter and the listener disagree, the less detailed option is used.

Acoustic muffling, bending, and echo need `AcousticSimulationEnabled` true on both the emitter and the listener. The global switch is still [[Acoustic Simulation]].

## Links
[[Audio Objects]] · [[Audio Wire]] · [[Audio 2D and 3D Wiring]] · [[Acoustic Simulation]] · [[Building and Physics]]

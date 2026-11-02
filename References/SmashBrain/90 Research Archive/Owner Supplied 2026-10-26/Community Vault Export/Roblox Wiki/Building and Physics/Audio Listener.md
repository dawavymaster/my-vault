> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Audio Listener

> [!warning] Checked 2026-10-22
> [AudioListener](https://create.roblox.com/docs/reference/engine/classes/AudioListener). The opening says a parent that is not an `Attachment`, `Camera`, or `PVInstance` hears nothing. `PositionInstance` says the listener can hear from another instance when `PositionType` is `Instance`.

`AudioListener` records nearby `AudioEmitter`s. It has no input pin. `GetInputPins` returns none. `GetOutputPins` returns `Output` only. `GetConnectedWires` says it has one `Output` pin.

- `PositionType` defaults to `ListenerPositionType.Parent`. It loads and saves. The page names `Instance` as the other mode and does not list further items.
- When the parent is an `Attachment`, a `Camera`, or a `PVInstance`, that parent's world `CFrame` is used. The opening says any other parent hears nothing.
- `PositionInstance` applies only when `PositionType` is `ListenerPositionType.Instance`. An instance with no position, or `nil`, hears nothing. It loads and saves. The page publishes no default.
- `AudioInteractionGroup` is a string. Emitters that share a group can be heard. It loads and saves. The page publishes no default and no character limit.
- `AcousticSimulationEnabled` loads and saves. The page publishes no default. Occlusion, diffraction, and reverberation also need the emitter property set to `true`.
- The angle and distance properties are internal. Scripts cannot read them. `SetAngleAttenuation` keys are `0` through `180` and volumes are `0` through `1`, and a table of up to 400 pairs is supported. An empty or `nil` table uses a constant volume of `1`. `GetAngleAttenuation` returns an empty table while that default is in use. `SetDistanceAttenuation` uses distance keys of `0` or greater, the same volume range, and the same pair cap. An empty or `nil` table uses a constant volume of `1` everywhere. The page publishes no hearing distance.
- `GetAudibilityFor` returns a float from `0` to `1` after distance and angle attenuation on both the emitter and the listener.
- `SimulationFidelity` loads and saves. The dump marks it deprecated. The page publishes no default and no enum items. If the listener and the emitter disagree, the less detailed option is used.

`WiringChanged` describes its pin as the pin the wire targets. `GetInputPins` says this listener has no input pin.

## Links
[[Audio Limiter]] · [[Audio Emitter and Listener]] · [[Audio Wire]] · [[Audio Objects]] · [[Building and Physics]]

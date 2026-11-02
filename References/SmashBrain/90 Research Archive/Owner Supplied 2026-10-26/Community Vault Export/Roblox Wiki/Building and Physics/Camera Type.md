> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Camera Type

> [!success] Checked 2026-10-22
> [Camera](https://create.roblox.com/docs/reference/engine/classes/Camera) and [CameraType](https://create.roblox.com/docs/reference/engine/enums/CameraType).

`Camera.CameraType` is what the default camera scripts read each frame. `Scriptable` means those scripts do not move or update the camera. For every other type, `CameraSubject` is the object whose position `Focus` follows.

The enum says `Attach`, `Watch`, `Track`, and `Follow` need a valid subject. It does not say that about `Fixed`, `Custom`, or `Orbital`.

`CameraSubject` cannot be set to nil. That write reverts to the previous value. The default scripts follow the local `Humanoid`, including its state and `CameraOffset`, or follow a `BasePart`. A `VehicleSeat` gets a vertical offset. Set the subject back to the local character's `Humanoid` to restore the default follow.

| Type | What the enum says |
|---|---|
| `Fixed` | The camera stays still. |
| `Attach` | Moves with the subject at a fixed offset and rotates as the subject rotates. |
| `Watch` | Stays still and rotates to keep the subject centered. |
| `Track` | Moves with the subject and does not rotate on its own. |
| `Follow` | Moves with the subject and rotates to keep it centered. |
| `Custom` | The mode the Roblox core scripts use. |
| `Scriptable` | No default behavior. |
| `Orbital` | Y stays fixed, and the camera can rotate around the player. |

`Player.CameraMode` is a different property. See [[Player Camera Mode]].

## Links
Camera · [[Player Camera Mode]] · [[Humanoid Basics]] · [[VehicleSeat]] · [[Building and Physics]]

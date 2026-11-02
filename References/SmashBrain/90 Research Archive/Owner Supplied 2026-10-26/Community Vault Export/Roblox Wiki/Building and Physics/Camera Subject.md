> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Camera Subject

> [!success] Checked 2026-10-22
> [Camera.CameraSubject](https://create.roblox.com/docs/reference/engine/classes/Camera#CameraSubject).

`CameraSubject` is an `Instance`. The dump is `ReadWrite`. Read and write security are both `None`. It can load and it can save.

The page says the property accepts a variety of instances. It names these cases for the default camera scripts:

- `Humanoid`. The scripts follow the local character's humanoid, including that humanoid's current state and `CameraOffset`. The page calls that humanoid the default value, and it says to restore the default by setting the subject to it.
- `BasePart`. The scripts follow that part's position. A `VehicleSeat` gets a vertical offset.

The page does not name any other class. It says the property cannot be set to `nil`. That write reverts to the previous value.

On the same class page, some `CameraType` values need a valid subject. For every type except `Scriptable`, the subject is the object whose position `Focus` is set to. The `Focus` section says the default scripts set `Focus` to follow the subject, usually a `Humanoid`. `Focus` does not update when the type is `Scriptable`, or when those scripts are not running.

## Links
[[Current Camera]] · [[Camera Type]] · Camera · [[Humanoid CameraOffset]] · [[VehicleSeat]] · [[Humanoid Basics]] · [[Building and Physics]]

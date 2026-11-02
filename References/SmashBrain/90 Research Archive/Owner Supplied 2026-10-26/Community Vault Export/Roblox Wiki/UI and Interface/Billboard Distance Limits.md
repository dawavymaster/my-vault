> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Billboard Distance Limits

> [!success] Checked 2026-10-22
> [BillboardGui](https://create.roblox.com/docs/reference/engine/classes/BillboardGui).

`MaxDistance` hides the billboard past that many studs. The default is `0` or `inf`, which means it never hides.

`DistanceLowerLimit` stops the billboard from drawing any larger once the camera is closer than that many studs. The default is 0, so it can grow until the camera is on top of it.

`DistanceUpperLimit` stops it from drawing any smaller once the camera is farther than that many studs. The default is `-1`, and any value below 0 turns the limit off.

`CurrentDistance` is the studs from the camera. Its changed signal does not fire unless `DistanceStep` is greater than 0. `DistanceStep` defaults to 0.

## Links
BillboardGui · [[UI Performance]] · [[UI and Interface]]

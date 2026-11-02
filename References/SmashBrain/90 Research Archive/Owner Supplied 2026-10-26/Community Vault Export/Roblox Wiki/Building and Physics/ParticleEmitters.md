> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ParticleEmitters

A ParticleEmitter spawns many small 2D sprites for effects like sparkles, smoke, fire, coins and magic. Parent it to a part (emits from the part's volume/surface) or an Attachment (emits from a point).

- **Parent:** a `BasePart`, or an `Attachment` on one. A part emits from its bounds. An attachment emits from a point. Checked 2026-10-22 on [ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter).
- **Rate:** particles per second while `Enabled` is true. Changing `Rate` does not change particles that are already alive. The page does not publish a maximum rate.
- **Lifetime:** a [[NumberRange]]. `Enabled = false` stops new particles. Ones already alive stay until they expire.
- **Bursts:** `Emit(count)` spawns that many immediately. The count defaults to 16.
- **Motion:** `Speed`, `SpreadAngle`, `Acceleration`, `Drag`, `RotSpeed`, `LockedToPart`.
- **Look:** `Texture`, `Color`, `Size`, `Transparency`, `LightEmission`, `FlipbookLayout`. Particles face the camera unless `Orientation` follows their velocity.
- **Performance:** keep rate and lifetime low. Disable emitters far from the player.
- **Gotcha:** `Emit` on the server replicates. Fire cosmetic bursts on the client.

## Links
[[Building and Physics]] · [[NumberSequence]] · [[ColorSequence]] · [[Attachments]] · [[Beams]] · [[Trails]] · [[Bloom and SunRays Effects]] · [[Part Count Performance]] · [[Client-Server Model]] · [[Roblox Wiki]]

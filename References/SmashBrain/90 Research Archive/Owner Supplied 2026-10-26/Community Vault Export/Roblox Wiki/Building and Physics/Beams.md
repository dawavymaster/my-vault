> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Beams

A Beam draws a textured strip between two Attachments. Use it for lasers, light shafts, ropes, tractor beams and quest arrows.

- **Endpoints:** the beam and both attachments must be under `Workspace`, or the beam does not draw. Checked 2026-10-22 on [Beam](https://create.roblox.com/docs/reference/engine/classes/Beam).
- **Curve:** a cubic Bézier. `CurveSize0` is studs along `Attachment0`'s positive X. `CurveSize1` is studs along `Attachment1`'s negative X. `Segments` defaults to 10. Color and transparency need at least `n - 1` segments, where `n` is the number of keypoints. The page does not publish a maximum segment count.
- **Look:** `Texture`, `TextureMode` (Stretch, Wrap, Static), `TextureLength`, `TextureSpeed` (scrolling), `Color`, `Transparency`, `Width0`/`Width1`, `LightEmission`.
- **FaceCamera:** true keeps it flat toward the viewer (good for lasers).
- **Waypoint arrows:** a scrolling arrow texture from the player's HumanoidRootPart to the goal guides new players.
- **Gotcha:** if either attachment is missing or not in workspace, the beam disappears.

## Links
[[Building and Physics]] · [[Attachments]] · [[Trails]] · [[ParticleEmitters]] · [[RopeConstraint and SpringConstraint]] · [[Light Objects PointLight SpotLight SurfaceLight]] · [[Roblox Wiki]]

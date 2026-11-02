> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Beam Texture

> [!success] Checked 2026-10-22
> [Beam](https://create.roblox.com/docs/reference/engine/classes/Beam). `Texture`, `FaceCamera`, and `LightEmission` all save. The page publishes no default for any of the three. Width and curve offsets stay on [[Beam Width]].

`Texture` is a `ContentId`. A script can read and write it, and it saves. If it is not set, the beam is a solid line. The same solid line appears when the content id is invalid, or when the image has not loaded yet. The page does not publish a texture size. It says scaling comes from `TextureMode`, `TextureLength`, `Width0`, and `Width1`.

`TextureContent` is the `Content` value for the image on the beam. It supports asset URIs. `Content.none` shows a solid line colored by `Color`. It saves. The page does not say that writing `Texture` and writing `TextureContent` update each other.

`FaceCamera` is a boolean. A script can read and write it, and it saves. A beam is a 2D projection, so it may not be visible from every angle. `true` makes the beam face `CurrentCamera` no matter how it is oriented. The page does not publish a default. The sample sets `true`, and that assignment is an example.

`LightEmission` is a float. A script can read and write it, and it saves. The page says it should be set from 0 to 1. `0` uses normal blending. `1` uses additive blending. The page does not say a value outside that range is clamped. This property does not make the beam light the surroundings. `LightInfluence` is a different property: it is how much the environment's light affects the beam, and that one is clamped from 0 to 1.

## Links
[[Beam Width]] · [[Beams]] · [[Building and Physics]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Particle Texture

> [!success] Checked 2026-10-22
> [ParticleEmitter.Texture](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter#Texture). `Texture` is a `ContentId` and it saves. Acceleration stays on [[Particle Acceleration]].

`Texture` is a `ContentId`. It is the image rendered on particles. A script can read and write it. Read and write security are both `None`. It loads and it saves. Thread safety is `ReadSafe`. The capability is `Basic`.

That image is influenced by `Color`, `Transparency`, `LightInfluence`, and `LightEmission`. Textures with transparent backgrounds work best for particles. Color and transparency stay on [[Particle Color]]. Light emission and influence stay on [[Particle Light]].

The property text does not publish a default, and it does not publish a string format. The scratch sample assigns `"rbxassetid://1266170131"` and comments that it is a transparent image of a white ring. That assignment is an example.

`TextureContent` is on the same class page. It is a `Content`. A script can read and write it, and it loads and saves. Read and write security are both `None`. The page says it supports asset URIs. It calls `TextureContent` the `Content` equivalent of `Texture`, and it says assigning `TextureContent` updates `Texture`. The `Texture` property text does not name `TextureContent`. Neither sentence says that assigning `Texture` updates `TextureContent`.

No two sentences disagree.

## Links

[[Particle Acceleration]] · [[Particle Color]] · [[Particle Light]] · [[ParticleEmitters]] · [[Building and Physics]]

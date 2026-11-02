> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Particle Color

> [!warning] Checked 2026-10-22
> [ParticleEmitter.Color](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter#Color), [Transparency](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter#Transparency), and the [particle emitters guide](https://create.roblox.com/docs/effects/particle-emitters). Both properties save. Neither page publishes a default. The scratch sample's transparency comment names the value `size`.

`Color` is a `ColorSequence`. A script can read and write it, and it loads and saves. It tints the particle `Texture` over each particle's lifetime, and it uses that texture's alpha together with `Transparency`. The guide also describes picking one hue in the color square. The class page does not publish a default color. The scratch sample's white, orange, and red keypoints are an example, not a default.

A gradient uses the particle's age divided by its lifetime. The page's example is a particle that is 2 seconds into a 4 second life, which reads the color halfway through the sequence. That pair is an example, not a lifetime. Changing `Color` affects particles already alive and particles emitted later. When `LightEmission` is greater than 0, darker colors make particles look more transparent. The blend values stay on [[Particle Light]].

`Transparency` is a `NumberSequence`. A script can read and write it, and it loads and saves. `0` is fully visible. `1` is fully invisible and is not rendered. The guide says the same span as totally opaque to fully clear. The class page does not publish a default sequence. It says the property works like `Size` over time, and it uses the same age-over-lifetime read. A keypoint with a non-zero envelope picks a random value in that envelope for each particle when it emits. The page does not say what a value outside 0 to 1 does.

The scratch sample builds the transparency sequence with a comment that names the second argument `size`. The property text does not call that value a size. The sample values themselves still use `1` for fully clear and `0` for fully visible.

Emission direction stays on [[Particle Emission]]. Sequence time order stays on [[ColorSequence]] and [[NumberSequence]].

## Links
[[Particle Emission]] · [[ColorSequence]] · [[NumberSequence]] · [[Particle Light]] · [[ParticleEmitters]] · [[Building and Physics]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Trails

A Trail leaves a fading ribbon behind a moving object, drawn between two Attachments as they move. Classic for sword swings, speed boosts and cosmetic pet trails.

- **Setup:** two attachments. The distance between them is where the ribbon is drawn. Checked 2026-10-22 on [Trail](https://create.roblox.com/docs/reference/engine/classes/Trail).
- **Lifetime:** how long each segment lasts, in seconds. The default is 2. The range is 0.01 to 20. `Color` and `Transparency` are sequences across that lifetime.
- **Length:** `MinLength` is the studs the attachments must move before a new segment is created. Changing it only affects new segments. `MaxLength` defaults to 0, which means there is no maximum and segments expire by `Lifetime`. The page publishes no maximum for `MaxLength`.
- **Light:** `LightInfluence` is 0 to 1. `0` ignores the world light. `LightEmission` is a different property: 0 is normal blending and 1 is additive. Both change existing segments immediately.
- **FaceCamera:** true makes the ribbon face `CurrentCamera`. It also changes existing segments immediately.
- **Enabled:** false stops new segments. Segments already drawn last until their lifetime ends. `Clear()` removes them immediately.

## Links
[[Building and Physics]] · [[Attachments]] · [[Beams]] · [[ParticleEmitters]] · [[Humanoid Basics]] · [[Game Passes]] · [[Roblox Wiki]]

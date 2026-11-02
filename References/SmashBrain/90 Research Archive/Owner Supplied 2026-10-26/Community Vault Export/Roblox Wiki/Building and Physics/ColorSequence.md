> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ColorSequence

> [!success] Checked 2026-10-22
> [ColorSequence](https://create.roblox.com/docs/reference/engine/datatypes/ColorSequence) and [ColorSequenceKeypoint](https://create.roblox.com/docs/reference/engine/datatypes/ColorSequenceKeypoint).

A color sequence is two or more colors over time. Particle, beam, and trail color use it, and so does UIGradient.

- One `Color3` is the color at both ends. Two `Color3` values are time 0 and time 1.
- An array needs at least two keypoints and at most 20. The first time is 0 and the last time is 1.
- The sequence page says the times are non-descending. The keypoint page says intermediate times are ascending. The same split is on [[NumberSequence]].
- A keypoint is `ColorSequenceKeypoint.new(time, color)`. There is no envelope. The color's components must each be between 0 and 1. The engine interpolates in RGB, not HSV.

## Links
[[NumberSequence]] · [[ParticleEmitters]] · [[Beams]] · [[Trails]] · UIGradient · [[Building and Physics]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# NumberSequence

> [!success] Checked 2026-10-22
> [NumberSequence](https://create.roblox.com/docs/reference/engine/datatypes/NumberSequence) and [NumberSequenceKeypoint](https://create.roblox.com/docs/reference/engine/datatypes/NumberSequenceKeypoint).

A number sequence is the curve behind particle size, beam transparency, and UIGradient transparency. There is no method that samples it, because a keypoint can be random.

- One number makes a flat sequence. Two numbers are the value at time 0 and the value at time 1.
- An array needs at least two keypoints and at most 20. The first time is 0 and the last time is 1.
- The sequence page says the times are non-descending. The keypoint page says intermediate times are ascending. Keep both. Do not assume equal times are accepted.
- `Envelope` defaults to 0 and must be non-negative. The runtime value is chosen in `[value - envelope, value + envelope]`. The engine linearly interpolates both the value and the envelope between keypoints.

Two sequences are equal only when their keypoints match, even if the graphs look the same.

## Links
[[ColorSequence]] · [[ParticleEmitters]] · [[Beams]] · UIGradient · [[Building and Physics]]

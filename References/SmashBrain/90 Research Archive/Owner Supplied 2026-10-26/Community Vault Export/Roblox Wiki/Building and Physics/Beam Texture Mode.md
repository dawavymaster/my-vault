> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Beam Texture Mode

> [!warning] Checked 2026-10-22
> [Beam.TextureMode](https://create.roblox.com/docs/reference/engine/classes/Beam) and [Beam.TextureLength](https://create.roblox.com/docs/reference/engine/classes/Beam) on the Beam class page, the [beams guide](https://create.roblox.com/docs/effects/beams), and [TextureMode](https://create.roblox.com/docs/reference/engine/enums/TextureMode). Neither property publishes a default. Both save. Texture, FaceCamera, and LightEmission stay on [[Beam Texture]]. Width and curve offsets stay on [[Beam Width]].

`TextureMode` is a `TextureMode`. A script can read and write it, and it saves. The class page does not publish a default. The scratch sample sets `Wrap`, and that assignment is an example.

The enum items are:

- `Stretch` (0). The texture repeats `TextureLength` times across the beam's overall length.
- `Wrap` (1). The number of repetitions equals the beam's overall length in studs divided by `TextureLength`.
- `Static` (2).

`TextureLength` is a float. A script can read and write it, and it saves. The property text says it sets the length of the beam's texture, dependent on `TextureMode`. It does not name a unit by itself, and it does not publish a default. The sample sets `1` and comments that the repeating texture is 1 stud long. That sample uses `Wrap`, and the comment is not a stated default.

Under `Wrap` or `Static`, `TextureLength` is the divisor of the beam's length in studs. The repetitions equal that length divided by `TextureLength`. Under `Stretch`, `TextureLength` is a repetition count.

The class page, the beams guide, and the enum agree on those two formulas. The enum says `Static` is not supported for a beam and therefore behaves identically to `Wrap`. The class page and the beams guide describe `Static` with the same formula as `Wrap` and do not say it is unsupported. Both stay.

## Links
[[Beam Texture]] · [[Beam Width]] · [[Beams]] · [[Building and Physics]]

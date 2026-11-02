> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ForceField

> [!success] Checked 2026-10-22
> [ForceField](https://create.roblox.com/docs/reference/engine/classes/ForceField).

A force field blocks `Humanoid:TakeDamage`. Setting `Health` directly still damages the humanoid. It also stops an [[Explosion]] from breaking joints.

Parent it to the character model to cover every part in that model. Parent it to one part and a joint is protected only when both connected parts have a force field.

A `SpawnLocation` with `Duration` greater than 0 creates one when the character spawns. The default is 10 seconds. See [[Spawn Location Rules]].

`Visible` true shows the particle shell. On an R15 model named with a `Humanoid`, that shell comes from `UpperTorso`. Otherwise it comes from `Torso`. On a single part it comes from that part's position. Set `Visible` false to replace the shell with your own emitter.

## Links
[[Explosion]] · [[Humanoid Basics]] · [[Teams and Spawn Locations]] · [[Building and Physics]]

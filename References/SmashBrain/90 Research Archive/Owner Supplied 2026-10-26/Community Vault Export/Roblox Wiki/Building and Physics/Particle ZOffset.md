> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Particle ZOffset

> [!success] Checked 2026-10-22
> [ParticleEmitter.ZOffset](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter#ZOffset). Size stays on [[Particle Size]].

`ZOffset` is a float. It is the forward-backward render position of particles, in studs, and it does not change their size on the screen. A script can read and write it, and it loads and saves. Read and write security are both `None`. A change applies to particles already alive and to particles emitted later.

The value can be a fraction. The page says it is not like `GuiObject.ZIndex`, which is an integer. A positive value moves particles closer to the camera. A negative value moves them away. A sufficiently negative value can make particles render inside or behind the parent part. The page does not publish a default, and it does not name how negative that value has to be.

The scratch sample assigns `-1` and comments that this renders slightly behind the actual position. That assignment is an example. The page does not call `-1` the default.

No two sentences disagree.

## Links
[[Particle Size]] · [[ParticleEmitters]] · [[Building and Physics]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Explosion

> [!success] Checked 2026-10-22
> [Explosion](https://create.roblox.com/docs/reference/engine/classes/Explosion).

Parenting an explosion while the game is running sets it off immediately. It must be under `Workspace` for the visual and for the physical effect. A few seconds later it is unparented. That is not `Destroy()`, so connections stay connected.

`BlastRadius` is 0 to 100 studs. The picture stays the same size even at 0. `BlastPressure` does not fall off with distance. Every unanchored part inside the radius accelerates the same amount. Pressure does not decide which joints break.

`DestroyJointRadiusPercent` is 0 to 1 and is a fraction of the blast radius. It breaks `JointInstance` and `WeldConstraint` links inside that fraction. Other constraints are not broken. Set it to 0 if the neck joint should stay, which is what kills a humanoid. A [[ForceField]] on the model blocks that kill.

`Hit` fires for every part inside the radius, including parts behind an anchored wall, and it still fires when pressure is 0. A character is many parts, so the event can fire more than once for one player.

`ExplosionType.Craters` digs terrain about as wide as the blast radius, except in water. `CratersAndDebris` does the same thing as `Craters`. `Position` is world space. Changing it after the blast does not hit a second place. `TimeScale` is 0 to 1. `Visible` false still pushes parts. `LocalTransparencyModifier` is client-only, clamped 0 to 1, and does not change the physics.

## Links
[[ForceField]] · [[Weld and WeldConstraint]] · [[Humanoid Basics]] · [[Roblox Terrain]] · [[ParticleEmitters]] · [[Building and Physics]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Body Movers

> [!warning] Checked 2026-10-22
> [BodyVelocity](https://create.roblox.com/docs/reference/engine/classes/BodyVelocity), [BodyPosition](https://create.roblox.com/docs/reference/engine/classes/BodyPosition), [BodyGyro](https://create.roblox.com/docs/reference/engine/classes/BodyGyro), [BodyAngularVelocity](https://create.roblox.com/docs/reference/engine/classes/BodyAngularVelocity), and [RocketPropulsion](https://create.roblox.com/docs/reference/engine/classes/RocketPropulsion).

~~Those five class pages do not mark the classes deprecated.~~ The BodyVelocity and BodyGyro class pages carry the `Deprecated` tag in their page metadata (not in the body text), so treat body movers as deprecated and use constraints such as LinearVelocity, AlignPosition and AlignOrientation (checked 2026-10, source: https://create.roblox.com/docs/reference/engine/classes/BodyGyro.md). The lowercase aliases are deprecated: `velocity`, `maxForce`, `position`, `cframe`, `angularvelocity`, and `RocketPropulsion:fire()`.

`BodyVelocity:GetLastForce` is not implemented. It always returns the zero vector, and that method text says to use [[AlignPosition and AlignOrientation|AlignPosition]]. The class page does not name [[LinearVelocity and AngularVelocity]] as the replacement for the class.

`BodyPosition.ReachedTarget` fires when the parent is within 0.1 studs of the goal, and it does not fire again until `Position` changes. `BodyGyro` ignores the position part of its `CFrame`. `BodyAngularVelocity` uses the vector direction as the axis and the magnitude as radians per second.

`RocketPropulsion` applies no force until `Fire()`. `Abort()` stops it. `ReachedTarget` fires inside `TargetRadius` and does not change the force. `CartoonFactor` defaults to 0.7. A nil `Target` uses `TargetOffset` as the world position. The page does not name a replacement.

## Links
[[AlignPosition and AlignOrientation]] · [[LinearVelocity and AngularVelocity]] · [[Roblox Constraints Overview]] · [[Building and Physics]]

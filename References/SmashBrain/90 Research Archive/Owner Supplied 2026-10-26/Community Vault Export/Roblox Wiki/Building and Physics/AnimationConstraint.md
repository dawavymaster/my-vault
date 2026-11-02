> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# AnimationConstraint

> [!success] Released
> Checked 2026-10-22. [AnimationConstraint](https://create.roblox.com/docs/physics/constraints/animation).

`AnimationConstraint` holds two attachments a `Transform` CFrame apart. Animations write that transform.

- `IsKinematic = true` snaps the parts to the transform. They do not participate in physics.
- `IsKinematic = false` chases the transform with force and torque, capped by `MaxForce` and `MaxTorque`.

Use kinematic when the pose must match the animation exactly, such as a scripted door or a turret barrel. Use the force mode when something should be able to push back. A kinematic constraint will ignore that push.

This is not [[IKControl]]. The Motor6D class page says this constraint has superseded Motor6D for avatar rigs, and that `AvatarJointUpgrade` is the default for new experiences. A mechanical rig that does not need physics can still be a [[Motor6D Joints|Motor6D]]. The characters page still does not say whether that upgrade toggle is a beta. Confirm it in Studio.

## Links
[[IKControl]] · [[Motor6D Joints]] · [[Animator and AnimationTrack]] · [[Roblox Constraints Overview]] · [[Building and Physics]]

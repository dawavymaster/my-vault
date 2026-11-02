> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Humanoid Basics

The Humanoid is the object that turns a Model into a walking, jumping, health-having character. Player characters and most NPCs have one.

- **Health:** `Health`, `MaxHealth`, `TakeDamage(n)` (respects a [[ForceField]]; setting `Health` directly does not), `Died` event.
- **Movement:** `WalkSpeed` (default 16). Jumping uses `JumpPower` or `JumpHeight` depending on `UseJumpPower`. See [[Humanoid Jump]]. `HipHeight` and `AutoRotate` are separate. R15 hip height ignores the legs. See [[Humanoid HipHeight and FloorMaterial]] and [[Humanoid AutoRotate]].
- **Control:** `MoveTo(position)` times out after 8 seconds and `MoveToFinished` then reports false. See [[Humanoid MoveTo]]. `Move(direction)` and `Jump = true` are separate.
- **States:** `GetState()`, `ChangeState`, `SetStateEnabled`, and `StateChanged`. The method page does not name a state as disabled by default, and the enable change does not replicate. See [[Humanoid State Enable]]. The [characters](https://create.roblox.com/docs/characters) guide says the built-in machine runs one hard-coded state at a time with fixed transitions. The replacement, [[Character Controller Library]], is still a Studio beta. Do not ship a live game that requires that beta.
- **Deprecated calls:** `Humanoid:LoadAnimation` and `ApplyDescription` are marked deprecated on the class page. Use the child `Animator`, and `ApplyDescriptionAsync`. If other scripts also change the character, use `ApplyDescriptionResetAsync`. See [[Apply Humanoid Description]]. `PlayEmote` is deprecated in favor of `PlayEmoteAsync`.
- **Joints:** `StarterPlayer.AvatarJointUpgrade` replaces each character `Motor6D` with a force-limited and torque-limited `AnimationConstraint`. The Motor6D class page says that upgrade is the default for new experiences. The characters page does not say whether that toggle is still a beta. Confirm it in Studio. See [[Motor6D Joints]].
- **Parts:** the assembly root is expected to be named `HumanoidRootPart`, and a `Head` is expected to connect to the torso. On R15 the model's `PrimaryPart` is that root. On R6 it is the `Head`. A missing neck attachment kills the humanoid. See [[Humanoid Neck and Death]].
- **Gotcha:** set WalkSpeed on the server; clients can change their own anyway, so validate speed server side.
- **Animations** go through the Humanoid's child Animator.

## Links
[[Building and Physics]] · [[Humanoid Jump]] · [[Humanoid MoveTo]] · [[Humanoid AutoRotate]] · [[Humanoid Neck and Death]] · [[Humanoid State Enable]] · [[Humanoid HipHeight and FloorMaterial]] · [[ForceField]] · [[Apply Humanoid Description]] · [[R6 and R15 Rigs]] · [[Animator and AnimationTrack]] · [[Character Controller Library]] · [[Motor6D Joints]] · [[Models and PrimaryPart]] · [[Players Service]] · [[Exploits and Cheaters]] · [[Roblox Wiki]]

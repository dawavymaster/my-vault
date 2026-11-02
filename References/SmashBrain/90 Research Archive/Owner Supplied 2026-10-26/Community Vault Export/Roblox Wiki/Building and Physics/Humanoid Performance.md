> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Humanoid Performance

> [!success] Current guidance
> Checked 2026-10-22. [Improve performance](https://create.roblox.com/docs/performance-optimization/improve).

A `Humanoid` is expensive. The MicroProfiler names are `stepHumanoid`, `stepAnimation`, and `updateInvalidatedFastClusters`. A FastCluster update over about 4 ms usually means avatars are being created or edited too often.

- Disable states you do not use with `Humanoid:SetStateEnabled`. An NPC that never climbs should not have `Climbing` on.
- A static NPC does not need a Humanoid. Use an `AnimationController` if it only plays an animation.
- A moving NPC can use your own movement plus an `AnimationController` when you do not need Humanoid states.
- Respawing a rig with layered clothing, or editing the avatar tree after it exists, rebuilds clusters. Pool the models. Spawn them only when a player is near.
- Do not write `Motor6D.C0` or `C1` every frame for a procedural pose. Write `Motor6D.Transform`.
- Attach extra parts outside the character Model.
- Many NPCs should animate on the client, and only the ones near the camera. Server-played NPC animation is simulated and replicated.
- Skinned MeshParts in a Model with no Humanoid live in spatial clusters. Moving them rebuilds those clusters. Putting a Humanoid in that Model forces one cluster so moves get cheaper, at a memory cost. Profile it. Do not add a Humanoid to a mesh that never moves.

## Links
[[Humanoid Basics]] · [[Animator and AnimationTrack]] · [[Motor6D Joints]] · [[WrapLayer]] · [[ControllerManager]] · [[Building and Physics]]

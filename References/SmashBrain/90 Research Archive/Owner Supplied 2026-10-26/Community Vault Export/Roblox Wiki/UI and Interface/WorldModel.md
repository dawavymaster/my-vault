> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# WorldModel

> [!success] Released
> Checked 2026-10-22. [WorldModel](https://create.roblox.com/docs/reference/engine/classes/WorldModel).

Parent a `WorldModel` to a ViewportFrame when the preview needs animation or spatial queries. Parts inside can be animated and raycast. They are not simulated. A Humanoid inside gets its joints set up so an animation can play in the viewport.

`UseWorkspaceCollisionGroups` chooses whether queries use the Workspace groups or groups that belong only to this world.

Create a WorldModel when the viewport is on screen and destroy it when the viewport closes. Leaving one alive for every shop card is a performance leak the class page calls out.

The old `FindPartOnRay` family on WorldModel is deprecated. Use the same raycast and overlap methods you use in Workspace. `BulkMoveTo` is also on this class. See [[BulkMoveTo]].

## Links
ViewportFrame · [[BulkMoveTo]] · [[Raycasting with WorldRoot Raycast]] · [[Animator and AnimationTrack]] · [[Humanoid Basics]] · [[UI and Interface]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Primary Part

> [!warning] Checked 2026-10-22
> [Model.PrimaryPart](https://create.roblox.com/docs/reference/engine/classes/Model#PrimaryPart). The property text says an unset primary part leaves the pivot in world space. The sample says an unset primary part lets the pivot and the bounding box rotate.

`PrimaryPart` is a `BasePart`. It is ReadWrite. Read and write security are both None. It loads and it saves. Thread safety is ReadSafe. A model does not have it set by default.

It must be a `BasePart` that is a descendant of the model. The page does not say it has to be a direct child. Setting it to a `BasePart` that is not a descendant still assigns that part. The next simulation step resets the property to `nil`. The page calls that legacy behavior.

When the property is `nil`, the property text says the pivot stays at the same place in world space even if parts inside the model move. The dice sample says that if `PrimaryPart` is not set, the pivot and the bounding box rotate while those parts are simulated. Both stay.

Joined models, such as those using a [[Weld and WeldConstraint]] or [[Motor6D Joints]], should have one assigned. This page says Roblox character models set it to `HumanoidRootPart` by default. It does not mention R6. [[Humanoid Neck and Death]] records an R6 primary part as the `Head`. Static models that stay in one place, usually `Anchored`, do not require one.

`Scale` and `ScaleTo` stay on [[Model Scale]]. Bounding-box orientation stays on [[Model Bounds]].

## Links
[[Model Scale]] · [[Model Bounds]] · [[Models and PrimaryPart]] · [[Weld and WeldConstraint]] · [[Motor6D Joints]] · [[Humanoid Neck and Death]] · [[Building and Physics]]

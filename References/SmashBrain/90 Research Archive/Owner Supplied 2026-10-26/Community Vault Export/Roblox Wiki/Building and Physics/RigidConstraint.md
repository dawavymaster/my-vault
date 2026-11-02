> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# RigidConstraint

> [!success] Checked 2026-10-22
> [RigidConstraint](https://create.roblox.com/docs/reference/engine/classes/RigidConstraint) and [rigid constraints](https://create.roblox.com/docs/physics/constraints/rigid).

A rigid constraint locks two `Attachment` or `Bone` objects so they keep the same relative position and orientation. Use it when the joint has to sit on a rig attachment or a bone, such as an accessory. For two plain parts, the guide points you at [[Weld and WeldConstraint]] instead.

The Studio tool on the Model tab behaves by what you click:

- A click on a `BasePart` creates a new attachment for `Attachment0` or `Attachment1`.
- A click on an existing attachment or bone uses that instance.
- The second valid click creates the constraint.
- A click that is not a part, attachment, or bone cancels the tool and creates nothing.

A constraint on a bone follows that bone's animated position and orientation. Checked on [mechanical constraints](https://create.roblox.com/docs/physics/mechanical-constraints).

## Links
[[Weld and WeldConstraint]] · [[Attachments]] · [[Motor6D Joints]] · [[Roblox Constraints Overview]] · [[Building and Physics]]

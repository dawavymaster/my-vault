> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Animation Id

> [!success] Checked 2026-10-22
> [Animation](https://create.roblox.com/docs/reference/engine/classes/Animation).

`AnimationId` is a `ContentId`. It is the asset ID of the animation this `Animation` references. After the animation is uploaded, that ID is copied from the Creator Dashboard. The page does not publish a string format.

The property is ReadWrite. Read and write security are both None. It loads and it saves. The class page does not mark it deprecated.

`AnimationContent` is the underlying `Content` value for the same asset. It accepts animation asset URIs. Setting either property updates the other. `AnimationContent` requires the Animation capability and is not accessible from regular scripts. The page says to use `AnimationId` for most cases, because that property is the same reference as a string content ID.

The animation has to be loaded onto an [[Animator and AnimationTrack|AnimationTrack]] before it can play. The opening sentence says an [[AnimationController]] loads the asset. The loading section says an [[Animator and AnimationTrack|Animator]] loads and starts the track. Both stay.

Priority order is on [[Animation Priority]].

## Links
[[Animation Priority]] · [[Animator and AnimationTrack]] · [[AnimationController]]

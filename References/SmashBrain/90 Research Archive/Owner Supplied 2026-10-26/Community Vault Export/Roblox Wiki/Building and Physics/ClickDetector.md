> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ClickDetector

> [!warning] Checked 2026-10-22
> [ClickDetector](https://create.roblox.com/docs/reference/engine/classes/ClickDetector). The server copy of `MouseClick` is not a distance-checked purchase or damage API. See [[Client Triggered Instances]].

A ClickDetector can parent to a `BasePart`, a `Model`, or a `Folder`. `MouseClick` fires for a left click, a touch tap, and the gamepad activate button while the center dot is over the object. `RightMouseClick` is the right mouse button. Touch also fires the click events.

`MaxActivationDistance` is studs from the character. The class page says the character must be inside that distance for `MouseClick` and `RightMouseClick`. Hover events are separate, and a hover enter is not guaranteed to get a hover leave.

If several detectors could fire, only the deepest one does. Sibling detectors: the first one wins. A `ContextActionService` binding on the same input wins over the detector. `UserInputService.InputBegan` fires first.

The default controls bind gamepad R2 through `ContextActionService:BindActivate`. A LocalScript inside the detector usually does not run. Listen from StarterPlayerScripts or from a server Script.

`mouseClick` is the deprecated name. Use `MouseClick`.

## Links
[[Client Triggered Instances]] · [[ProximityPrompts]] · [[DragDetector]] · ContextActionService · [[Building and Physics]]

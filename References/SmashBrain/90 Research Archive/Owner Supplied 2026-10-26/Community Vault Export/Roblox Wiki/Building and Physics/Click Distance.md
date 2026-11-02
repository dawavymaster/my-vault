> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Click Distance

> [!success] Checked 2026-10-22
> [ClickDetector.MaxActivationDistance](https://create.roblox.com/docs/reference/engine/classes/ClickDetector#MaxActivationDistance). The unit is studs. The page publishes no default and no maximum. The property loads and saves.

`MaxActivationDistance` is a float. It is `ReadWrite`, security `None`, and it loads and saves. Thread safety is `ReadSafe`. The capability is `Input`.

It is the maximum distance, in studs, between a `Character` and the `ClickDetector` or `DragDetector` for the player to be able to interact. The class description says the property limits how far a player may be before the detector is no longer clickable. `MouseClick` and `RightMouseClick` say the character must be within that distance. The hover event pages do not mention this property.

The page's example is a character 10 studs away from a detector whose distance is 5. That character is out of range. Those numbers are an example. The page does not publish a default or a maximum, and it does not say whether a distance equal to the value still counts as in range.

The prompt property stays on [[Prompt Distance]].

No two sentences disagree about a unit, a default, or a maximum.

## Links

[[Prompt Distance]] · ClickDetector · [[DragDetector]] · [[Building and Physics]]

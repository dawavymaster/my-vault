> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Mouse Behavior

> [!warning] Checked 2026-10-22
> [UserInputService.MouseBehavior](https://create.roblox.com/docs/reference/engine/classes/UserInputService#MouseBehavior), [UserInputService.MouseIcon](https://create.roblox.com/docs/reference/engine/classes/UserInputService#MouseIcon), and [MouseBehavior](https://create.roblox.com/docs/reference/engine/enums/MouseBehavior). The class page does not publish a default for `MouseBehavior`.

`MouseBehavior` has three items. `Default` (0) lets the mouse move freely around the screen. `LockCenter` (1) locks it at the center. `LockCurrentPosition` (2) locks it where it was when the lock was set. The property can load and save. The page does not say which item is the starting value. The item named `Default` is not stated as that starting value.

A visible `GuiButton` with `Modal` on overrides the property unless the right mouse button is down. While the mouse is locked, `InputChanged` still fires and passes the delta the mouse tried to move. Kicking the player unlocks the mouse. The page publishes no icon pixel size.

`MouseIcon` is a `ContentId`. Blank uses the default arrow, so a custom icon is the case that needs a content id. The sample assigns an `http://www.roblox.com/asset?id=` URL. Hovering an [[ImageLabel and ImageButton|ImageButton]], a [[TextLabel and TextButton|TextButton]], a [[TextBox]], or a [[ProximityPrompts|ProximityPrompt]] overrides that image until the hover ends. To hide the cursor, do not use a transparent image. Set `MouseIconEnabled` to false.

`MouseIconContent` is a `Content` value. Its description repeats the content-id and blank-arrow sentences, then says only asset URIs are supported. The sample under that property still writes `MouseIcon`.

> [!warning] The pages do not agree
> The `MouseBehavior` section says `GetMouseDelta` returns the same result whether the mouse is locked or free. The `GetMouseDelta` method says it returns the change only while the mouse is locked, and otherwise the values are 0.

## Links
[[User Input Service]] · [[ImageLabel and ImageButton]] · [[TextLabel and TextButton]] · [[TextBox]] · [[ProximityPrompts]] · [[UI and Interface]]

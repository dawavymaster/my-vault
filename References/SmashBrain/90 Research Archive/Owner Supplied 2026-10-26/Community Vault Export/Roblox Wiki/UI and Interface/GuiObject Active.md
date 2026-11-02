> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# GuiObject Active

> [!warning] Checked 2026-10-22
> [GuiObject](https://create.roblox.com/docs/reference/engine/classes/GuiObject) — `Active`, `Interactable`, `Selectable`, and `SelectionOrder`.

`Active` decides whether the `GuiObject` sinks input that would otherwise reach 3D space, such as a model under a ClickDetector or [[DragDetector]]. The page does not state a default. The property saves.

On a [[GuiButton Activated Event|GuiButton]] (`ImageButton` or `TextButton`), `Active` decides whether `Activated` fires. `AutoButtonColor` still works either way. `InputBegan`, `InputChanged`, and `InputEnded` fire either way.

`Interactable` decides whether a button can be pressed, and whether `GuiState` changes. The property saves. The page does not state a default. On a button, `false` blocks press and click and holds `GuiState` at `NonInteractable`. `true` restores normal presses and a normal `GuiState`.

The same page then repeats those two outcomes under "On a GuiObject", and those sentences still name the `GuiButton`. Both headings stay.

`Selectable` decides whether gamepad navigation can select the object. The property saves. The page does not state a default. `true` allows selection, and selecting it sets `GuiService.SelectedObject` to that object. See [[Gamepad Selection]] and GuiService. `false` blocks a new selection. Setting it `false` while the object is already selected does not deselect it and does not change `SelectedObject`. `SelectionGained` and `SelectionLost` do not fire for that element. To deselect, change `SelectedObject`. The page says this is the switch to use when the object is already wired through `NextSelectionUp`, `NextSelectionDown`, `NextSelectionLeft`, or `NextSelectionRight`.

The sentence that names `SelectionGained` starts with the word "Add". It still says those two events do not fire.

`SelectionOrder` is an integer. A lower value is selected earlier than a higher value when gamepad selection starts, or when `GuiService:Select()` is called on an ancestor. It does not affect directional navigation. The default is `0`. The property saves. The page publishes no range.

## Links
[[UI and Interface]] · [[Gamepad Selection]] · GuiService · [[GuiButton Activated Event]] · ClickDetector · [[DragDetector]]

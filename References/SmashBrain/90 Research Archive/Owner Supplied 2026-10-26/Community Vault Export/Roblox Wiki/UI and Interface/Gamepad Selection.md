> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Gamepad Selection

> [!warning] Checked 2026-10-22
> [GuiService](https://create.roblox.com/docs/reference/engine/classes/GuiService), [GuiObject](https://create.roblox.com/docs/reference/engine/classes/GuiObject), and [GuiBase2d](https://create.roblox.com/docs/reference/engine/classes/GuiBase2d). The class pages do not publish a default for `SelectedObject`, `AutoSelectGuiEnabled`, or `GuiNavigationEnabled`.

`SelectedObject` is the `GuiObject` the GUI navigator is focused on. The GuiService page says it may reset to nil when that object is off screen. That page does not say what a script assigning nil does.

`SelectionLost` says that when focus leaves a GUI, the selection property becomes nil or moves to the GUI that gains focus. Nil means no GUI is selected. `SelectionChanged` agrees: its new selection is nil when nothing is selected, and its previous selection is nil when nothing was selected. The `Selectable` sample assigns `SelectedObject` to nil when a `TextBox` loses focus. Setting `Selectable` to false does not clear an object that is already selected. To deselect it, change `SelectedObject`.

There is no property named `GuiNavigation`. The property is `GuiNavigationEnabled`, and it turns the default controller GUI navigation on or off.

`AutoSelectGuiEnabled` lets the gamepad Select button, or the Backslash key, set a GUI as the selected object. With it off, navigation still works while `GuiNavigationEnabled` is on, but a script has to set `SelectedObject` to start navigation.

Selection does not require `Active`. `Active` decides whether the `GuiObject` sinks input into 3D space. On a `GuiButton` it also decides whether [[GuiButton Activated Event|Activated]] fires. Gamepad selection uses `Selectable`. `Selectable` true means the navigator can move onto that object, and doing so sets `SelectedObject`. `Selectable` false means it cannot. `GuiService:Select` searches descendants that are selectable, visible, and on screen, then sets `SelectedObject` to the one with the smallest `SelectionOrder`. It does not mention `Active`.

> [!warning] The pages do not agree
> `SelectionLost` calls the property `SelectionObject`. The GuiService property is `SelectedObject`.
> The `Selectable` description's following sentence begins "Add GuiObject.SelectionGained" and says those events will not fire. The sentence before it is the one that says turning `Selectable` off does not change `SelectedObject`.
> `SelectionGroup` talks about moving between buttons. `Selectable` and `GuiService:Select` talk about `GuiObject`s. The pages do not say only a button can be selected.

## Links
[[Gamepad UI Navigation]] · [[GuiButton Activated Event]] · [[UI and Interface]]

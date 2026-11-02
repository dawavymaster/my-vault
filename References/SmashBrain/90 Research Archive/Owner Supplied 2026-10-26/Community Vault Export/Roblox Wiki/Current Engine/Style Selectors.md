> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Style Selectors

> [!success] Released
> Checked 2026-10-22. [StyleRule.Selector](https://create.roblox.com/docs/reference/engine/classes/StyleRule). The styling guide names the same groups. [GuiState](https://create.roblox.com/docs/reference/engine/enums/GuiState) lists four states.

`StyleRule.Selector` is a string. It saves. The class page lists these forms. A bad string shows up on `SelectorError`. See [[StyleSheet and StyleRule]].

- Class: the class name alone, such as `Frame`, `ImageButton`, or `UICorner`. The page limits this to a GuiObject or a UI component class.
- Tag: a dot plus a CollectionService tag, such as `.Container`.
- Name: a hash plus `Instance.Name`, such as `#ModalFrame`.
- State: a colon plus a `GuiState` name. The table's example is `:Hover`. The enum items are `Idle`, `Hover`, `Press`, and `NonInteractable`. The engine sets `GuiState`. A script cannot.
- Query: `@` plus a name. A child `StyleQuery` with that name matches while `IsActive` is true. The page also lists built-in names that match with no `StyleQuery`: `@ReducedMotionEnabledFalse`, `@ReducedMotionEnabledTrue`, `@PreferredInputGamepad`, `@PreferredInputKeyboardAndMouse`, `@PreferredInputTouch`, `@PreferredTextSizeMedium`, `@PreferredTextSizeLarge`, `@PreferredTextSizeLarger`, `@PreferredTextSizeLargest`, `@ViewportDisplaySizeSmall`, `@ViewportDisplaySizeMedium`, and `@ViewportDisplaySizeLarge`.

Combinators on the same page:

- `>` is a direct child. The example is `Frame > .Inventory`.
- `>>` is a descendant. The example is `ImageButton >> .BlueOnHover`.
- `,` is a list of independent selectors. The example is `Frame.TagA, TextLabel.TagA`.
- `::` creates a phantom UI component and styles that. The examples are `Frame::UICorner` and `::UIStroke #Outer`. The page says a name selector can alias more than one `StyleQuery` or `UIStroke`, and that some nesting is supported, including a `UIGradient` under a `UIStroke` or a UI constraint under a `UIGridLayout`.

The page's compound example is `.Container > ImageLabel.BlueOnHover:Hover`. That is an `ImageLabel` child of a `Container` tag, also tagged `BlueOnHover`, in the Hover state.

## Links
[[UI Styling]] · [[StyleSheet and StyleRule]] · [[Style Queries]] · CollectionService · UICorner · UIStroke · [[Current Engine]]

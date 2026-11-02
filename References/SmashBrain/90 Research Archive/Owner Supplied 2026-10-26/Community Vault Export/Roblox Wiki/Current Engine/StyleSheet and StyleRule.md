> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# StyleSheet and StyleRule

> [!success] Released
> Checked 2026-10-22. [StyleSheet](https://create.roblox.com/docs/reference/engine/classes/StyleSheet) · [StyleRule](https://create.roblox.com/docs/reference/engine/classes/StyleRule) · [StyleDerive](https://create.roblox.com/docs/reference/engine/classes/StyleDerive) · [StyleLink](https://create.roblox.com/docs/reference/engine/classes/StyleLink).

- A `StyleSheet` holds the rules. It may exist outside the DataModel, and in that case it cannot be derived or linked to a tree. Parent the sheets you reuse under ReplicatedStorage.
- A `StyleRule` is parented to a sheet. `Selector` picks the targets. See [[Style Selectors]]. `Priority` is an integer, it saves, and a higher number wins over a lower number on the same property.
- `SetProperty` and `SetProperties` set the overrides. A `$` name is a token. An unknown property name fails silently. A value of the wrong type fails and reports an error. `SelectorError` shows a selector syntax or class error. The description says that string is read-only. The property dump lists the access as ReadWrite. It does not save and it does not load.
- A property transition uses `Time`, `EasingStyle`, `EasingDirection`, and `DelayTime` from a `TweenInfo`. `RepeatCount` and `Reverses` are ignored. A per-property transition beats the default. `SetPropertyTransitions` replaces every transition on that rule.
- A `StyleLink` under a tree root, such as a `ScreenGui`, sets `StyleSheet` to the sheet that should apply. Only one sheet applies to a tree. `StyleLink.StyleSheet` saves.
- A `StyleDerive` under a sheet points at another sheet and inherits that sheet's rules and tokens. `Priority` saves, and a higher number wins over a lower one. `SetDerives` creates those derives and sets their priorities from the array order. The page says to put the base sheet in the spot of least priority. It does not say which index that spot is.
- A later instance edit wins over the styled value and shows as an override. Reset to Default returns the styled value.

## Links
[[UI Styling]] · [[Style Selectors]] · [[Style Tokens and Themes]] · [[Style Queries]] · [[ScreenGuis]] · [[Current Engine]]

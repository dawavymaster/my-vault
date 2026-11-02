> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UI Styling

> [!success] Released
> Out of beta 2026-01-20. Guide checked 2026-10-22. [UI styling](https://create.roblox.com/docs/ui/styling) · [full release post](https://devforum.roblox.com/t/full-release-ui-styling-is-officially-released/4275082).

Engine stylesheets for GuiObjects. You declare property overrides once and they apply to every instance that matches a selector. This replaces copying the same `BackgroundColor3` onto every button by hand.

Pieces:

- [[StyleSheet and StyleRule]] holds the rules.
- [[Style Tokens and Themes]] are the variables (`$Magenta`, a light theme and a dark theme).
- [[Style Selectors]] decide which objects a rule hits.
- [[Style Queries]] apply a rule only while a condition is active (screen size, input, accessibility).
- A [[StyleSheet and StyleRule|StyleLink]] parents under a `ScreenGui` and points at one sheet. Only one sheet applies to a tree.
- The Style Editor is on the Studio UI tab. No-code editing of sheets, rules, tokens, and themes.

Styled properties show a marker in the Properties window and still display the instance's own value underneath. An instance-level edit goes bold. Reset to Default returns the styled value.

## For our games
Point the shared HUD and menu kit at one design sheet. Rarity colors and button sizes become tokens, so a palette change does not mean a pass over every `Instance.new`.

## Links
[[UI and Interface]] · [[UI Icon Style Consistency]] · [[Colourblind-Friendly UI]] · [[Current Engine]]

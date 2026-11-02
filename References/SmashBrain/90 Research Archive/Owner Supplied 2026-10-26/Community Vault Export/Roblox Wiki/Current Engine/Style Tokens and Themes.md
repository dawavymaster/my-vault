> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Style Tokens and Themes

> [!success] Released
> Checked 2026-10-22. [UI styling](https://create.roblox.com/docs/ui/styling).

Tokens are attributes on a token `StyleSheet`. A rule or another sheet reads them with a `$` prefix. The docs' example stores `SquareM` as a `UDim2` and `Aqua` as a `Color3`, then a theme sheet sets `FrameColor` to `$Aqua`.

- Use tokens for any value that shows up more than once: padding, button size, rarity colors, stroke width.
- A theme is another `StyleSheet` whose attributes are those token names. Light and dark themes need the same set of token names or the swap breaks.
- `StyleDerive` parents under the theme or the design sheet and its `StyleSheet` property points at the sheet being inherited.
- The design sheet derives from one theme. Swapping which sheet that derive points at swaps the whole look.
- Tokens are not a security boundary. Anything in a sheet the client can see is client-visible. Do not put odds or prices that the server must enforce into a StyleSheet.

## Links
[[UI Styling]] · [[StyleSheet and StyleRule]] · UIGradient · [[Colourblind-Friendly UI]] · [[Current Engine]]

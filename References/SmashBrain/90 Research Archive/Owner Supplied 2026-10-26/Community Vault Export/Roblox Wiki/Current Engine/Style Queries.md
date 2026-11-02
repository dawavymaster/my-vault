> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Style Queries

> [!success] Released
> Checked 2026-10-22. [UI styling](https://create.roblox.com/docs/ui/styling).

Style queries turn a rule on only while a named condition is active. The docs compare them to CSS container and media queries. Selectors that use them start with `@`.

The selector page says `@` plus a name matches a child `StyleQuery` of that name while `IsActive` is true. The same page lists built-in `@` names that match with no `StyleQuery` child. Those names are on [[Style Selectors]].

They are the styling answer for:

- a compact HUD on a phone and a wider one on a desktop, without a second copy of the tree
- different paint when the last input was touch versus mouse
- accessibility preferences

The condition is a `StyleQuery` instance, or a pseudo-instance with the same name. A rule with the matching `@` selector applies only while that query is active.

Use queries for presentation. Layout that must move buttons out of the [[Roblox Topbar]] still needs [[GuiInset and Safe Areas]] and real size constraints. A query will not fix a 20-pixel tap target.

## Links
[[Style Selectors]] · [[UI Styling]] · [[Mobile UI Design]] · [[UI Accessibility]] · [[Detecting Input Device Type]] · [[Current Engine]]

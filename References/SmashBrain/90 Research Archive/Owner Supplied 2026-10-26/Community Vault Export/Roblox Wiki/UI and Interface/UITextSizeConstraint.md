> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UITextSizeConstraint

> [!success] Checked 2026-10-22
> [UITextSizeConstraint](https://create.roblox.com/docs/reference/engine/classes/UITextSizeConstraint).

Parent the constraint to the `TextLabel`, `TextButton`, or `TextBox` it should limit. `MaxTextSize` defaults to `1000` pixels and must be greater than or equal to `MinTextSize`. `MinTextSize` defaults to `1` pixel and must be less than or equal to `MaxTextSize`. Both save.

The page recommends keeping `MinTextSize` at `9` or above, because a smaller size may be unreadable. That is a recommendation, not a clamp.

While `TextScaled` is true, the text grows and shrinks with the container, then stays at the max or the min. The page does not say what the constraint does when `TextScaled` is false. See [[TextScaled]].

## Links
[[UI and Interface]] · [[TextScaled]] · [[UISizeConstraint]] · [[TextLabel and TextButton]]

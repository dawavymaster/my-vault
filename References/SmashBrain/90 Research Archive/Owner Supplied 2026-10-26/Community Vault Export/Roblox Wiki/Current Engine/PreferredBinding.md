> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# PreferredBinding

> [!success] Released
> Checked 2026-10-22. [Input Action System](https://create.roblox.com/docs/input/input-action-system).

`InputAction.PreferredBinding` is a read-only property. It returns the child [[InputBinding]] that best matches the player's current device (keyboard and mouse, gamepad, or touch) and updates when they plug in a pad or put it down.

Use it when you draw your own button hints. For a no-code hint, use [[InputActionLabel]] (still a beta on the docs page checked this date).

Resolution order used by the label, which is the right order for custom UI too:

1. `DisplayImage` on the binding, if set.
2. Platform key art from `UserInputService:GetImageForKeyCode`. Modifier chords show several icons with a plus.
3. `DisplayName` on the binding.
4. `UserInputService:GetStringForKeyCode`.
5. A placeholder if nothing is assigned.

## Links
[[InputBinding]] · [[InputActionLabel]] · [[Detecting Input Device Type]] · [[User Input Service]] · [[Current Engine]]

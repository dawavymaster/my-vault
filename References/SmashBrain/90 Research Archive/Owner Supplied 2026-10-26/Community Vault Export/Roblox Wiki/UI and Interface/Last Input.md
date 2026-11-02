> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Last Input

> [!success] Checked 2026-10-22
> [UserInputService:GetLastInputType](https://create.roblox.com/docs/reference/engine/classes/UserInputService#GetLastInputType) and [UserInputService.LastInputTypeChanged](https://create.roblox.com/docs/reference/engine/classes/UserInputService#LastInputTypeChanged). Primary-input items stay on [[Preferred Input]].

The class page does not list a property named `LastInputType`. The property index does not include it, so the page does not say a script can write one.

`GetLastInputType` returns a `UserInputType` for the user's most recent input. The page's example is pressing the A key, which returns `Keyboard`. Security is `None`. Thread safety is `Unsafe`. The capability is `Input`.

`LastInputTypeChanged` fires when that `UserInputType` changes. It passes `lastInputType`, a `UserInputType` for the last input type. Security is `None`. The capability is `Input`. The event text says to use `GetLastInputType` for the value whether or not the type has changed. The page does not say the type changes on every input.

The method text points at `PreferredInput` for mixed-input devices and keeps `GetLastInputType` for a workflow that needs the specific most recent `UserInputType`.

## Links

[[Preferred Input]] · [[User Input Service]] · [[UI and Interface]]

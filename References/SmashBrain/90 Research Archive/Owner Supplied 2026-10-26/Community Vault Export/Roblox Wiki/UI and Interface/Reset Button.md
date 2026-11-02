> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Reset Button

> [!success] Checked 2026-10-22
> [StarterGui:SetCore](https://create.roblox.com/docs/reference/engine/classes/StarterGui#SetCore), section `ResetButtonCallback`.

`SetCore` takes the string `ResetButtonCallback` for the reset button. The second argument is required. It is a boolean, or a [[BindableEvents and BindableFunctions|BindableEvent]].

The boolean determines whether the reset button retains its default behavior. The page does not say which value keeps that behavior. It does not say the boolean hides the button.

The BindableEvent is the other value. The opening sentence says it is fired when a player requests to reset. The table says it is fired when the player confirms they want to reset. The page does not say the event passes any argument. It does not say this event replaces the default reset.

The method says a call may need to be repeated inside `pcall` when the core script has not loaded, or when that core script is disabled. It does not give this string its own load rule. The toast string stays on [[StarterGui SetCore]].

> [!warning] The sentences do not agree
> The opening says the BindableEvent fires when a player requests to reset. The table says it fires when the player confirms they want to reset. The page does not say those are the same moment.

## Links
[[StarterGui SetCore]] · [[BindableEvents and BindableFunctions]] · [[UI and Interface]]

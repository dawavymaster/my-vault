> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Input Action System

> [!success] Released
> Full release announced 2026-06-11 on the DevForum. Guide checked 2026-10-22. [Input Action System](https://create.roblox.com/docs/input/input-action-system) · [full release post](https://devforum.roblox.com/t/full-release-input-action-system-ias-newly-converted-player-scripts/4678416).

The data-driven input layer. You define what the player is trying to do, then bind hardware to it. One action works on keyboard, gamepad, and touch, and can swap when the device changes mid-session.

Three instances:

- [[InputContext]] groups actions and can be enabled, disabled, or sunk.
- [[InputAction Types]] is the action itself (jump, sprint, move).
- [[InputBinding]] is one hardware assignment under that action.

Turn on `Workspace.PlayerScriptsUseInputActionSystem` for the new default player scripts. That property is also required by [[Server Authority Model]].

ContextActionService still binds keys in code. Use IAS for new work. Use IAS, not `UserInputService`, for anything inside a server-authoritative simulation. See [[Server Authority Inputs]].

[[InputActionLabel]] and the [[Input Action Manager]] were still Studio betas on the docs page checked 2026-10-22.

## Links
[[Current Engine]] · [[IAS Player Scripts]] · [[Reserved Inputs]] · [[User Input Service]] · ContextActionService · [[Detecting Input Device Type]]

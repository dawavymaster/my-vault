> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# IAS Player Scripts

> [!success] Released
> Announced 2026-06-11. [Full release post](https://devforum.roblox.com/t/full-release-input-action-system-ias-newly-converted-player-scripts/4678416).

Roblox migrated the default character control scripts to the [[Input Action System]]. Enable that migration with `Workspace.PlayerScriptsUseInputActionSystem`.

- The new scripts are meant to feel the same as the old ones, split into smaller modules, driven by actions and bindings.
- The rollout was described as the usual three phases so games with custom input next to the default scripts can be audited. The announcement does not list phase dates on the excerpt checked here. Confirm the property in your place before you assume the old PlayerModule is still what shipped players get.
- [[Server Authority Model]] requires this property on.
- If you forked `PlayerModule`, `ControlModule`, or camera scripts, test keyboard, gamepad, and touch after the flag is on. A fork that still listens to the old action names will miss inputs.
- [[Character Controller Library]] is a separate beta that also sits on IAS. Do not confuse the two. The player-script migration is released. CCL is not.

## Links
[[Input Action System]] · [[AuthorityMode Prerequisites]] · StarterPlayer · ContextActionService · [[Current Engine]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Workspace Gravity

> [!warning] Checked 2026-10-22
> [Workspace](https://create.roblox.com/docs/reference/engine/classes/Workspace). The destroy-height description and its property dump do not say the same thing about who can set it.

`Workspace.Gravity` is the acceleration applied to falling parts. The unit is studs per second squared. The default is 196.2. The page publishes no minimum and no maximum. The property saves with the place, and the page's sample assigns it from a script.

`Workspace.FallenPartsDestroyHeight` is the height where the engine parents a falling `BasePart`, and that part's ancestor models, to nil so they stop falling. If that part was the last part in a model, the model is removed too, and the same rule walks up the model ancestors. The value is clamped from -50,000 to 50,000. The page does not name the unit, and it does not publish a default.

`Workspace.FallHeightEnabled` defaults to true. Set it false and that height does nothing. The page says a script can read both the height and this switch, and that only a plugin, the command bar, or the Properties window can set them. Both dumps list the access as ReadWrite and the write security as None.

## Links
[[Humanoid Jump]] · [[Roblox Physics]] · [[BaseParts]] · Workspace · [[Building and Physics]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Tools

> [!success] Checked 2026-10-22
> [Tool](https://create.roblox.com/docs/reference/engine/classes/Tool).

A Tool is equipped by a Humanoid. Players keep tools in `Backpack`. Equipping parents the tool to the character. Tools that should return on spawn go in `StarterPack`.

A handle is a `BasePart` named `Handle`. `RequiresHandle` true means the tool only works with that part. False is for tools that should not be held, such as a fly toggle.

`Activated` fires on click while equipped, unless `ManualActivationOnly` is true. Then only `Tool:Activate()` fires it, and `ContextActionService:BindActivate` is suppressed. The click also does not fire `Activated` while Ctrl is held. `Deactivated` fires when that click is released and the tool is still equipped and activated. `Activate()` and `Deactivate()` only run while the tool is equipped. `Enabled` false blocks `Activate`, `Deactivate`, `Activated`, and `Deactivated` without removing the tool from the backpack.

`Equipped` passes the player's `Mouse`. `Equipped` and `Unequipped` do not fire when `RequiresHandle` is true and the tool has no `Handle`.

`CanBeDropped` true: Backspace parents the tool to Workspace and takes it out of the backpack. False: Backspace does nothing and the tool stays equipped.

`Grip` is one `CFrame` for `GripPos`, `GripRight`, `GripUp`, and `GripForward`, and that CFrame saves. The four hidden vectors do not. `ToolTip` is the backpack hover text.

Handle `Touched` is not a safe damage signal. The holder and anyone else can cause it. Apply damage on the server after your own checks. See [[Never Trust the Client]].

## Links
[[StarterGui and StarterPack]] · [[Backpack and StarterGear]] · [[Humanoid Basics]] · ClickDetector · [[Never Trust the Client]] · [[Engine Services]]

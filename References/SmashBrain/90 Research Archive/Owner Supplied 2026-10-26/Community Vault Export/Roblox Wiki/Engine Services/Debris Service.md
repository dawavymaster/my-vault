> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Debris Service

The Debris service destroys an instance after a set time without yielding your script. Mostly used for temporary effects.

- `Debris:AddItem(instance, lifetime)` does not yield. The lifetime defaults to 10 seconds and is a maximum: the service holds 1,000 items, and the oldest is destroyed immediately when a new one would pass that cap. `MaxItems` is deprecated and errors if you set it. The cap stays 1,000. Checked 2026-10-22 on [Debris](https://create.roblox.com/docs/reference/engine/classes/Debris).
- `AddItem` still runs if the script that scheduled it is destroyed. `task.delay` does not. That is the reason to use Debris.
- `addItem` is the deprecated spelling. Use `AddItem`.
- Good for: hit sparks, damage numbers, dropped bullets, sound effects.
- For many effects per second, pool and reuse objects instead of creating and destroying them.
- Remember particles: disable the emitter first, then destroy after the particle lifetime so they fade out.

```lua
local Debris = game:GetService("Debris")
local fx = template:Clone(); fx.Parent = workspace
Debris:AddItem(fx, 2)
```

## Links
[[Engine Services]] - [[task Library]] - TweenService - Workspace - RunService - [[Roblox Wiki]]

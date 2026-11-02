> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ResetOnSpawn

`ScreenGui.ResetOnSpawn` decides whether a ScreenGui is destroyed and re-cloned from StarterGui every time the player's character respawns.

- **Default:** `true`. Every death wipes the GUI and any state your LocalScripts held inside it.
- **Set it to false** for HUDs, shops, settings and anything with open/closed state, so menus do not snap shut on death. This only holds when the ScreenGui is a direct child of `StarterGui`.
- **Inside a Folder:** a ScreenGui that is only an indirect descendant of `StarterGui` still resets on respawn, even with `ResetOnSpawn` false. Checked 2026-10-22 on [on-screen containers](https://create.roblox.com/docs/ui/on-screen-containers).
- **Keep it true** only for UI that genuinely belongs to one life (a death screen, a per-life ability bar).
- **Gotchas:**
  - LocalScripts inside a reset GUI re-run on respawn, so connections made elsewhere can double up.
  - If ResetOnSpawn is false, scripts that reference `player.Character` must listen to `CharacterAdded` instead of grabbing it once.
  - `StarterGui.ResetPlayerGuiOnSpawn` is the legacy global switch; prefer the per-ScreenGui property.

```lua
-- on the template ScreenGui in StarterGui
hud.ResetOnSpawn = false
```

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[ScreenGuis]] · [[Players Service]] · [[UI Menus and Windows Pattern]] · [[Simulator HUD Layout]]

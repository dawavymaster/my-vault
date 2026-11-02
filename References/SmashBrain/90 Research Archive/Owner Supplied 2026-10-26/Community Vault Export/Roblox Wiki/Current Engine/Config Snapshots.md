> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Config Snapshots

> [!success] Released
> Checked 2026-10-22. [Experience configs](https://create.roblox.com/docs/production/configs).

A `ConfigSnapshot` is the config at the moment you asked. Publishing a new value does not mutate snapshots you already hold. That is deliberate: a shooter should not change weapon stats in the middle of a round.

- `UpdateAvailable` fires when a newer snapshot exists.
- `Refresh()` pulls it in.
- `GetValueChangedSignal(key)` fires after a refresh when that key's value changed.
- A typical server listens for `UpdateAvailable`, refreshes, then applies the new value at a safe time (between rounds, on the next egg, on the next server join).
- If `GetConfigAsync` has never succeeded, it throws. `pcall` it and keep the code defaults.
- If the connection drops after a successful load, you get the last known snapshot. It tries to reconnect and fires `UpdateAvailable` when it does.
- `SetTestingValue(key, value)` and `ClearTestingValue(key)` change the current server only, or the current Studio play session. They do not publish. They do fire `UpdateAvailable`, and you still have to refresh.

```lua
local ConfigService = game:GetService("ConfigService")
local snap = ConfigService:GetConfigAsync()
snap.UpdateAvailable:Connect(function()
	snap:Refresh()
end)
```

## Links
[[ConfigService]] · [[Config Limits]] · Data and Saving · [[Current Engine]]

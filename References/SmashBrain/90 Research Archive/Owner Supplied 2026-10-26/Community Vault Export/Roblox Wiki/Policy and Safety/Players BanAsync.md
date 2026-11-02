> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Players BanAsync

`Players:BanAsync(config)` is Roblox's official ban API for your experience. It bans users across your universe and can also catch their alt accounts.

- **Config fields:** `UserIds`, `Duration` in seconds (`-1` is permanent), `DisplayReason` (shown to the player, at most 400 characters, and text-filtered), `PrivateReason`, `ExcludeAltAccounts`, `ApplyToUniverse`, `ApplyDeviceBlock`.
- **Default scope:** the ban covers every place in the universe. `ApplyToUniverse = false` limits it to the place that called the API. A ban in the start place still blocks the whole universe.
- **Alts:** the default propagates the ban to suspected alternate accounts. `ExcludeAltAccounts = true` turns that off.
- **Device:** `ApplyDeviceBlock = true` blocks that device from rejoining for 24 hours.
- **Switch:** `Players.BanningEnabled` is set in Studio, not from a script. That property turns the method on and off.
- **Server-only,** yields, and can error. `pcall` it. Banned players are kicked on every server you covered. Checked 2026-10-22 on [Players:BanAsync](https://create.roblox.com/docs/reference/engine/classes/Players).
- **Undo / history:** see [[Ban History and UnbanAsync]].

```lua
pcall(Players.BanAsync, Players, {
	UserIds = { userId },
	Duration = 7 * 24 * 3600,
	DisplayReason = "Exploiting",
	PrivateReason = "Speed hack, auto-detected",
	ExcludeAltAccounts = false,
	ApplyToUniverse = true,
})
```

## Links
[[Policy and Safety]] · [[Ban History and UnbanAsync]] · [[User Restriction Systems]] · [[Server Moderation Best Practices]] · [[Exploits and Cheaters]] · [[Players Service]] · [[Roblox Wiki]]

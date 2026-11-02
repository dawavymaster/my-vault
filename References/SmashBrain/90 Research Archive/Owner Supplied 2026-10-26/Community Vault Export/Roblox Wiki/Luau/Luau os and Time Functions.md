> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau os and Time Functions

The `os` library is sandboxed to time and date. It cannot run programs, read the environment, or touch files. Checked 2026-10-22 on [os](https://create.roblox.com/docs/reference/engine/libraries/os) and [Roblox globals](https://create.roblox.com/docs/reference/engine/globals/RobloxGlobals).

- `os.clock()` is seconds since an arbitrary baseline, with sub-microsecond precision, on this computer. A user or NTP clock change does not jump it. Use it to benchmark. Do not use it as a calendar.
- `os.time()` is Unix seconds from the device clock. It is usually within a few hundred milliseconds of UTC, and a user can set the clock to anything. The page says to avoid it in new work. A client call is not a reward timer. See [[DateTime]] and [[GetServerTimeNow]].
- `os.date` should also be avoided in new work. `"*t"` is local and `"!*t"` is UTC. The `os.date` hour field is described as 1–24. [[DateTime]] hours are 0–23. Do not treat those tables as the same shape.
- `time()` is seconds since this game instance started. It is `0` when the instance is not running. When `Workspace.AuthorityMode` is `Server`, the globals page says the value is synchronized. The rollback behavior is in [[Simulation Time]].
- `tick()` is not officially deprecated. It can be off by up to a second and disagrees across time zones and operating systems. The page says to use `os.time`, `os.clock`, or `time()` instead.
- `elapsedTime()` is deprecated. In Studio it counts from when Studio started, not from when the place opened.

```lua
local DAY = 24 * 60 * 60
local function canClaim(lastClaim: number): boolean
	return DateTime.now().UnixTimestamp - lastClaim >= DAY
end
```

## Links
[[Luau Language]] - [[DateTime]] - [[GetServerTimeNow]] - [[DistributedGameTime]] - [[Simulation Time]] - [[task Library]] - [[Daily Login Rewards]] - [[Roblox Wiki]]

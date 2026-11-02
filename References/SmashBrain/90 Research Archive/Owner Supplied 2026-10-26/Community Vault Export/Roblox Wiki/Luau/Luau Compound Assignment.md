> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Compound Assignment

Luau supports `+=`, `-=`, `*=`, `/=`, `//=`, `%=`, `^=` and `..=` as shorthand for `x = x op value`.

- `coins += 10` is the same as `coins = coins + 10`, but the left side is evaluated only once, so `t[getKey()] += 1` calls `getKey` once.
- `..=` appends to a string: `msg ..= "!"`.
- They are **statements**, not expressions: `local y = (x += 1)` is a syntax error.
- There is **no `++` or `--`**; `--` starts a comment, so `x--` silently does nothing useful.
- Metamethods still fire: `v += other` on a Vector3 uses `__add`.
- Works on table fields and Instance properties: `part.Size += Vector3.new(0, 1, 0)`.
- Gotcha: `leaderstats.Coins.Value += n` on the client changes only the client copy; currency must change on the server (see [[Server Authority]]).

```lua
local stats = { kills = 0 }
stats.kills += 1
local label = "Score: "
label ..= tostring(stats.kills)
```

## Links
[[Luau Language]] - [[Luau Syntax Basics]] - [[Luau continue Keyword]] - [[Luau If-Expressions]] - [[Luau Metamethods]] - [[Server Authority]] - [[Roblox Wiki]]

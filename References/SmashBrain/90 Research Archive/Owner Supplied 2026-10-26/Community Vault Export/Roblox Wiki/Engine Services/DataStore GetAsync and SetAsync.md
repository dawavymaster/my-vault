> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# DataStore GetAsync and SetAsync

`GetAsync` reads a key and `SetAsync` overwrites it. They are the simplest DataStore calls but SetAsync is unsafe when two servers may write the same key.

- `GetAsync(key, options?)` returns `(value, keyInfo)`; `nil` if the key was never set.
- Reads are cached on the server for about 4 seconds; pass `DataStoreGetOptions` with `UseCache = false` to bypass.
- `SetAsync(key, value, userIds?, options?)` replaces the value blindly. Use it only for keys one server owns.
- Values must be serializable: tables, strings, numbers, booleans. No Instances, Vector3 or Color3; convert them first.
- Avoid mixed tables and non-string dictionary keys; they do not save correctly.
- Wrap both in `pcall` and retry; check [[DataStore Request Budgets]] first.
- For read-modify-write use [[DataStore UpdateAsync]] instead.

```lua
local ok, err = pcall(function()
  store:SetAsync("u_" .. id, data, {id})
end)
if not ok then warn("save failed", err) end
```

## Links
[[Engine Services]] - DataStoreService - [[DataStore UpdateAsync]] - [[DataStore Limits]] - [[DataStore Request Budgets]] - [[HttpService JSON]] - [[Roblox Wiki]]

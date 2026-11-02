> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# DataStore Versioning

> [!success] Checked 2026-10-22
> [DataStore](https://create.roblox.com/docs/reference/engine/classes/DataStore) and [GlobalDataStore](https://create.roblox.com/docs/reference/engine/classes/GlobalDataStore).

A standard data store keeps older versions of a key. An ordered store does not. See [[Ordered DataStores]].

- `ListVersionsAsync` lists versions. The sort defaults to ascending. A page size of 0 is sent to the service, which then uses 1024 items per page. Dates are Unix milliseconds.
- `GetVersionAsync(key, version)` reads one version. The version string can come from that list or from the identifier `SetAsync` returns.
- `GetVersionAtTimeAsync(key, timestamp)` reads the version that was current at that Unix time in milliseconds. The timestamp must be greater than zero and not more than ten minutes in the future. It returns nil when no version was current then.
- `RemoveVersionAsync` is deprecated. It permanently deletes that one version. There is no tombstone, and the value cannot be read later.
- `RemoveAsync` writes a tombstone. Later `GetAsync` calls return nil. Older versions stay readable until they expire. A removed key is deleted permanently after 30 days. If the key was already removed, the call returns nil for both the value and the key info.
- `GetVersionAsync` and `GetVersionAtTimeAsync` spend a standard read. `ListVersionsAsync` spends a standard list. See [[DataStore Request Budgets]].
- Also version your schema: store a `schemaVersion` field and migrate old data on load.

```lua
local pages = store:ListVersionsAsync(key, Enum.SortDirection.Descending)
for _, v in pages:GetCurrentPage() do print(v.Version, v.CreatedTime) end
```

## Links
[[Engine Services]] - DataStoreService - [[DataStore Request Budgets]] - [[DataStore Limits]] - [[Right to Be Forgotten]] - [[Version History]] - [[Roblox Wiki]]

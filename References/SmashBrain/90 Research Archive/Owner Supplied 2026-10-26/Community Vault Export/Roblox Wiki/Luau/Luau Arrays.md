> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Arrays

An array is a table whose keys are consecutive integers starting at **1**; Luau stores these in a fast contiguous array part.

- **Create:** `local list = {"a", "b", "c"}`; `list[1]` is `"a"`. Index 0 is just a hash key, not the first slot.
- **Append:** `table.insert(list, v)` or `list[#list + 1] = v`.
- **Remove:** `table.remove(list, i)` shifts later items down (O(n)). For unordered lists, swap with the last item and remove the end.
- **Length:** `#list`, valid only with no holes (see [[Luau Length Operator and Holes]]).
- **Search:** `table.find(list, v)` returns the index or `nil`.
- **Preallocate:** `table.create(n, value)` when size is known (see [[Luau Performance Tips]]).
- **Iterate:** `for i, v in list do` or numeric `for i = 1, #list do`.
- `GetChildren()`, `GetPlayers()` and `GetTagged()` all return arrays.
- Through [[RemoteEvents]], arrays with holes may be truncated.

```lua
local function fastRemove(list, i)
    list[i] = list[#list]
    list[#list] = nil
end
```

## Links
[[Luau Language]] - [[Luau Tables]] - [[Luau Length Operator and Holes]] - [[Luau table Library]] - [[Luau Dictionaries]] - [[Luau Common Gotchas]] - [[RemoteEvents]] - [[Roblox Wiki]]

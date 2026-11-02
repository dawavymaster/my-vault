> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Generalized Iteration

In Luau you can loop over a table directly with `for k, v in t do`, without calling `pairs` or `ipairs`.

- **Order:** elements `1` through `#t` come first and in order. Everything after that is unordered, and every element is still visited. A gap does not stop the loop the way `ipairs` does. Checked 2026-10-22 on [Luau syntax](https://luau.org/syntax).
- **`pairs(t)` / `ipairs(t)`** still work.
- **Custom iteration:** set an `__iter` metamethod that returns an iterator function (see [[Luau Metamethods]]).
- Changing a key other than the current one is unspecified, the same rule as `pairs`. The exception is a dense array: a non-nil value inserted at `#t + 1` during the loop is visited in order.
- Works with function iterators too: `for word in s:gmatch("%a+") do`.

```lua
local inventory = { Sword = 1, Egg = 3 }
for item, count in inventory do
    print(item, count)
end
for i, part in workspace.Folder:GetChildren() do
    part.Anchored = true
end
```

## Links
[[Luau Language]] - [[Luau Tables]] - [[Luau Arrays]] - [[Luau Dictionaries]] - [[Luau Metamethods]] - [[Luau continue Keyword]] - [[Roblox Wiki]]

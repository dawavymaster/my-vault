> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Weak Tables and Caches

> [!warning] One older sentence is not on the page checked today
> Checked 2026-10-22. [Metatables](https://create.roblox.com/docs/luau/metatables). That page does not say that strings, numbers, and booleans are never collected as weak keys. The sentence stays below until a page states it.

`__mode` on the metatable chooses which references are weak. A weak reference does not keep the object alive. When the collector reclaims it, Luau removes that entry. Collection is not on a fixed tick. Do not depend on when the entry disappears.

- `"k"` makes the keys weak. `"v"` makes the values weak. `"kv"` or `"vk"` makes both weak.
- A mode you leave out stays strong. Keys in a `"v"` table stay reachable, so that entry stays.
- A per-object cache can use a weak key or a weak value so the cache does not keep the object alive.
- An Instance is not the Luau reference. Collecting the reference does not delete the instance, and an instance that is still in the data model does not keep the Luau reference alive. Do not use a weak table to test whether an Instance is still in the data model. Release it with `Destroy` and drop the remaining references. Hierarchy changes are `AncestryChanged`. A tag leaving is GetInstanceRemovedSignal.
- Strings, numbers, and booleans are never collected as weak keys, so weakness only matters for tables, functions, threads, and userdata. The metatables page checked above does not say this.

```lua
local cache = setmetatable({}, { __mode = "k" })
local function getData(model: Model)
    local d = cache[model]
    if not d then
        d = { spawned = os.clock() }
        cache[model] = d
    end
    return d
end
```

## Links
[[Luau Language]] - [[Metatables]] - [[Luau Metamethods]] - [[Luau Dictionaries]] - [[Instance Destroy and Cleanup]] - CollectionService - [[Luau Performance Tips]] - [[Roblox Wiki]]

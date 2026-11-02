> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Closures and Upvalues

A closure is a function plus the outer local variables (upvalues) it references; those variables stay alive as long as the closure does.

- Upvalues are captured **by reference**: if the outer variable changes, the closure sees the new value.
- Luau gives each loop iteration a **fresh loop variable**, so callbacks created in a `for` loop capture the right `i`.
- **Factories:** closures give private state without tables or [[Metatables]].
- **Memory leaks:** a closure connected to a signal keeps everything it captures alive until disconnected. Capturing a `Player` or big table in a long-lived connection is a common leak. See [[RBXScriptSignal Connections]].
- Creating closures in hot loops allocates; hoist them out when performance matters. See [[Luau Performance Tips]].

```lua
local function counter()
    local n = 0
    return function()
        n += 1
        return n
    end
end
local next = counter()
print(next(), next()) --> 1 2
```

## Links
[[Luau Language]] - [[Luau Functions]] - [[Luau Variables and Scope]] - [[RBXScriptSignal Connections]] - [[Luau Performance Tips]] - [[Coroutines]] - [[Roblox Wiki]]

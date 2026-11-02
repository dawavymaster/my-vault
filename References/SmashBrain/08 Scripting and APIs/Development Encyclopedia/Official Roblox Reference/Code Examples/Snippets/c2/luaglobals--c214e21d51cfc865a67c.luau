-- Script A (sets a value)
_G.mySharedValue = "hello from Script A"

Note that relying on `_G` for cross-script communication introduces
ordering dependencies and makes code harder to reason about. Prefer
`Class.ModuleScript` for shared state when possible.

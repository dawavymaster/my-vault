> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Instance IsA

> [!success] Checked 2026-10-22
> [Object:IsA](https://create.roblox.com/docs/reference/engine/classes/Object#IsA). `Instance` inherits `Object`, so the call is `instance:IsA`. The parameter line says the class name is case-sensitive.

- `IsA` returns true when the object's class is equivalent to the given class, or is a subclass of that class. The object's own class counts. A superclass name counts too.
- The `Instance` page's example prints true for `"Part"`, `"BasePart"`, and `"Instance"` on the same object. `object:IsA("Object")` is always true, because every class inherits `Object`.
- To ignore inheritance, compare `ClassName` instead. `IsA` is not the check for a Luau `type` or `typeof` result.
- The `className` parameter is a string. Its summary says the check is case-sensitive. The page does not say what a different case returns.
- The return is a boolean. Security is `None`. Thread safety is `Safe`.
- `isA` is a deprecated spelling of `IsA`. That spelling is `Unsafe`.

## Links
[[Instance Destroy]] · [[Engine Services]] · [[Roblox Wiki]]

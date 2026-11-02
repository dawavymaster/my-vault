> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau typeof

> [!warning] Neither runtime page names enums or class names
> Checked 2026-10-22. [type](https://create.roblox.com/docs/reference/engine/globals/LuaGlobals#type) and [typeof](https://create.roblox.com/docs/reference/engine/globals/RobloxGlobals#typeof). `typeof` is the Roblox function. It returns a string, and it does not call Roblox-specific types `userdata`. The only examples on that page are `"Vector3"` and `"CFrame"`. Those are datatype names. The page does not say the result is a class name. `type` lists a closed set of results, and that set has no enum name. Neither page states the string for an Enum or an EnumItem.

`type` is the Luau function. Its only results are `"nil"`, `"number"`, `"string"`, `"boolean"`, `"table"`, `"vector"`, `"function"`, `"thread"`, `"userdata"`, and `"buffer"`. The result `"nil"` is a string, not the value nil. A table's basic type name is `"table"`. `buffer` and `vector` are Luau additions, not Lua. See [[Luau vector Type]] and [[Luau buffer Library]].

The `typeof` page does not say what it returns for nil or for a table. Do not treat those results as the same as `type`.

Enums are not a built-in Luau type. The [enums](https://create.roblox.com/docs/luau/enums) page says they exist only on Roblox. `type` has no `"Enum"` or `"EnumItem"` result, and it does not say which listed name an enum gets. `typeof` does not name Enum or EnumItem either.

The [type checking](https://create.roblox.com/docs/luau/type-checking) page also uses `typeof`, inside a type definition, to capture an inferred type. `typeof({Speed = 0, Wheels = 4})` there is a table type, not the runtime string `"table"`. Class names such as `Part`, and annotations such as `Enum.Material`, belong to that checker. They are not results published for the runtime functions. See [[Luau Type Checking]].

[[Luau typeof vs type]] says `typeof` of an enum item is `"EnumItem"`. The runtime pages checked here do not say that.

## Links
[[Luau typeof vs type]] · [[Luau Data Types]] · [[Luau Type Checking]] · [[Luau Tables]] · [[Luau nil and Truthiness]] · [[Luau vector Type]] · [[Luau buffer Library]] · [[Roblox Wiki]]

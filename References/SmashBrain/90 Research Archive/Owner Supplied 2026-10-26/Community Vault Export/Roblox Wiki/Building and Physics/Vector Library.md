> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Vector Library

> [!warning] Checked 2026-10-22
> [vector library](https://create.roblox.com/docs/reference/engine/libraries/vector) and [Luau vector library](https://luau.org/library). The two pages do not agree on a fourth component, and neither says a `vector` is a `Vector3`.

The Creator library page says this library uses vectors with three components, `x`, `y`, and `z`. The luau.org library page says the default configuration uses those three components. If 4-wide mode is enabled by setting the `LUA_VECTOR_SIZE` VM configuration to 4, vectors get an additional `w` component. That page does not say a script can set the configuration. Neither page says a `vector` is the same type as `Vector3`.

Components are read as `x` or `X`, `y` or `Y`, and `z` or `Z`. luau.org also names `w` or `W` in 4-wide mode. Both pages say the values are immutable, so writing one component is not supported.

The Creator page says `vector.create` takes `x`, `y`, and `z`, and that an omitted `z` is `0`. luau.org shows a three-argument constructor and a four-argument constructor. It says the three-argument constructor sets `w` to `0.0` in 4-wide mode. It does not say an omitted `z` is `0`.

The signed 16-bit integer vectors stay on [[Integer Vectors]].

## Links
[[Integer Vectors]] · [[Luau vector Type]]

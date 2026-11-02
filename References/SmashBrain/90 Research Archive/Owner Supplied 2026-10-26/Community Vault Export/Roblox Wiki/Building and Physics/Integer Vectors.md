> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Integer Vectors

> [!warning] Checked 2026-10-22
> [Vector3int16](https://create.roblox.com/docs/reference/engine/datatypes/Vector3int16) and [Vector2int16](https://create.roblox.com/docs/reference/engine/datatypes/Vector2int16). Each component is a signed 16-bit integer. These pages do not mention the Luau vector type.

`Vector3int16` is a 3D vector. `Vector2int16` is a 2D vector. Each page says not to confuse it with `Vector3` or `Vector2`, and not to confuse the two integer types with each other. They support component arithmetic and lack the usual vector functions. Neither page mentions the Luau `vector` type.

Each component's lower bound is −32,768 and its upper bound is 32,767. The constructor writes that same span as the half-open range from −2^15 up to, but not including, 2^15. A non-integer component is rounded down. A component outside that range may overflow. The page's example is 32,768, which becomes −32,768.

`Vector3int16.new` takes x, y, and z. `Vector2int16.new` takes x and y. Components are also available under the lowercase names. Adding, subtracting, or multiplying two integer vectors of the same type works component by component. Multiplying by a number does too, and that multiply is commutative. Dividing two integer vectors rounds down. Dividing by a number rounds toward zero.

Build a `Vector3` or `Vector2` by passing each component into that constructor. Passing the whole integer vector in as one argument is read as 0, and that call does not error.

`Region3int16` stores its corners as `Vector3int16`. The region rules stay on [[Region3]].

The `Vector2int16` description states both division roundings. The operations table on that same page omits them. The `Vector3int16` operations table keeps them.

## Links
[[Region3]] · [[Vector3 Math]] · [[Luau vector Type]] · [[Building and Physics]]

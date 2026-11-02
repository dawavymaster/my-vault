> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Vector Magnitude

> [!warning] Checked 2026-10-22
> [vector.magnitude](https://create.roblox.com/docs/reference/engine/libraries/vector#magnitude) and [Luau vector library](https://luau.org/library). The Creator page returns a Euclidean length from `x`, `y`, and `z` and does not say a fourth component is included. luau.org says this function includes the fourth component in 4-wide mode. The component split stays on [[Vector Library]].

`vector.magnitude(vec)` returns a `number`. The Creator page calls that number the magnitude, and the Euclidean length, of the vector. It publishes the computation `math.sqrt(vec.x^2 + vec.y^2 + vec.z^2)`. That formula names `x`, `y`, and `z`. The page does not say a fourth component is included. It does not name a unit.

luau.org says the function calculates the magnitude of the given vector. The same sentence says it includes the fourth component in 4-wide mode. That page does not publish a formula.

The Creator formula does not name a fourth component. luau.org says the fourth component is included in 4-wide mode. Both stay.

## Links
[[Vector Library]] · [[Luau vector Type]] · [[Building and Physics]] · [[Roblox Wiki]]

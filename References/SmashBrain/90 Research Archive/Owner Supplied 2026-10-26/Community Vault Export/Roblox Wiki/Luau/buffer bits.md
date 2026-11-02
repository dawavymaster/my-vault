> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# buffer bits

> [!success] Bit count is 0 through 32
> Checked 2026-10-22. [buffer](https://create.roblox.com/docs/reference/engine/libraries/buffer). [Luau buffer library](https://luau.org/library). Copy, fill, and length stay on [[buffer copy]]. Numeric reads stay on [[buffer numbers]].

- `buffer.readbits(b, bitOffset, bitCount)` reads that many bits at `bitOffset` and returns an unsigned integer. `bitOffset` starts at `0`. `bitCount` must be an integer from `0` through `32`. A count outside that range throws. Reading `0` bits returns `0`. The Creator page says a width of `0` is there so a dynamic count does not error.
- At bit offset `0`, a count of `8` matches `buffer.readu8`, `16` matches `buffer.readu16`, and `32` matches `buffer.readu32`. A count of `24` reads 24 bits. The page states no separate rule for any other count.
- `buffer.writebits(b, bitOffset, bitCount, value)` writes `bitCount` bits at `bitOffset`. The Creator page treats `value` as an unsigned 32-bit number and writes only the `bitCount` least significant bits. A count outside `0` through `32` throws. Writing `0` bits has no effect.
- The Creator page says `bitOffset` cannot be handled as a 32-bit integer the way a byte offset is, because the maximum buffer size is 1 GB. The library intro says a read or write that touches bytes outside the buffer throws.

The Luau library page lists both functions and the same `0` through `32` range. The Creator page is the one that states the throw, the zero-width result, the least-significant-bits rule, and the 8/16/32 matches. Those pages do not give two different results.

## Links
[[buffer copy]] · [[buffer numbers]] · [[Luau buffer Library]] · [[Roblox Wiki]]

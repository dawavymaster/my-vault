> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# buffer numbers

> [!success] Integer and float reads are little-endian
> Checked 2026-10-22. [buffer](https://create.roblox.com/docs/reference/engine/libraries/buffer). Offset `0` is the first byte. Offsets should be non-negative integers. If a read touches bytes outside the buffer, that call throws. The page says the integer and float reads and writes use little-endian encoding. It does not name another endian. String reads stay on [[buffer strings]]. The create cap stays on [[Luau buffer Library]].

- `buffer.readi8` reinterprets one byte as an 8-bit signed integer.
- `buffer.readu8` reinterprets one byte as an 8-bit unsigned integer.
- `buffer.readi16` reinterprets the bytes as a 16-bit signed integer.
- `buffer.readu16` reinterprets the bytes as a 16-bit unsigned integer.
- `buffer.readi32` reinterprets the bytes as a 32-bit signed integer.
- `buffer.readu32` reinterprets the bytes as a 32-bit unsigned integer.
- `buffer.readf32` reinterprets the bytes as a 32-bit float. A `NaN` bit pattern may come back as a different quiet `NaN`.
- `buffer.readf64` reinterprets the bytes as a 64-bit float. A `NaN` bit pattern may come back as a different quiet `NaN`.

Each call takes the buffer and a byte offset, and returns a number. The read entries do not publish a numeric range.

## Links
[[buffer strings]] · [[Luau buffer Library]] · [[Roblox Wiki]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau buffer Library

A `buffer` is a fixed-size, mutable block of raw bytes, read and written with the `buffer` library; ideal for compact serialization and networking.

- **Create:** `buffer.create(size)` (zero-filled), `buffer.fromstring(s)`; `buffer.tostring(b)`, `buffer.len(b)`.
- **Integers:** `readu8/writeu8`, `readi8`, `readu16/i16`, `readu32/i32` (little-endian).
- **Floats:** `readf32/writef32`, `readf64/writef64`.
- **Strings:** `readstring(b, offset, count)`, `writestring(b, offset, s)`.
- **Bulk:** `copy(target, tOff, source, sOff?, count?)`, `fill(b, off, value, count?)`.
- **Offsets are 0-based.** Counts and sizes must be non-negative integers. A read or write past the end errors. Integers and floats are little-endian. `writebits` takes a bit count from 0 to 32.
- `buffer.create` size must be a positive integer. The limit is 1 GiB (1,073,741,824 bytes). A large buffer can still fail to allocate when memory is low. Size is fixed; allocate a new buffer and `copy` to grow. Checked 2026-10-22 on [buffer](https://create.roblox.com/docs/reference/engine/libraries/buffer).
- Passing a buffer through a Roblox API, including a remote, does not keep the same object. The other side gets a copy. The same buffer cannot be used from more than one Actor. An unreliable remote still drops a payload over 1,000 bytes after encoding, and buffers are compressed, so the byte length is not the wire size. See [[UnreliableRemoteEvent]].
- Pairs with [[Luau bit32 Library]] for bit packing.

```lua
local b = buffer.create(10)
buffer.writeu32(b, 0, 123456)
buffer.writef32(b, 4, 1.5)
buffer.writeu16(b, 8, 42)
print(buffer.readu32(b, 0), buffer.readf32(b, 4))
```

## Links
[[Luau Language]] - [[Luau Data Types]] - [[Luau bit32 Library]] - [[Luau string Library]] - [[RemoteEvents]] - [[UnreliableRemoteEvent]] - [[Actor Thread Safety]] - [[Luau Performance Tips]] - [[Roblox Wiki]]

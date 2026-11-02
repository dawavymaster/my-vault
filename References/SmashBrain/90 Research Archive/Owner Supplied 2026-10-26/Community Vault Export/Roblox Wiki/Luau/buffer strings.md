> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# buffer strings

> [!success] String bytes use a zero-based offset
> Checked 2026-10-22. [buffer](https://create.roblox.com/docs/reference/engine/libraries/buffer). Offset `0` is the first byte. Offsets, counts, and sizes should be non-negative integers. If a read or write touches bytes outside the buffer, that call throws. The create cap stays on [[Luau buffer Library]].

- `buffer.readstring(b, offset, count)` reads a string of length `count` at that byte offset. The page calls `count` the length to read. It publishes no separate string-length cap.
- `buffer.writestring(b, offset, value, count?)` writes the string at that byte offset. When `count` is given, only that many bytes are taken from the string. That count cannot be larger than the string length. The parameter table lists no default for `count`. The page does not say what an omitted `count` writes.
- `buffer.tostring(b)` returns the buffer data as a string. It takes no offset and no count. The page states no error for this call.

The thrown error is for bytes outside the buffer. The writestring sentence says the count cannot be larger than the string, and it does not say that case throws.

## Links
[[Luau buffer Library]] · [[Luau string Library]] · [[Roblox Wiki]]

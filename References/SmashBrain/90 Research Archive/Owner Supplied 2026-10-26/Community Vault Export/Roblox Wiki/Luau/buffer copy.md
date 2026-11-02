> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# buffer copy

> [!warning] Overlapping copies are allowed
> Checked 2026-10-22. [buffer](https://create.roblox.com/docs/reference/engine/libraries/buffer). [Luau buffer library](https://luau.org/library). Numeric reads stay on [[buffer numbers]]. String offsets stay on [[buffer strings]].

- `buffer.copy(target, targetOffset, source, sourceOffset?, count?)` copies `count` bytes from `source` at `sourceOffset` into `target` at `targetOffset`. `source` and `target` can be the same buffer. Copying an overlapping region inside that buffer acts as if the source region is copied into a temporary buffer and then that buffer is copied onto the target. `sourceOffset` defaults to `0`. If `count` is omitted, the whole `source` data starting from `sourceOffset` is copied. Neither page publishes a separate copy cap.
- `buffer.fill(b, offset, value, count?)` sets `count` bytes to `value`. The Creator page says `value` is an integer from 0 through 255. Its description says those bytes start at `offset`. Its parameter table says an omitted `count` sets all bytes after that offset. The Luau library page says an omitted or nil `count` sets every byte from that offset through the end of the buffer.
- `buffer.len(b)` returns the size of the buffer in bytes. Neither page mentions a terminator.

If a copy or fill touches bytes outside the buffer, that call throws. The fill wording stays flagged. The two pages agree on the overlapping copy.

## Links
[[buffer numbers]] · [[buffer strings]] · [[Luau buffer Library]] · [[Roblox Wiki]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau utf8 Library

> [!warning] The Creator page and luau.org do not say the same thing
> Checked 2026-10-22. [utf8](https://create.roblox.com/docs/reference/engine/libraries/utf8) and the [Luau standard library](https://luau.org/library). The Creator parameter for `utf8.char` says each codepoint is in `[0, 0x10ffff]`. luau.org does not publish a range, and neither page says what an out-of-range value does. The Creator page says `utf8.codes` and `utf8.codepoint` raise on an invalid byte sequence. luau.org does not say that.

This library handles UTF-8 bytes. It does not classify characters. A byte index is negative when it counts from the end. A byte position passed into these functions is assumed to be the start of a sequence, or one past the end of the string. The page does not say that a bad position raises.

- `utf8.len` returns the codepoint count, or `nil` plus the first invalid byte. `#s` and `string.len` still count bytes. See [[Luau string Library]].
- `utf8.char` takes zero or more integers and concatenates their UTF-8 sequences. The Creator parameter text limits each integer to `[0, 0x10ffff]`. That range is not on the luau.org entry, and neither page states an error for a value outside it.
- `utf8.codes(s)` is the iterator for a `for` loop. Each step returns the byte position and the codepoint. The Creator page says it raises if it meets an invalid byte sequence, and that the iterator state starts at `0`.
- `utf8.codepoint(s, i, j)` returns the integers for sequences that start between byte positions `i` and `j`, both included. `i` defaults to `1` and `j` defaults to `i`. The Creator page says it raises on an invalid byte sequence.
- `utf8.offset(s, n, i)` returns the byte where the `n`-th codepoint starts, counting from `i`. A negative `n` counts backward from `i`. `n` of `0` is the start of the character that contains byte `i`. The description says `i` defaults to `1` when `n` is not negative, and to `#s + 1` when `n` is negative. The parameter table on the same page lists the default as `1`. It returns `nil` when that character is neither in the string nor just after the end.
- `utf8.charpattern` is the pattern `[%z\x01-\x7F\xC2-\xF4][\x80-\xBF]*`. The page says it matches a UTF-8 sequence when the string is valid.
- `utf8.graphemes` walks clusters and yields the first and last byte of each one. `utf8.nfcnormalize` composes characters. `utf8.nfdnormalize` decomposes them. No numeric cap is published.

## Links
[[Luau Language]] - [[Luau Strings]] - [[Luau string Library]] - [[Luau String Patterns]] - [[Text Filtering]] - [[ScreenGuis]] - [[Roblox Wiki]]

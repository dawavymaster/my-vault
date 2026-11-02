---
title: utf8.offset — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/utf8/functions/utf8.offset
owner: utf8
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/utf8.yaml
source_sha256: 11a244eabe27029423bc757e8e32ddb8e9e52d62181bc9abb914745a6f0a7ecd
member_sha256: 9448a38bbd61b8b9be985473be2adc6cd2f2c92a71b4b7952b0657ff82272f6d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/utf8.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# utf8.offset — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/utf8.md) · [Owner symbol route](../../../Routes/Libraries.md#utf8) · [Symbol home](../../../INDEX.md)

### Declaration

```text
utf8.offset(s: string, n: int, i: int = 1) -> int?
```

Returns the position (in bytes) where the encoding of the `n`‑th codepoint
of `s` (counting from byte position `i`) starts.

Returns the position (in bytes) where the encoding of the `n`‑th codepoint
of `s` (counting from byte position `i`) starts. A negative `n` gets
characters before position `i`. The default for `i` is `1` when `n` is
non-negative and `#s + 1` otherwise, so that `utf8.offset(s, -n)` gets the
offset of the `n`‑th character from the end of the string. If the
specified character is neither in the subject nor right after its end, the
function returns `nil`.

### Parameters

**s** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The UTF-8 encoded string to search within.

**n** — `int`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The character offset to seek. Positive values count forward, negative
values count backward, and `0` finds the start of the character at
byte position `i`.

**i** — `int`

Default field: `1`.

The byte position from which to start counting. Defaults to `1` when
`n` is non-negative and `#s + 1` when `n` is negative.

### Returns

**Result 1** — `int?`

The byte position where the target codepoint begins, or `nil` if the
character is not within the string.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/utf8.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/utf8#offset) · [Exact member record](../../../Records/Members/c553fc89ed7848e248a9.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

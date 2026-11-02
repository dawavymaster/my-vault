---
title: utf8.len — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/utf8/functions/utf8.len
owner: utf8
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/utf8.yaml
source_sha256: 11a244eabe27029423bc757e8e32ddb8e9e52d62181bc9abb914745a6f0a7ecd
member_sha256: b68c7e72735fc1dc6c726178ef0744f62bac50719ed9ecac2399e04314b84bcb
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/utf8.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# utf8.len — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/utf8.md) · [Owner symbol route](../../../Routes/Libraries.md#utf8) · [Symbol home](../../../INDEX.md)

### Declaration

```text
utf8.len(s: string, i: int = 1, j: int = -1) -> int
```

Returns the number of UTF-8 codepoints in a given string.

Returns the number of UTF-8 codepoints in the string _str_ that start
between positions `i` and `j` (both inclusive). The default for `i` is `1`
and for `j` is `-1`. If it finds any invalid byte sequence, returns a nil
value plus the position of the first invalid byte.

### Parameters

**s** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The UTF-8 encoded string to measure.

**i** — `int`

Default field: `1`.

The starting position.

**j** — `int`

Default field: `-1`.

The ending position.

### Returns

**Result 1** — `int`

The number of UTF-8 codepoints in the specified range, or `nil`
followed by the byte position of the first invalid byte sequence.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/utf8.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/utf8#len) · [Exact member record](../../../Records/Members/5676cfc089513cb73d27.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

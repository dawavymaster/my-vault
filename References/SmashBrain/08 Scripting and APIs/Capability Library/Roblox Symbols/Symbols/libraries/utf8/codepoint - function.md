---
title: utf8.codepoint — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/utf8/functions/utf8.codepoint
owner: utf8
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/utf8.yaml
source_sha256: 11a244eabe27029423bc757e8e32ddb8e9e52d62181bc9abb914745a6f0a7ecd
member_sha256: 2a696f1d7d58f5af307928c933dbe7f81ef02f0086bdcfb28d7638b53841dc32
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/utf8.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# utf8.codepoint — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/utf8.md) · [Owner symbol route](../../../Routes/Libraries.md#utf8) · [Symbol home](../../../INDEX.md)

### Declaration

```text
utf8.codepoint(str: string, i: int = 1, j: int = i) -> Tuple<int>
```

Returns the codepoints (as integers) from all codepoints in a given
string.

Returns the codepoints (as integers) from all codepoints in the provided
string (str) that start between byte positions `i` and `j` (both
included). The default for `i` is `1` and for `j` is `i`. It raises an
error if it meets any invalid byte sequence.

### Parameters

**str** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The UTF-8 encoded string to extract codepoints from.

**i** — `int`

Default field: `1`.

The index of the codepoint that should be fetched from this string.

**j** — `int`

Default field: `"i"`.

The index of the last codepoint between `i` and `j` that will be
returned. If excluded, this will default to the value of `i`.

### Returns

**Result 1** — `Tuple<int>`

The codepoints as integers for all characters that start between byte
positions `i` and `j`.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/utf8.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/utf8#codepoint) · [Exact member record](../../../Records/Members/c08a8cd68bf984899d14.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

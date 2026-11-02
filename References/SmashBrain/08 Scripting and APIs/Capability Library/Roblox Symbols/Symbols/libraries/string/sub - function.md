---
title: string.sub — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/string/functions/string.sub
owner: string
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/string.yaml
source_sha256: 38fa6717571966c688736e54bbb9fd5a60a95348cc7d361ce3f34cb313a41554
member_sha256: 813956d663697536e8f26bc241242fead91f38ce014b6e404f60a03784ca2d96
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/string.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# string.sub — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md) · [Owner symbol route](../../../Routes/Libraries.md#string) · [Symbol home](../../../INDEX.md)

### Declaration

```text
string.sub(s: string, i: int = 1, j: int = -1) -> string
```

Returns the substring of `s` that starts at `i` and continues until and
including `j`. `i` and `j` can be negative. `i` defaults to `1` and `j`
defaults to `-1`.

Returns the substring of `s` that starts at byte position `i` and
continues until and including byte position `j`. Both `i` and `j` can be
negative: `-1` refers to the last byte, `-2` to the second-to-last, and so
on. The default for `i` is `1` (the beginning) and `j` defaults to `-1`
(the end).

If the resolved `i` is less than `1`, it is corrected to `1`. If `j`
exceeds the string length, it is corrected to the string length. If after
these corrections `i` is greater than `j`, the function returns an empty
string.

```lua
local s = "Hello, world!"
print(string.sub(s, 1, 5))   -- Hello
print(string.sub(s, 8))      -- world!
print(string.sub(s, -6))     -- orld!
print(string.sub(s, -6, -2)) -- orld

-- Extract file extension
local filename = "script.lua"
local dot = string.find(filename, "%.")
print(string.sub(filename, dot + 1)) -- lua

-- Empty result when start > end
print(string.sub("abc", 3, 1)) -- (empty string)
```

### Parameters

**s** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The source string to extract a substring from.

**i** — `int`

Default field: `1`.

The starting byte position of the substring (negative values count
from the end).

**j** — `int`

Default field: `-1`.

The ending byte position of the substring, inclusive (negative values
count from the end).

### Returns

**Result 1** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/string.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/string#sub) · [Exact member record](../../../Records/Members/33ab4d6e69216a422260.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

---
title: string.match — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/string/functions/string.match
owner: string
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/string.yaml
source_sha256: 38fa6717571966c688736e54bbb9fd5a60a95348cc7d361ce3f34cb313a41554
member_sha256: 99bb9b88f686919d11bcc859f853a78e315f2cd6bc65b7f4f19b4ccca71b7b8f
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/string.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# string.match — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md) · [Owner symbol route](../../../Routes/Libraries.md#string) · [Symbol home](../../../INDEX.md)

### Declaration

```text
string.match(s: string, pattern: string, init: number = 1) -> string
```

Looks for the first match of `pattern` in the string `s`.

Looks for the first match of `pattern` in the string `s`. If the pattern
contains captures, the captured substrings are returned as separate
values; otherwise, the whole match is returned. If no match is found, the
function returns `nil`.

The optional third argument `init` specifies the byte position to start
the search (default `1`). A negative `init` counts from the end of the
string. Unlike [string.find()](find%20-%20function.md), this function returns captured
values directly rather than the match indices.

```lua
-- Extract matched substring
print(string.match("I have 42 cats", "%d+")) -- 42

-- Multiple captures
local year, month, day = string.match("2024-03-15", "(%d+)-(%d+)-(%d+)")
print(year, month, day) -- 2024 03 15

-- No match returns nil
print(string.match("hello", "%d+")) -- nil

-- Using init to skip ahead
print(string.match("foo123bar456", "%d+", 7)) -- 456

-- Anchored pattern
print(string.match("hello", "^%a+")) -- hello
```

### Parameters

**s** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The string to search for a pattern match.

**pattern** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The pattern to match against the string.

**init** — `number`

Default field: `1`.

The byte position at which to start searching.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/string.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/string#match) · [Exact member record](../../../Records/Members/b42224aa64680964aed1.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

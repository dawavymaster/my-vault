---
title: string.gmatch — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/string/functions/string.gmatch
owner: string
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/string.yaml
source_sha256: 38fa6717571966c688736e54bbb9fd5a60a95348cc7d361ce3f34cb313a41554
member_sha256: 7834bf4e942a33ae913d73429181e79a87b46ab5785e0a3cbd7a16467de7ce04
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/string.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# string.gmatch — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md) · [Owner symbol route](../../../Routes/Libraries.md#string) · [Symbol home](../../../INDEX.md)

### Declaration

```text
string.gmatch(s: string, pattern: string) -> function
```

Returns an iterator function that returns the next captures from pattern
over the string `s` each time it's called.

Returns an iterator function that, each time it is called, returns the
next captures from `pattern` over the string `s`. If the pattern has no
captures, the whole match is returned on each call.

The iterator is typically used in a generic `for` loop. When the pattern
contains capture groups, each call returns the captured substrings as
separate values. An empty match (zero-width) advances past the current
position by one character to avoid an infinite loop.

```lua
-- Iterate over all words in a sentence
for word in string.gmatch("Hello Roblox world", "%a+") do
    print(word)
end
-- Hello
-- Roblox
-- world

-- Extract key-value pairs using captures
local t = {}
for key, value in string.gmatch("name=Roblox, version=1.0", "(%w+)=(%w[%w.]*)") do
    t[key] = value
end
print(t.name, t.version) -- Roblox 1.0

-- Collect all digits
local digits = {}
for d in string.gmatch("abc123def456", "%d+") do
    table.insert(digits, d)
end
print(table.concat(digits, ", ")) -- 123, 456
```

### Parameters

**s** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The string to search for pattern matches.

**pattern** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The pattern to match repeatedly against the string.

### Returns

**Result 1** — `function`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/string.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/string#gmatch) · [Exact member record](../../../Records/Members/b21e62cff8e36f33d51a.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

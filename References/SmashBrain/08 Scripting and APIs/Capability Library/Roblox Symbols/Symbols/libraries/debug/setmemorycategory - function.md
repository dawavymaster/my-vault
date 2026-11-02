---
title: debug.setmemorycategory — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/debug/functions/debug.setmemorycategory
owner: debug
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/debug.yaml
source_sha256: b227a8b7d7ced3bbc19c0d0783ef66d70718d2d59a96ecb5763220939ed75554
member_sha256: bab05d1f152362d87df0b8ac12688cc79cc585be2c93a4e83efca1226b9e725b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/debug.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# debug.setmemorycategory — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/debug.md) · [Owner symbol route](../../../Routes/Libraries.md#debug) · [Symbol home](../../../INDEX.md)

### Declaration

```text
debug.setmemorycategory(tag: string) -> string
```

Assigns a custom tag to the current thread's memory category.

Assigns a custom tag name to the current thread's memory category in the
[Developer Console](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/studio/developer-console.md). Useful for analyzing
memory usage of multiple threads in the same script which would otherwise
be grouped together under the same tag/name. Returns the name of the
current thread's previous memory category.

### Parameters

**tag** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The custom name to assign to the current thread's memory category in
the Developer Console.

### Returns

**Result 1** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

The current thread's previous memory category.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/debug.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/debug#setmemorycategory) · [Exact member record](../../../Records/Members/11acbbfacf383d0c6e54.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

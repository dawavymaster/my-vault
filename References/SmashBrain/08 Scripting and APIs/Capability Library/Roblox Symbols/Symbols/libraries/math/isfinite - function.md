---
title: math.isfinite — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/math/functions/math.isfinite
owner: math
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/math.yaml
source_sha256: c572ebb5479b204829bdbad0f3eb17f28c74ab0a8e47589fd8f22f52720dc9fb
member_sha256: a8492ca3e38305de1c38156021032e42e612b92b47597530da70f9ed027fe7d5
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/math.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# math.isfinite — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/math.md) · [Owner symbol route](../../../Routes/Libraries.md#math) · [Symbol home](../../../INDEX.md)

### Declaration

```text
math.isfinite(x: number) -> boolean
```

Returns true if `x` is a finite number.

Returns true if `x` is a finite number, meaning it is neither NaN nor
positive or negative infinity (±[math.huge](huge%20-%20property.md)).

### Parameters

**x** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The number to test.

### Returns

**Result 1** — `boolean`

True if `x` is neither NaN nor infinity, false otherwise.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/math.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/math#isfinite) · [Exact member record](../../../Records/Members/9813e742a3c99b6e03e6.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

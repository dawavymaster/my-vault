---
title: Lighting:GetMoonPhase — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Lighting/methods/Lighting:GetMoonPhase
owner: Lighting
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Lighting.yaml
source_sha256: cfb69e7518308d9da487d301f44decff24024501a16e5517006248df6a6a3378
member_sha256: 16cfe8413bd2329b805dddfb73bf7449ffa5b4d3d281b702ff63362d2a152aff
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Lighting.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Lighting:GetMoonPhase — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Lighting.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#lighting) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Lighting:GetMoonPhase() -> float
```

Returns the moon's current phase.

Returns the moon's current phase. There is no way to change the moon's
phase so this will always return `0.75`.

### Deprecation notice

There is currently no way to change the moon's phase, and thus this method
should not be used.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `float`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Environment"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Lighting.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Lighting#GetMoonPhase) · [Exact member record](../../../Records/Members/f17481c1cf843546f449.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

---
title: Lighting.LightingChanged — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Lighting/events/Lighting.LightingChanged
owner: Lighting
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Lighting.yaml
source_sha256: cfb69e7518308d9da487d301f44decff24024501a16e5517006248df6a6a3378
member_sha256: 4331cbe7d4f8f4d7508d17e5d3a2c78683a4237fb493acf7e9b33a07288eeb7d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Lighting.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Lighting.LightingChanged — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Lighting.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#lighting) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Lighting.LightingChanged(skyChanged: boolean)
```

This event fires when a `Lighting` property is changed or a [Sky](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sky.md) is
added or removed from `Lighting`.

This event fires when a `Lighting` property is changed or a [Sky](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sky.md) is
added or removed from `Lighting`. See the `skyChanged` parameter for when
that flag is `true` versus `false`. Some Lighting property changes never
fire this event:

- Changing [GlobalShadows](GlobalShadows%20-%20property.md) will not fire this
  event.
- Changing fog properties [FogColor](FogColor%20-%20property.md),
  [FogStart](FogStart%20-%20property.md), or [FogEnd](FogEnd%20-%20property.md)
  will not fire this event.

In cases where this behavior is not desired, the [Object.Changed](../Object/Changed%20-%20event.md)
event or [Object:GetPropertyChangedSignal()](../Object/GetPropertyChangedSignal%20-%20method.md) method can be used.

### Parameters

**skyChanged** — `boolean`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

`true` when a [Sky](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sky.md) is added or removed, or when a Sky property
other than [Sky.SkyboxOrientation](../Sky/SkyboxOrientation%20-%20property.md) changes. `false` for Lighting
property changes, Atmosphere property changes, and SkyboxOrientation
changes.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "capabilities": [
    "Environment"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Lighting.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Lighting#LightingChanged) · [Exact member record](../../../Records/Members/1272ce97b7bfcb2398da.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

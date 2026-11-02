---
title: StudioDeviceSimulatorService:UpdateDeviceAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/StudioDeviceSimulatorService/methods/StudioDeviceSimulatorService:UpdateDeviceAsync
owner: StudioDeviceSimulatorService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StudioDeviceSimulatorService.yaml
source_sha256: 929498b441e6b3ee3d51b1a41021f9cf7750c619b8b945e4061a3c74eb550f29
member_sha256: a91dc81c45173d5ec37448b2fc30a00cae6206497eb35ffb992feb6d70a61eea
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioDeviceSimulatorService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StudioDeviceSimulatorService:UpdateDeviceAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StudioDeviceSimulatorService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#studiodevicesimulatorservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
StudioDeviceSimulatorService:UpdateDeviceAsync(deviceId: string, config: Dictionary) -> ()
```

Updates the configuration of an existing custom device.

Updates a custom device's configuration.

Errors if the target is a built-in preset.

### Parameters

**deviceId** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The unique identifier of the custom device to update.

**config** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A dictionary of device fields to apply. Uses patch semantics: omitted
optional fields retain their current values. Same schema as
`CreateDeviceAsync()`.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "PluginSecurity",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "StudioDeviceSimulatorService-UpdateDeviceAsync"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioDeviceSimulatorService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StudioDeviceSimulatorService#UpdateDeviceAsync) · [Exact member record](../../../Records/Members/f9fb6183d221523e5eef.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

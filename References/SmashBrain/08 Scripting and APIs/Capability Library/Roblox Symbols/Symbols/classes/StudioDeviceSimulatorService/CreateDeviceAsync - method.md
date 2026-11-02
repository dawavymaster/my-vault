---
title: StudioDeviceSimulatorService:CreateDeviceAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/StudioDeviceSimulatorService/methods/StudioDeviceSimulatorService:CreateDeviceAsync
owner: StudioDeviceSimulatorService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StudioDeviceSimulatorService.yaml
source_sha256: 929498b441e6b3ee3d51b1a41021f9cf7750c619b8b945e4061a3c74eb550f29
member_sha256: b011a0977ef59c830fe1d002af0a0b12bdd8884428409bc0bd9af84870165906
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioDeviceSimulatorService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StudioDeviceSimulatorService:CreateDeviceAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StudioDeviceSimulatorService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#studiodevicesimulatorservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
StudioDeviceSimulatorService:CreateDeviceAsync(config: Dictionary) -> string
```

Creates a custom device preset and returns its ID.

Creates a custom device and returns its newly assigned ID. Custom devices
are persisted to disk and appear in the Device Simulator UI.

Errors if any required field is missing or out of range.

### Parameters

**config** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A dictionary describing the new device. Required fields: `Name`
(string, 1-200 characters, cannot be `"default"`), `Width` (int,
1-7680 pixels), `Height` (int, 1-4320 pixels), `PixelDensity` (int,
72-10000 DPI). Optional fields: `DeviceForm` ([DeviceForm](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/DeviceForm.md),
default Phone), `ResolutionScale` (float, default 1.0, max 10.0),
`PortraitKeyboardHeight` (int, default 0), `LandscapeKeyboardHeight`
(int, default 0).

### Returns

**Result 1** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

string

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
  "StudioDeviceSimulatorService-CreateDeviceAsync"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioDeviceSimulatorService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StudioDeviceSimulatorService#CreateDeviceAsync) · [Exact member record](../../../Records/Members/e26dfdb0c042c91de0e7.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

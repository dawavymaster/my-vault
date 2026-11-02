---
title: StudioDeviceSimulatorService:GetScalingModeAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/StudioDeviceSimulatorService/methods/StudioDeviceSimulatorService:GetScalingModeAsync
owner: StudioDeviceSimulatorService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StudioDeviceSimulatorService.yaml
source_sha256: 929498b441e6b3ee3d51b1a41021f9cf7750c619b8b945e4061a3c74eb550f29
member_sha256: 3ed2c187a946ca54cf7d760af329195dfdd05b60e38b94e62fda18a137c466ba
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioDeviceSimulatorService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StudioDeviceSimulatorService:GetScalingModeAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StudioDeviceSimulatorService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#studiodevicesimulatorservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
StudioDeviceSimulatorService:GetScalingModeAsync() -> DeviceSimulatorScalingMode
```

Returns how the simulated resolution currently maps to the Studio
viewport.

Returns the current [DeviceSimulatorScalingMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/DeviceSimulatorScalingMode.md) for how the
simulated resolution maps to the Studio viewport. See
[SetScalingModeAsync()](SetScalingModeAsync%20-%20method.md)
for the available modes.

Requires an active device; errors when `GetDeviceAsync()` returns
`"default"`.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `DeviceSimulatorScalingMode` — [DeviceSimulatorScalingMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/DeviceSimulatorScalingMode.md)

The current [DeviceSimulatorScalingMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/DeviceSimulatorScalingMode.md).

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

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioDeviceSimulatorService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StudioDeviceSimulatorService#GetScalingModeAsync) · [Exact member record](../../../Records/Members/df1467226fb084f54b11.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

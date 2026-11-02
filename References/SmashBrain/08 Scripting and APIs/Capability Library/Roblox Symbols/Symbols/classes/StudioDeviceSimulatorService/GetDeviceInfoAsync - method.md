---
title: StudioDeviceSimulatorService:GetDeviceInfoAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/StudioDeviceSimulatorService/methods/StudioDeviceSimulatorService:GetDeviceInfoAsync
owner: StudioDeviceSimulatorService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StudioDeviceSimulatorService.yaml
source_sha256: 929498b441e6b3ee3d51b1a41021f9cf7750c619b8b945e4061a3c74eb550f29
member_sha256: 675f730143a171e9f5f12a1b4eedd024960269b47731b1740906d3ec2023a0cf
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioDeviceSimulatorService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StudioDeviceSimulatorService:GetDeviceInfoAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StudioDeviceSimulatorService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#studiodevicesimulatorservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
StudioDeviceSimulatorService:GetDeviceInfoAsync(deviceId: string) -> Dictionary
```

Returns the configuration dictionary for the specified device.

Returns a `DeviceConfiguration` for the specified device without
activating it. Useful for inspecting presets before choosing one to switch
to.

The returned dictionary contains the following fields:

<table size="small">
  <thead>
    <tr>
      <th>Field</th>
      <th>Type</th>
	  <th>Create/Update</th>
      <th>Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>DeviceId</code></td>
      <td>string</td>
	  <td>Read-only</td>
      <td>Unique identifier assigned by the service.</td>
    </tr>
    <tr>
      <td><code>Name</code></td>
      <td>string</td>
	  <td>Required</td>
      <td>Display name. 1 to 200 characters. Cannot be <code>"default"</code>.</td>
    </tr>
    <tr>
      <td><code>Width</code></td>
      <td>number</td>
	  <td>Required</td>
      <td>Screen width in pixels. Range: 1 to 7680.</td>
    </tr>
    <tr>
      <td><code>Height</code></td>
      <td>number</td>
	  <td>Required</td>
      <td>Screen height in pixels. Range: 1 to 4320.</td>
    </tr>
    <tr>
      <td><code>PixelDensity</code></td>
      <td>number</td>
	  <td>Required</td>
      <td>Pixel density in DPI. Range: 72 to 10000.</td>
    </tr>
    <tr>
      <td><code>DeviceForm</code></td>
      <td><code>Enum.DeviceForm</code></td>
	  <td>Optional (default: Phone)</td>
      <td>One of Phone, Tablet, Desktop, Console, VR.</td>
    </tr>
    <tr>
      <td><code>IsCustom</code></td>
      <td>boolean</td>
	  <td>Read-only</td>
      <td><code>true</code> if the device was user-created.</td>
    </tr>
    <tr>
      <td><code>ResolutionScale</code></td>
      <td>number</td>
	  <td>Optional (default: 1.0)</td>
      <td>Resolution scaling factor. Must be greater than 0, max 10.0.</td>
    </tr>
    <tr>
      <td><code>PortraitKeyboardHeight</code></td>
      <td>number</td>
	  <td>Optional (default: 0)</td>
      <td>Virtual keyboard height in portrait mode.</td>
    </tr>
    <tr>
      <td><code>LandscapeKeyboardHeight</code></td>
      <td>number</td>
	  <td>Optional (default: 0)</td>
      <td>Virtual keyboard height in landscape mode.</td>
    </tr>
  </tbody>
</table>

### Parameters

**deviceId** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The unique identifier of the device to query. Must be a valid ID from
`GetDeviceListAsync()`; cannot be `"default"`.

### Returns

**Result 1** — `Dictionary`

A dictionary containing the device configuration and passed to
`CreateDeviceAsync` and `UpdateDeviceAsync`.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioDeviceSimulatorService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StudioDeviceSimulatorService#GetDeviceInfoAsync) · [Exact member record](../../../Records/Members/40e2cab8da33fcc02ffb.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

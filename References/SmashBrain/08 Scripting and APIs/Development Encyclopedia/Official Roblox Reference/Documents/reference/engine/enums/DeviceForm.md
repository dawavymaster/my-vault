---
title: DeviceForm — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/DeviceForm.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DeviceForm.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DeviceForm

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DeviceForm.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the physical form factor of a device used during Studio device
emulation.


Studio-only device form factor for device emulation. Passed as the
`DeviceForm` field of the device info table accepted by
[StudioDeviceSimulatorService:CreateDeviceAsync()](../classes/StudioDeviceSimulatorService.md) and
[StudioDeviceSimulatorService:UpdateDeviceAsync()](../classes/StudioDeviceSimulatorService.md), and exposed on
device records returned by
[StudioDeviceSimulatorService:GetDeviceListAsync()](../classes/StudioDeviceSimulatorService.md).


## Items

### Console

Represents a gaming console device, such as an Xbox or PlayStation.


**Value:** 0

### Phone

Represents a mobile phone with a touchscreen.


**Value:** 1

### Tablet

Represents a tablet with a touchscreen.


**Value:** 2

### Desktop

Represents a desktop or laptop computer.


**Value:** 3

### VR

Represents a virtual reality headset.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

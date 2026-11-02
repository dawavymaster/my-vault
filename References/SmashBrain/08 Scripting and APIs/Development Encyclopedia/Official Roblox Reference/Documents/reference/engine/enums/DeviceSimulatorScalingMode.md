---
title: DeviceSimulatorScalingMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/DeviceSimulatorScalingMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DeviceSimulatorScalingMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DeviceSimulatorScalingMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DeviceSimulatorScalingMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls how the Device Simulator viewport scales the simulated device
resolution within the Studio window.


Controls how the Device Simulator viewport scales the simulated device
resolution within the Studio window. The active mode is read and written via
[StudioDeviceSimulatorService:GetScalingModeAsync()](../classes/StudioDeviceSimulatorService.md) and
[StudioDeviceSimulatorService:SetScalingModeAsync()](../classes/StudioDeviceSimulatorService.md). The default mode
is [DeviceSimulatorScalingMode.ScaleToPhysicalSize](DeviceSimulatorScalingMode.md).


## Items

### ScaleToPhysicalSize

Scales the simulated viewport so that its pixels correspond to their
physical size on the developer's monitor, computed from the screen DPI and
an optional target DPI override.


**Value:** 0

### ActualResolution

Renders the simulated viewport at a 1:1 pixel mapping with no scaling
applied.


**Value:** 1

### FitToWindow

Scales the simulated viewport uniformly to fill as much of the available
Studio window as possible while preserving the device's aspect ratio.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

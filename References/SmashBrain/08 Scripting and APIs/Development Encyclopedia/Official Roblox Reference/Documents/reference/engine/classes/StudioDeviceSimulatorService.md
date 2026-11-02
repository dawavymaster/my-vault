---
title: StudioDeviceSimulatorService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/StudioDeviceSimulatorService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioDeviceSimulatorService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StudioDeviceSimulatorService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioDeviceSimulatorService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Service allowing you to control Studio's Device Simulator.


Provides programmatic control over Studio's Device Simulator. Use this service
to switch between device presets, override resolution and pixel density,
control orientation and scaling, and manage custom device profiles from a
plugin or from an external tool connected through the MCP server.

All methods are asynchronous and yield the calling coroutine. The service is
available in **Edit mode** and **Play Client**. Methods that modify the active
simulation state are blocked in **PlayServer** mode.

##### Limitations

- All methods are asynchronous and yield the calling coroutine.
- Methods that modify the active simulation state (`SetDeviceAsync`,
  `StopSimulationAsync`, `SetOrientationAsync`, `SetResolutionAsync`,
  `SetPixelDensityAsync`, `SetScalingModeAsync`) error in PlayServer mode.
  They work in Edit mode and Play Client.
- `UpdateDeviceAsync` and `RemoveDeviceAsync` error when called on built-in
  presets.
- Resolution, DPI, and scaling mode methods require an active device and error
  when `GetDeviceAsync()` returns "default".
- Resolution and DPI overrides are session-level. They are not persisted and
  are cleared on `SetDeviceAsync`.
- Built-in presets are immutable.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

## Methods

### StudioDeviceSimulatorService:CreateDeviceAsync

Creates a custom device preset and returns its ID.


Creates a custom device and returns its newly assigned ID. Custom devices
are persisted to disk and appear in the Device Simulator UI.

Errors if any required field is missing or out of range.


**Code Samples:** ["StudioDeviceSimulatorService-CreateDeviceAsync"]

**Parameters**

- config (`Dictionary`): A dictionary describing the new device. Required fields: `Name`
(string, 1-200 characters, cannot be `"default"`), `Width` (int,
1-7680 pixels), `Height` (int, 1-4320 pixels), `PixelDensity` (int,
72-10000 DPI). Optional fields: `DeviceForm` ([DeviceForm](../enums/DeviceForm.md),
default Phone), `ResolutionScale` (float, default 1.0, max 10.0),
`PortraitKeyboardHeight` (int, default 0), `LandscapeKeyboardHeight`
(int, default 0).


**Returns**

- result (`string`): string


**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### StudioDeviceSimulatorService:GetDeviceAsync

Returns the ID of the currently active device, or `"default"` if none is
active.


Returns the ID of the currently active device, or `"default"` if no device
is active.


**Returns**

- result (`string`): string


**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### StudioDeviceSimulatorService:GetDeviceInfoAsync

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


**Parameters**

- deviceId (`string`): The unique identifier of the device to query. Must be a valid ID from
`GetDeviceListAsync()`; cannot be `"default"`.


**Returns**

- result (`Dictionary`): A dictionary containing the device configuration and passed to
`CreateDeviceAsync` and `UpdateDeviceAsync`.


**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### StudioDeviceSimulatorService:GetDeviceListAsync

Returns an array of all available device IDs.


Returns an array of device IDs for all available presets, including
built-in and custom devices.


**Code Samples:** ["StudioDeviceSimulatorService-GetDeviceListAsync"]

**Returns**

- result (`Array`): An array of device IDs.


**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### StudioDeviceSimulatorService:GetOrientationAsync

Returns the current simulated screen orientation.


Returns the current simulated orientation.


**Returns**

- result (`ScreenOrientation`): ScreenOrientation


**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### StudioDeviceSimulatorService:GetPixelDensityAsync

Returns the current simulated pixel density in DPI.


Returns the current simulated pixel density.


**Returns**

- result (`float`): number


**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### StudioDeviceSimulatorService:GetResolutionAsync

Returns the current simulated viewport resolution.


Returns the current simulated resolution.


**Returns**

- result (`Vector2`): Vector2


**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### StudioDeviceSimulatorService:GetScalingModeAsync

Returns how the simulated resolution currently maps to the Studio
viewport.


Returns the current [DeviceSimulatorScalingMode](../enums/DeviceSimulatorScalingMode.md) for how the
simulated resolution maps to the Studio viewport. See
[SetScalingModeAsync()](StudioDeviceSimulatorService.md)
for the available modes.

Requires an active device; errors when `GetDeviceAsync()` returns
`"default"`.


**Returns**

- result (`DeviceSimulatorScalingMode`): The current [DeviceSimulatorScalingMode](../enums/DeviceSimulatorScalingMode.md).


**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### StudioDeviceSimulatorService:RemoveDeviceAsync

Removes a custom device from the catalog.


Removes a custom device.

Errors if the target is a built-in preset.


**Parameters**

- deviceId (`string`): The unique identifier of the custom device to remove.


**Returns**

- result (`()`): 

**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### StudioDeviceSimulatorService:SetDeviceAsync

Activates the specified device or stops simulation if `"default"` is
passed.


Activates the specified device. Passing `"default"` stops simulation and
is equivalent to calling `StopSimulationAsync`.

Errors in PlayServer mode. Errors if the device ID does not exist.


**Parameters**

- deviceId (`string`): The unique identifier of the device to activate, or `"default"` to
stop simulation.


**Returns**

- result (`()`): 

**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### StudioDeviceSimulatorService:SetOrientationAsync

Sets the simulated screen orientation.


Sets or gets the simulated screen orientation. Accepts Portrait,
LandscapeLeft, or LandscapeRight. Other values will error.

Errors in PlayServer mode.


**Parameters**

- orientation (`ScreenOrientation`): The target screen orientation. Accepted values are
[ScreenOrientation.Portrait](../enums/ScreenOrientation.md),
[ScreenOrientation.LandscapeLeft](../enums/ScreenOrientation.md), or
[ScreenOrientation.LandscapeRight](../enums/ScreenOrientation.md).


**Returns**

- result (`()`): 

**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### StudioDeviceSimulatorService:SetPixelDensityAsync

Overrides the simulated pixel density in DPI for the current session.


Overrides or returns the simulated pixel density in DPI. Session-level;
cleared on device switch.

This method requires an active device. `SetPixelDensityAsync` also errors
in PlayServer mode.


**Parameters**

- density (`float`): The pixel density override in DPI. Must be between 72 and 10000.


**Returns**

- result (`()`): 

**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### StudioDeviceSimulatorService:SetResolutionAsync

Overrides the simulated viewport resolution for the current session.


Overrides the simulated viewport resolution or returns the current
resolution as a Vector2. Overrides are session-level and cleared when you
switch devices.

Coordinates are in landscape space: the first parameter maps to the
horizontal axis in landscape, the second to the vertical axis. In
portrait, axes are swapped automatically.

Both methods require an active device. They error if `GetDeviceAsync()`
returns `"default"`. `SetResolutionAsync` also errors in PlayServer mode.


**Parameters**

- width (`int`): The viewport width in pixels (horizontal axis in landscape
orientation). Range: 1 to 7680.


- height (`int`): The viewport height in pixels (vertical axis in landscape
orientation). Range: 1 to 4320.


**Returns**

- result (`()`): 

**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### StudioDeviceSimulatorService:SetScalingModeAsync

Sets how the simulated resolution maps to the Studio viewport.


Controls how the simulated resolution maps to the Studio viewport.

- `ScaleToPhysicalSize` scales the viewport to approximate physical device
  size.
- `ActualResolution` renders at exact pixel resolution.
- `FitToWindow` scales to fill the viewport.

Both methods require an active device. `SetScalingModeAsync` also errors
in PlayServer mode.


**Parameters**

- mode (`DeviceSimulatorScalingMode`): The scaling mode to apply. One of
[DeviceSimulatorScalingMode.ScaleToPhysicalSize](../enums/DeviceSimulatorScalingMode.md),
[DeviceSimulatorScalingMode.ActualResolution](../enums/DeviceSimulatorScalingMode.md), or
[DeviceSimulatorScalingMode.FitToWindow](../enums/DeviceSimulatorScalingMode.md).


**Returns**

- result (`()`): 

**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### StudioDeviceSimulatorService:StopSimulationAsync

Stops the active device simulation.


Stops the active simulation. Prefer this over `SetDeviceAsync("default")`
for clarity.

Errors in PlayServer mode.


**Returns**

- result (`()`): 

**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### StudioDeviceSimulatorService:UpdateDeviceAsync

Updates the configuration of an existing custom device.


Updates a custom device's configuration.

Errors if the target is a built-in preset.


**Code Samples:** ["StudioDeviceSimulatorService-UpdateDeviceAsync"]

**Parameters**

- deviceId (`string`): The unique identifier of the custom device to update.


- config (`Dictionary`): A dictionary of device fields to apply. Uses patch semantics: omitted
optional fields retain their current values. Same schema as
`CreateDeviceAsync()`.


**Returns**

- result (`()`): 

**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

## Events

### StudioDeviceSimulatorService.ConfigurationChanged

Fires when the active simulation state changes.


Fires when the active simulation state changes: device switch,
orientation, resolution, pixel density, scaling mode, or user interaction
with the Device Simulator UI. Does not fire for catalog-only operations
such as `CreateDeviceAsync`, `UpdateDeviceAsync` on a non-active device,
`RemoveDeviceAsync` on a non-active device, or `GetDeviceInfoAsync`.

Getter calls inside the handler are async and will yield.


**Code Samples:** ["StudioDeviceSimulatorService-ConfigurationChanged"]

**Security:** PluginSecurity

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#studiodevicesimulatorservice) — 14 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

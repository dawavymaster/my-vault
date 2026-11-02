---
title: MDN — Web Bluetooth API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Web_Bluetooth_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bc572f13e0b7b81fd4818143efd5b7ebb46d0af8cd618aec5ceade75c9dd8dae
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 469
upstream_status:
- experimental
---

# MDN — Web Bluetooth API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Bluetooth: requestDevice() method](Web-API-Bluetooth-requestDevice--349315cb0e.md) · [BluetoothCharacteristicProperties](Web-API-BluetoothCharacteristicProperties--c8e97081b1.md) · [BluetoothRemoteGATTCharacteristic](Web-API-BluetoothRemoteGATTCharacteristic--54254a7af0.md) · [HTMLGeolocationElement: permissionStatus property](Web-API-HTMLGeolocationElement-permissionStatus--6d3688ac32.md) · [Permissions: query() method](Web-API-Permissions-query--fa5bf04421.md) · [Permissions API](Web-API-Permissions_API--f6a5cf408a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Web_Bluetooth_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_bluetooth_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_bluetooth_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.Bluetooth`

## Reference text

[MDN DefaultAPISidebar — Bluetooth API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Bluetooth_API)[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Web_Bluetooth_API)

The Web Bluetooth API provides the ability to connect and interact with Bluetooth Low Energy peripherals.

> [!NOTE]
> This API is _not available_ in [Web Workers](Web-API-Web_Workers_API--375311b38e.md) (not exposed via [WorkerNavigator](Web-API-WorkerNavigator--25bfc519f1.md)).

## Interfaces

- [Bluetooth](https://developer.mozilla.org/en-US/docs/Web/API/Bluetooth)
  - : Provides methods to query Bluetooth availability and request access to devices.
- [BluetoothCharacteristicProperties](Web-API-BluetoothCharacteristicProperties--c8e97081b1.md)
  - : Provides properties of a particular `BluetoothRemoteGATTCharacteristic`.
- [BluetoothDevice](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothDevice)
  - : Represents a Bluetooth device inside a particular script execution environment.
- [BluetoothRemoteGATTCharacteristic](Web-API-BluetoothRemoteGATTCharacteristic--54254a7af0.md)
  - : Represents a GATT Characteristic, which is a basic data element that provides further information about a peripheral's service.
- [BluetoothRemoteGATTDescriptor](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothRemoteGATTDescriptor)
  - : Represents a GATT Descriptor, which provides further information about a characteristic's value.
- [BluetoothRemoteGATTServer](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothRemoteGATTServer)
  - : Represents a GATT Server on a remote device.
- [BluetoothRemoteGATTService](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothRemoteGATTService)
  - : Represents a service provided by a GATT server, including a device, a list of referenced services, and a list of the characteristics of this service.

## Extensions to other interfaces

The Bluetooth API extends the following APIs, adding the listed features.

### Navigator

- [Navigator.bluetooth](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/bluetooth)
  - : Returns a [Bluetooth](https://developer.mozilla.org/en-US/docs/Web/API/Bluetooth) object for the current document, providing access to Web Bluetooth API functionality.

## Security considerations

The Web Bluetooth API can only be used in a secure context.

Access to the API is controlled by the [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) directive [bluetooth](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-bluetooth--bb4a6df77b.md).
The default allowlist for the `bluetooth` policy is `self`, which enables Bluetooth usage in same-origin nested frames but prevents access by third-party content by default.
Cross-origin access is enabled by specifying the allowed origins in both the `Permissions-Policy: bluetooth` HTTP header and the desired `<iframe>`.

In order to use the feature the user must first grant explicit permission (they will not be prompted for access if it is not allowed for other reasons, such as being blocked by a Permissions Policy).
The permission prompt is displayed when calling [Bluetooth.requestDevice()](Web-API-Bluetooth-requestDevice--349315cb0e.md) to request access to a new Bluetooth device for which permission is not granted (the owning global object must also have [transient activation](https://developer.mozilla.org/en-US/docs/Glossary/transient%20activation)).
You can use [Bluetooth.getDevices()](https://developer.mozilla.org/en-US/docs/Web/API/Bluetooth/getDevices) to retrieve any devices that have previously been granted permission for the site.

The [Permissions API](Web-API-Permissions_API--f6a5cf408a.md) [navigator.permissions.query()](Web-API-Permissions-query--fa5bf04421.md) method can be used with the `bluetooth` permission to test whether a site has permission to use Bluetooth devices.
The permission state will be `granted`, `denied` or `prompt` (requires user acknowledgement of a prompt):

```js
const btPermission = await navigator.permissions.query({ name: "bluetooth" });
if (btPermission.state !== "denied") {
  // Do something
}
```

<!-- The section below is specification correct, but not implemented at time of writing: https://github.com/WebBluetoothCG/web-bluetooth/issues/620#issuecomment-1986689299.
-->
<!--
You can also use `query()` to directly retrieve devices that have previously been granted permission for the site.
For example, the following code (modified from the example in the specification) returns the last Bluetooth device that was used, and for which the user granted permission:

```js
const btPermission = await navigator.permissions.query({
  name: "bluetooth",
  deviceId: sessionStorage.lastDevice,
});
if (result.devices.length === 1) {
  return result.devices[0];
} else {
  throw new DOMException("Lost permission", "NotFoundError");
}
```

Note that the options that can be passed to `query()` for the `bluetooth` permission are the same as the options that can be passed as arguments to [Bluetooth.requestDevice()](Web-API-Bluetooth-requestDevice--349315cb0e.md).
The returned [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) resolves to a `BluetoothPermissionResult`, an extended [PermissionStatus](Web-API-HTMLGeolocationElement-permissionStatus--6d3688ac32.md) object that returns an array of permitted devices in its `devices` property.
-->

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_Bluetooth_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_Bluetooth_API)

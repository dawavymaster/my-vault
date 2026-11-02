---
title: MDN — USBDevice
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/USBDevice
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5c17bd6bea205047f9bb1b8b0413a0cb9c885d027ac6125b7a63914fbc41fc49
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 545
upstream_status:
- experimental
---

# MDN — USBDevice

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebUSB API](Web-API-WebUSB_API--430c33e656.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/usbdevice/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/usbdevice/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.USBDevice`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice)*[secure context required]**[worker availability: see upstream page]*

The **`USBDevice`** interface of the [WebUSB API](Web-API-WebUSB_API--430c33e656.md) provides access to metadata about a paired USB device and methods for controlling it.

## Instance properties

- [USBDevice.configuration](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/configuration) *[read-only]* *[experimental]*
  - : A [USBConfiguration](https://developer.mozilla.org/en-US/docs/Web/API/USBConfiguration) object for the currently selected interface for a paired USB device.
- [USBDevice.configurations](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/configurations) *[read-only]* *[experimental]*
  - : An [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of device-specific interfaces for controlling a paired USB device.
- [USBDevice.deviceClass](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/deviceClass) *[read-only]* *[experimental]*
  - : One of three properties that identify USB devices for the purpose of loading a USB driver that will work with that device. The other two properties are `USBDevice.deviceSubclass` and `USBDevice.deviceProtocol`.
- [USBDevice.deviceProtocol](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/deviceProtocol) *[read-only]* *[experimental]*
  - : One of three properties that identify USB devices for the purpose of loading a USB driver that will work with that device. The other two properties are `USBDevice.deviceClass` and `USBDevice.deviceSubclass`.
- [USBDevice.deviceSubclass](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/deviceSubclass) *[read-only]* *[experimental]*
  - : One of three properties that identify USB devices for the purpose of loading a USB driver that will work with that device. The other two properties are `USBDevice.deviceClass` and `USBDevice.deviceProtocol`.
- [USBDevice.deviceVersionMajor](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/deviceVersionMajor) *[read-only]* *[experimental]*
  - : The major version number of the device in a semantic versioning scheme.
- [USBDevice.deviceVersionMinor](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/deviceVersionMinor) *[read-only]* *[experimental]*
  - : The minor version number of the device in a semantic versioning scheme.
- [USBDevice.deviceVersionSubminor](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/deviceVersionSubminor) *[read-only]* *[experimental]*
  - : The patch version number of the device in a semantic versioning scheme.
- [USBDevice.manufacturerName](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/manufacturerName) *[read-only]* *[experimental]*
  - : The name of the organization that manufactured the USB device.
- [USBDevice.opened](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/opened) *[read-only]* *[experimental]*
  - : Indicates whether a session has been started with a paired USB device.
- [USBDevice.productId](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/productId) *[read-only]* *[experimental]*
  - : The manufacturer-defined code that identifies a USB device.
- [USBDevice.productName](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/productName) *[read-only]* *[experimental]*
  - : The manufacturer-defined name that identifies a USB device.
- [USBDevice.serialNumber](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/serialNumber) *[read-only]* *[experimental]*
  - : The manufacturer-defined serial number for the specific USB device.
- [USBDevice.usbVersionMajor](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/usbVersionMajor) *[read-only]* *[experimental]*
  - : One of three properties that declare the USB protocol version supported by the device. The other two properties are `USBDevice.usbVersionMinor` and `USBDevice.usbVersionSubminor`.
- [USBDevice.usbVersionMinor](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/usbVersionMinor) *[read-only]* *[experimental]*
  - : One of three properties that declare the USB protocol version supported by the device. The other two properties are `USBDevice.usbVersionMajor` and `USBDevice.usbVersionSubminor`.
- [USBDevice.usbVersionSubminor](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/usbVersionSubminor) *[read-only]* *[experimental]*
  - : One of three properties that declare the USB protocol version supported by the device. The other two properties are `USBDevice.usbVersionMajor` and `USBDevice.usbVersionMinor`.
- [USBDevice.vendorId](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/vendorId) *[read-only]* *[experimental]*
  - : The official usb.org-assigned vendor ID.

## Instance methods

- [USBDevice.claimInterface()](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/claimInterface) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when the requested interface is claimed for exclusive access.
- [USBDevice.clearHalt()](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/clearHalt) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when a halt condition is cleared.
- [USBDevice.controlTransferIn()](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/controlTransferIn) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a [USBInTransferResult](https://developer.mozilla.org/en-US/docs/Web/API/USBInTransferResult) when a command or status operation has been transmitted to the USB device.
- [USBDevice.controlTransferOut()](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/controlTransferOut) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a [USBOutTransferResult](https://developer.mozilla.org/en-US/docs/Web/API/USBOutTransferResult) when a command or status operation has been transmitted from the USB device.
- [USBDevice.close()](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/close) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when all open interfaces are released and the device session has ended.
- [USBDevice.forget()](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/forget) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves after all open interfaces are released, the device session has ended, and the permission is reset.
- [USBDevice.isochronousTransferIn()](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/isochronousTransferIn) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a [USBIsochronousInTransferResult](https://developer.mozilla.org/en-US/docs/Web/API/USBIsochronousInTransferResult) when time sensitive information has been transmitted to the USB device.
- [USBDevice.isochronousTransferOut()](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/isochronousTransferOut) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a [USBIsochronousOutTransferResult](https://developer.mozilla.org/en-US/docs/Web/API/USBIsochronousOutTransferResult) when time sensitive information has been transmitted from the USB device.
- [USBDevice.open()](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/open) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when a device session has started.
- [USBDevice.releaseInterface()](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/releaseInterface) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when a claimed interface is released from exclusive access.
- [USBDevice.reset()](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/reset) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when the device is reset and all app operations canceled and their promises rejected.
- [USBDevice.selectAlternateInterface()](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/selectAlternateInterface) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when the specified alternative endpoint is selected.
- [USBDevice.selectConfiguration()](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/selectConfiguration) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when the specified configuration is selected.
- [USBDevice.transferIn()](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/transferIn) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a [USBInTransferResult](https://developer.mozilla.org/en-US/docs/Web/API/USBInTransferResult) when bulk or interrupt data is received from the USB device.
- [USBDevice.transferOut()](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice/transferOut) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a [USBOutTransferResult](https://developer.mozilla.org/en-US/docs/Web/API/USBOutTransferResult) when bulk or interrupt data is sent to the USB device.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/USBDevice)

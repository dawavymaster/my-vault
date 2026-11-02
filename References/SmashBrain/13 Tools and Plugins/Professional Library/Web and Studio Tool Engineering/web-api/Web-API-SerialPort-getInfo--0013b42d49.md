---
title: 'MDN — SerialPort: getInfo() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/getInfo
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d765546afdcca75b95af886b64542785a726270493e55538afbd75e1506ebaaf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 162
---

# MDN — SerialPort: getInfo() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Serial: requestPort() method](Web-API-Serial-requestPort--f82969eee9.md) · [SerialPort](Web-API-SerialPort--8ef5cd31c6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/getInfo) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serialport/getinfo/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serialport/getinfo/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.SerialPort.getInfo`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`getInfo()`** method of the [SerialPort](Web-API-SerialPort--8ef5cd31c6.md) interface returns an object containing identifying information for the device available via the port.

## Syntax

```js-nolint
getInfo()
```

### Parameters

None.

### Return value

An object containing the following properties:

- `usbVendorId`
  - : If the port is part of a USB device, this property is a positive integer that identifies the device's vendor. If not, it is `undefined`.
- `usbProductId`
  - : If the port is part of a USB device, this property is a positive integer that identifies the USB device. If not, it is `undefined`.
- `bluetoothServiceClassId` *[experimental]*
  - : If the port is a Bluetooth RFCOMM service, this property is a positive integer or string representing the device's Bluetooth service class ID. If not, it is `undefined`.

## Examples

### Get information from a selected device

This snippet calls the [Serial.requestPort()](Web-API-Serial-requestPort--f82969eee9.md) method when a `<button>` is pressed.
We pass a filter to `requestPort()` to filter for Arduino Uno USB devices.
Once a port is requested, we call `getInfo()` to return the device's `usbProductId` and `usbVendorId`.

```html
<button id="connect">Connect</button>
```

```js
const connectBtn = document.getElementById("connect");

// Filter for devices with the Arduino Uno USB Vendor/Product IDs
const filters = [
  { usbVendorId: 0x2341, usbProductId: 0x0043 },
  { usbVendorId: 0x2341, usbProductId: 0x0001 },
];

connectBtn.addEventListener("click", async () => {
  try {
    // Prompt the user to select an Arduino Uno device
    const port = await navigator.serial.requestPort({ filters });

    // Return the device's identifying info
    const { usbProductId, usbVendorId } = port.getInfo();
  } catch (e) {
    // The user didn't select a device
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/getInfo)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/getInfo)

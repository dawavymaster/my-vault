---
title: 'MDN — Serial: requestPort() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Serial/requestPort
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cadd0f519e7635c7708789b72d05f39c8649c516965367223892770b150461dd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 570
---

# MDN — Serial: requestPort() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Transient activation](../glossary/Glossary-Transient_activation--246fe34a03.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Serial](Web-API-Serial--c3d77c545f.md) · [SerialPort](Web-API-SerialPort--8ef5cd31c6.md) · [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Serial/requestPort) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serial/requestport/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serial/requestport/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Serial.requestPort`

## Reference text

*[secure context required]*

The **`requestPort()`** method of the [Serial](Web-API-Serial--c3d77c545f.md) interface presents the user with a dialog asking them to select a serial device to connect to. It returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an instance of [SerialPort](Web-API-SerialPort--8ef5cd31c6.md) representing the device chosen by the user.

## Syntax

```js-nolint
requestPort()
requestPort(options)
```

### Parameters

- `options` *[optional]*
  - : An object with the following properties:
    - `filters` *[optional]*
      - : A list of objects containing vendor, product, or Bluetooth service class IDs used to filter the specific device types made available for the user to request a connection to.
        If no filters are specified, the user is presented with a list of every available device to choose from.
        Filters can contain the following values:
        - `bluetoothServiceClassId` *[optional]*
          - : A positive integer or string representing a Bluetooth service class ID.
            This can be a 16- or 32-bit UUID alias, any valid UUID, or a valid name from a [GATT assigned services key](https://github.com/WebBluetoothCG/registries/blob/master/gatt_assigned_services.txt).
        - `usbVendorId` *[optional]*
          - : A positive integer that identifies a USB device vendor.
            The [USB Implementors Forum](https://www.usb.org/) assigns IDs to specific vendors.
        - `usbProductId` *[optional]*
          - : A positive integer that identifies a USB device.
            Each vendor assigns IDs to its products.
    - `allowedBluetoothServiceClassIds` *[optional]*
      - : A list of positive integers and/or strings representing Bluetooth service class IDs.
        Bluetooth ports with custom service class IDs are excluded from the list of ports presented to the user unless the service class ID is included in this list.
        This is true whether you filter the list or not.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an instance of [SerialPort](Web-API-SerialPort--8ef5cd31c6.md).

### Exceptions

- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The returned `Promise` rejects with this error in either of the following situations:
    - A [serial](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/serial) [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) blocks the use of this feature.
    - A user permission prompt was denied.
- `NotFoundError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The returned `Promise` rejects with this exception if the user does not select a port when prompted.

## Description

When the user first visits a site it will not have permission to access any serial devices.
A site must first call `requestPort()` to prompt the user to select which device the site should be allowed to control.

This method must be called via [transient activation](../glossary/Glossary-Transient_activation--246fe34a03.md).
The user has to interact with the page or a UI element in order for this feature to work.

Access to the site might also be blocked by the [serial](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/serial) [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md).
If blocked, the user won't be prompted for access to devices.

## Examples

### Allow the user to select any device

This example prompts the user to select a device via `requestPort()` when a `<button>` is pressed.
It does not include a filter, which means that the selection list will include all available devices:

```html
<button id="connect">Connect</button>
```

```js
const connectBtn = document.getElementById("connect");
connectBtn.addEventListener("click", async () => {
  try {
    const port = await navigator.serial.requestPort();
    // Connect to port or add it to the list of available ports
  } catch (e) {
    // The user didn't select a device
  }
});
```

### Allow the user to select a specific vendor's device

In this case, a filter is passed to `requestPort()` with a USB vendor ID to limit the set of devices shown to the user to only USB devices built by a particular manufacturer.

```js
connectBtn.addEventListener("click", async () => {
  const usbVendorId = 0xabcd;
  try {
    const port = await navigator.serial.requestPort({
      filters: [{ usbVendorId }],
    });
    // Connect to port or add it to the list of available ports
  } catch (e) {
    // The user didn't select a device
  }
});
```

### Allow the user to select custom RFCOMM-based services

Although most devices expose SPP-based communication through the standardized Bluetooth Classic Serial Port Profile, some use custom radio frequency communication (RFCOMM) based services. These devices have a Service Class ID that is not in the standard Bluetooth UUID range.

You need to pass the `allowedBluetoothServiceClassIds` list to `requestPort()` to access these custom RFCOMM-based services:

```js
const myBluetoothServiceUuid = "01234567-89ab-cdef-0123-456789abcdef";

// Prompt user to select any serial port
// Access to the custom Bluetooth RFCOMM service above will be allowed
const port = await navigator.serial.requestPort({
  allowedBluetoothServiceClassIds: [myBluetoothServiceUuid],
});
```

You can also use the `bluetoothServiceClassId` filter key when calling `requestPort()` to prompt the user with a list of filtered Bluetooth serial ports identified by Service Class IDs:

```js
const myBluetoothServiceUuid = "01234567-89ab-cdef-0123-456789abcdef";

// Prompt the user to select Bluetooth serial ports with
// the custom Bluetooth RFCOMM service above.
const port = await navigator.serial.requestPort({
  allowedBluetoothServiceClassIds: [myBluetoothServiceUuid],
  filters: [{ bluetoothServiceClassId: myBluetoothServiceUuid }],
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Serial/requestPort)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Serial/requestPort)

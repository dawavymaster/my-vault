---
title: 'MDN — HID: requestDevice() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HID/requestDevice
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 331cc4b47e7908e45bbf59f4369899dc2273b9a3a4e3626faf12458c55a35ef4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 336
upstream_status:
- experimental
---

# MDN — HID: requestDevice() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [HIDDevice](Web-API-HIDDevice--2bc0ddad4c.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [User activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HID/requestDevice) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/hid/requestdevice/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/hid/requestdevice/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HID.requestDevice`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/HID/requestDevice)

The **`requestDevice()`** method of the [HID](https://developer.mozilla.org/en-US/docs/Web/API/HID) interface requests access to a HID device.

The user agent will present a permission dialog including a list of connected devices, and ask the user to select and grant permission to one of these devices.

## Syntax

```js-nolint
requestDevice(options)
```

### Parameters

- `options`
  - : An object containing an array of filter objects for possible devices to pair with. Each filter object can have the following properties:
    - `vendorId` *[optional]*
      - : An integer representing the vendorId of the requested HID device
    - `productId` *[optional]*
      - : An integer representing the productId of the requested HID device.
    - `usagePage` *[optional]*
      - : An integer representing the usage page component of the HID usage of the requested device. The usage for a top level collection is used to identify the device type.

        Standard HID usage values can be found in the [HID Usage Tables](https://usb.org/document-library/hid-usage-tables-17) document

    - `usage` *[optional]*
      - : An integer representing the usage ID component of the HID usage of the requested device.

> [!NOTE]
> The device filters are used to narrow the list of devices presented to the user. If no filters are present, all connected devices are shown. When one or more filters are included, a device is included if any filter matches. To match a filter, all of the rules included in that filter must match.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an array of connected [HIDDevice](Web-API-HIDDevice--2bc0ddad4c.md) objects that match the filters passed in.

### Exceptions

- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the page does not allow access to the HID feature.

## Security

[Transient user activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md) is required. The user has to interact with the page or a UI element in order for this feature to work.

## Examples

### Matching a device with all four filter rules

In the following example a HID device is requested that has a vendor ID of `0xABCD`, product ID of `0x1234`, usage page `0x0C` and usage ID `0x01`. Only devices that match all of these rules will be shown.

```js
let requestButton = document.getElementById("request-hid-device");
requestButton.addEventListener("click", async () => {
  let device;
  try {
    const devices = await navigator.hid.requestDevice({
      filters: [
        {
          vendorId: 0xabcd,
          productId: 0x1234,
          usagePage: 0x0c,
          usage: 0x01,
        },
      ],
    });
    device = devices[0];
  } catch (error) {
    console.log("An error occurred.");
  }

  if (!device) {
    console.log("No device was selected.");
  } else {
    console.log(`HID: ${device.productName}`);
  }
});
```

### An example with two filters

This next example includes two filters. Devices will be shown if they match either of these filters.

```js
// Filter on devices with the Nintendo Switch Joy-Con USB Vendor/Product IDs.
const filters = [
  {
    vendorId: 0x057e, // Nintendo Co., Ltd
    productId: 0x2006, // Joy-Con Left
  },
  {
    vendorId: 0x057e, // Nintendo Co., Ltd
    productId: 0x2007, // Joy-Con Right
  },
];

// Prompt user to select a Joy-Con device.
const [device] = await navigator.hid.requestDevice({ filters });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HID/requestDevice)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HID/requestDevice)

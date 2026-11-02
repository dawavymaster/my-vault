---
title: MDN — HIDDevice
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HIDDevice
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3a720002069bb7d3a36ae318253829b7c8b370ef46c97709bc099312db6e60be
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 291
upstream_status:
- experimental
---

# MDN — HIDDevice

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [HIDDevice: collections property](Web-API-HIDDevice-collections--fd3b749e10.md) · [WebHID API](Web-API-WebHID_API--dea2b0d770.md) · [Boolean](../web-javascript/Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) · [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HIDDevice) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/hiddevice/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/hiddevice/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HIDDevice`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/HIDDevice)*[worker availability: see upstream page]*

The **`HIDDevice`** interface of the [WebHID API](Web-API-WebHID_API--dea2b0d770.md) represents a HID Device. It provides properties for accessing information about the device, methods for opening and closing the connection, and the sending and receiving of reports.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HIDDevice)

## Instance properties

This interface also inherits properties from [EventTarget](Web-API-EventTarget--2559768534.md).

- [HIDDevice.opened](https://developer.mozilla.org/en-US/docs/Web/API/HIDDevice/opened) *[read-only]* *[experimental]*
  - : Returns a [Boolean](../web-javascript/Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md), true if the device has an open connection.
- [HIDDevice.vendorId](https://developer.mozilla.org/en-US/docs/Web/API/HIDDevice/vendorId) *[read-only]* *[experimental]*
  - : Returns the vendorId of the HID device.
- [HIDDevice.productId](https://developer.mozilla.org/en-US/docs/Web/API/HIDDevice/productId) *[read-only]* *[experimental]*
  - : Returns the productId of the HID device.
- [HIDDevice.productName](https://developer.mozilla.org/en-US/docs/Web/API/HIDDevice/productName) *[read-only]* *[experimental]*
  - : Returns a string containing the product name of the HID device.
- [HIDDevice.collections](Web-API-HIDDevice-collections--fd3b749e10.md) *[read-only]* *[experimental]*
  - : Returns an array of report formats for the HID device.

### Events

- [inputreport](https://developer.mozilla.org/en-US/docs/Web/API/HIDDevice/inputreport_event) *[experimental]*
  - : Fires when a report is sent from the device.

## Instance methods

This interface also inherits methods from [EventTarget](Web-API-EventTarget--2559768534.md).

- [HIDDevice.open()](https://developer.mozilla.org/en-US/docs/Web/API/HIDDevice/open) *[experimental]*
  - : Opens a connection to this HID device, and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves once the connection has been successful.
- [HIDDevice.close()](https://developer.mozilla.org/en-US/docs/Web/API/HIDDevice/close) *[experimental]*
  - : Closes the connection to this HID device, and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves once the connection has been closed.
- [HIDDevice.forget()](https://developer.mozilla.org/en-US/docs/Web/API/HIDDevice/forget) *[experimental]*
  - : Closes the connection to this HID device and resets access permission, and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves once the permission was reset.
- [HIDDevice.sendReport()](https://developer.mozilla.org/en-US/docs/Web/API/HIDDevice/sendReport) *[experimental]*
  - : Sends an output report to this HID Device, and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves once the report has been sent.
- [HIDDevice.sendFeatureReport()](https://developer.mozilla.org/en-US/docs/Web/API/HIDDevice/sendFeatureReport) *[experimental]*
  - : Sends a feature report to this HID device, and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves once the report has been sent.
- [HIDDevice.receiveFeatureReport()](https://developer.mozilla.org/en-US/docs/Web/API/HIDDevice/receiveFeatureReport) *[experimental]*
  - : Receives a feature report from this HID device in the form of a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves with a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md). This allows typed access to the contents of this message.

## Examples

The following example demonstrates listening for an `inputreport` event that will allow the application to detect which button is pressed on a Joy-Con Right device.

```js
device.addEventListener("inputreport", (event) => {
  const { data, device, reportId } = event;

  // Handle only the Joy-Con Right device and a specific report ID.
  if (device.productId !== 0x2007 && reportId !== 0x3f) return;

  const value = data.getUint8(0);
  if (value === 0) return;

  const someButtons = { 1: "A", 2: "X", 4: "B", 8: "Y" };
  console.log(`User pressed button ${someButtons[value]}.`);
});
```

In the following example `sendFeatureReport` is used to make a device blink.

```js
const reportId = 1;
for (let i = 0; i < 10; i++) {
  // Turn off
  await device.sendFeatureReport(reportId, Uint32Array.from([0, 0]));
  await new Promise((resolve) => setTimeout(resolve, 100));
  // Turn on
  await device.sendFeatureReport(reportId, Uint32Array.from([512, 0]));
  await new Promise((resolve) => setTimeout(resolve, 100));
}
```

You can see more examples, and live demos in the article [Connecting to uncommon HID devices](https://developer.chrome.com/docs/capabilities/hid).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HIDDevice)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HIDDevice)

---
title: MDN — WebHID API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebHID_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 935638738e96264570db82a97adf6e7c3e6e1075782fe22c28a1d671594d1c47
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 188
upstream_status:
- experimental
---

# MDN — WebHID API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HID: requestDevice() method](Web-API-HID-requestDevice--535ed629a9.md) · [HIDDevice](Web-API-HIDDevice--2bc0ddad4c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebHID_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webhid_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webhid_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.HID`

## Reference text

[MDN DefaultAPISidebar — WebHID API](https://developer.mozilla.org/en-US/docs/Web/API/WebHID_API)[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/WebHID_API)*[worker availability: see upstream page]*

A Human Interface Device (HID) is a type of device that takes input from or provides output to humans. It also refers to the HID protocol, a standard for bi-directional communication between a host and a device that is designed to simplify the installation procedure. The HID protocol was originally developed for USB devices but has since been implemented over many other protocols, including Bluetooth.

## Interfaces

- [HID](https://developer.mozilla.org/en-US/docs/Web/API/HID)
  - : Provides methods for connecting to HID devices, listing attached HID devices and event handlers for connected HID devices.
- [HIDDevice](Web-API-HIDDevice--2bc0ddad4c.md)
  - : Represents an HID device. It's possible for a single physical device to be represented by multiple `HIDDevice` objects.
- [HIDInputReportEvent](https://developer.mozilla.org/en-US/docs/Web/API/HIDInputReportEvent)
  - : Passed to the `HIDDevice` [inputreport](https://developer.mozilla.org/en-US/docs/Web/API/HIDDevice/inputreport_event) event when an input report is received from any associated HID device.
- [HIDConnectionEvent](https://developer.mozilla.org/en-US/docs/Web/API/HIDConnectionEvent)
  - : Passed to `HID` [connect](https://developer.mozilla.org/en-US/docs/Web/API/HID/connect_event) and [disconnect](https://developer.mozilla.org/en-US/docs/Web/API/HID/disconnect_event) events when a device is connected or disconnected.

## Examples

You can connect to a device with the [requestDevice()](Web-API-HID-requestDevice--535ed629a9.md) method. In this case, we select from all the available devices.

```js
const device = await navigator.hid.requestDevice({ filters: [] });
// A popup titled `... wants to connect to a HID Device` with `Cancel` and `Connect` buttons will show up with a device list to select from.
// Select one and click on `Connect` button. Then the device will be an array with the selected device in it.
```

We can retrieve all the devices the website has been granted access to previously and log the device names to the console.

```js
let devices = await navigator.hid.getDevices();
devices.forEach((device) => {
  console.log(`HID: ${device.productName}`);
});
```

We can register event listeners for disconnection of any HID devices.

```js
navigator.hid.addEventListener("disconnect", (event) => {
  console.log(`HID disconnected: ${event.device.productName}`);
  console.dir(event);
});
// For example, when my connected keyboard gets disconnected, the log in the console will show:
// HID disconnected: USB Keyboard
// {
//    bubbles: false
//    cancelBubble: false
//    cancelable: false
//    composed: false
//    currentTarget: HID {onconnect: null, ondisconnect: null}
//    defaultPrevented: false
//    device: HIDDevice {oninputreport: null, opened: false, vendorId: 6700, productId: 11555, productName: "USB Keyboard", …}
//    eventPhase: 0
//    isTrusted: true
//    path: []
//    returnValue: true
//    srcElement: HID {onconnect: null, ondisconnect: null}
//    target: HID {onconnect: null, ondisconnect: null}
//    timeStamp: 18176.600000023842
//    type: "disconnect"
// }

// The event above is an instance of the HIDConnectionEvent interface.
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebHID_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebHID_API)

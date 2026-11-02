---
title: MDN — WebUSB API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebUSB_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c862ceb2c0bea23e351573606e6e068859bcfee79be520ead2b77dfb450a3b59
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 545
upstream_status:
- experimental
---

# MDN — WebUSB API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [USB: requestDevice() method](Web-API-USB-requestDevice--cc962cd475.md) · [USBAlternateInterface](Web-API-USBAlternateInterface--11f764a0dc.md) · [USBDevice](Web-API-USBDevice--e02596ef3a.md) · [USBEndpoint](Web-API-USBEndpoint--aa51610999.md) · [USBInterface](Web-API-USBInterface--f8bd1a6b8c.md) · [WebHID API](Web-API-WebHID_API--dea2b0d770.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebUSB_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webusb_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webusb_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.USB`
- spec-urls: `https://wicg.github.io/webusb/`

## Reference text

[MDN DefaultAPISidebar — WebUSB API](https://developer.mozilla.org/en-US/docs/Web/API/WebUSB_API)[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/WebUSB_API)*[secure context required]**[worker availability: see upstream page]*

The **WebUSB API** provides a way to expose non-standard Universal Serial Bus (USB) compatible devices services to the web, to make USB safer and easier to use.

## Concepts and Usage

USB is the de-facto standard for wired peripherals. The USB devices that you connect to your computer are typically grouped into a number of device classes—such as keyboards, mice, video devices, and so on. These are supported using the operating system's class driver. Many of these are also web accessible via the [WebHID API](Web-API-WebHID_API--dea2b0d770.md).

In addition to these standardized devices, there are a large number of devices that don't fit into any class. These need custom drivers, and are inaccessible from the web due to the native code required to take advantage of them. Installing one of these devices often involves searching on a manufacturer's website for drivers and, should you wish to use the device on another computer, repeating the process again.

WebUSB provides a way for these non-standardized USB device services to be exposed to the web. This means that hardware manufacturers will be able to provide a way for their device to be accessed from the web, without having to provide their own API.

When connecting a new WebUSB-compatible device, the browser displays a notification providing a link to the manufacturer's website. On arriving at the site the browser prompts for permission to connect to the device, then the device is ready for use. No drivers need be downloaded and installed.

## Interfaces

- [USB](https://developer.mozilla.org/en-US/docs/Web/API/USB)
  - : Provides attributes and methods for finding and connecting USB devices from a web page.
- [USBConnectionEvent](https://developer.mozilla.org/en-US/docs/Web/API/USBConnectionEvent)
  - : The event type passed to `USB` [connect](https://developer.mozilla.org/en-US/docs/Web/API/USB/connect_event) or [disconnect](https://developer.mozilla.org/en-US/docs/Web/API/USB/disconnect_event) events when the user agent detects a new USB device has been connected to, or disconnected from the host.
- [USBDevice](Web-API-USBDevice--e02596ef3a.md)
  - : Provides access to metadata about a paired USB device and methods for controlling it.
- [USBInTransferResult](https://developer.mozilla.org/en-US/docs/Web/API/USBInTransferResult)
  - : Represents the result from requesting a transfer of data from the USB device to the USB host.
- [USBOutTransferResult](https://developer.mozilla.org/en-US/docs/Web/API/USBOutTransferResult)
  - : Represents the result from requesting a transfer of data from the USB host to the USB device.
- [USBIsochronousInTransferPacket](https://developer.mozilla.org/en-US/docs/Web/API/USBIsochronousInTransferPacket)
  - : Represents the status of an individual packet from a request to transfer data from the USB device to the USB host over an isochronous endpoint.
- [USBIsochronousInTransferResult](https://developer.mozilla.org/en-US/docs/Web/API/USBIsochronousInTransferResult)
  - : Represents the result from requesting a transfer of data from the USB device to the USB host.
- [USBIsochronousOutTransferPacket](https://developer.mozilla.org/en-US/docs/Web/API/USBIsochronousOutTransferPacket)
  - : Represents the status of an individual packet from a request to transfer data from the USB host to the USB device over an isochronous endpoint.
- [USBIsochronousOutTransferResult](https://developer.mozilla.org/en-US/docs/Web/API/USBIsochronousOutTransferResult)
  - : Represents the result from requesting a transfer of data from the USB host to the USB device.
- [USBConfiguration](https://developer.mozilla.org/en-US/docs/Web/API/USBConfiguration)
  - : Provides information about a particular configuration of a USB device and the interfaces that it supports.
- [USBInterface](Web-API-USBInterface--f8bd1a6b8c.md)
  - : Provides information about an interface provided by the USB device.
- [USBAlternateInterface](Web-API-USBAlternateInterface--11f764a0dc.md)
  - : Provides information about a particular configuration of an interface provided by the USB device.
- [USBEndPoint](Web-API-USBEndpoint--aa51610999.md)
  - : Provides information about an endpoint provided by the USB device.

## Examples

### Accessing a connected device

The following example demonstrates how to access a connected Arduino device using [USB.requestDevice()](Web-API-USB-requestDevice--cc962cd475.md), which has a vendorId of `0x2341`.

```js
navigator.usb
  .requestDevice({ filters: [{ vendorId: 0x2341 }] })
  .then((device) => {
    console.log(device.productName); // "Arduino Micro"
    console.log(device.manufacturerName); // "Arduino LLC"
  })
  .catch((error) => {
    console.error(error);
  });
```

### Finding all connected devices

You can find all connected devices with [USB.getDevices()](https://developer.mozilla.org/en-US/docs/Web/API/USB/getDevices). In the following example, with the Arduino device connected, product and manufacturer name are printed to the console.

```js
navigator.usb.getDevices().then((devices) => {
  devices.forEach((device) => {
    console.log(device.productName); // "Arduino Micro"
    console.log(device.manufacturerName); // "Arduino LLC"
  });
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebUSB_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebUSB_API)

## See also

- [Access USB Devices on the Web](https://developer.chrome.com/docs/capabilities/usb)

---
title: MDN — USBEndpoint
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/USBEndpoint
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5e6859e611e36c0ef2bb42399ed97e3af8bf71bc422a23d7e29193a677241ca9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 330
upstream_status:
- experimental
---

# MDN — USBEndpoint

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [USBAlternateInterface](Web-API-USBAlternateInterface--11f764a0dc.md) · [WebUSB API](Web-API-WebUSB_API--430c33e656.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/USBEndpoint) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/usbendpoint/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/usbendpoint/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.USBEndpoint`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/USBEndpoint)*[secure context required]**[worker availability: see upstream page]*

The `USBEndpoint` interface of the [WebUSB API](Web-API-WebUSB_API--430c33e656.md) provides information about an endpoint provided by the USB device. An endpoint represents a unidirectional data stream into or out of a device.

## Constructor

- [USBEndpoint()](https://developer.mozilla.org/en-US/docs/Web/API/USBEndpoint/USBEndpoint) *[experimental]*
  - : Creates a new `USBEndpoint` object which will be populated with information about the endpoint on the provided [USBAlternateInterface](Web-API-USBAlternateInterface--11f764a0dc.md) with the given endpoint number and transfer direction.

## Instance properties

- [USBEndpoint.endpointNumber](https://developer.mozilla.org/en-US/docs/Web/API/USBEndpoint/endpointNumber) *[read-only]* *[experimental]*
  - : Returns this endpoint's "endpoint number" which is a value from 1 to 15 extracted from the `bEndpointAddress` field of the endpoint descriptor defining this endpoint. This value is used to identify the endpoint when calling methods on `USBDevice`.
- [USBEndpoint.direction](https://developer.mozilla.org/en-US/docs/Web/API/USBEndpoint/direction) *[read-only]* *[experimental]*
  - : Returns the direction in which this endpoint transfers data, one of:
    - `"in"` - Data is transferred from device to host.
    - `"out"` - Data is transferred from host to device.

- [USBEndpoint.type](https://developer.mozilla.org/en-US/docs/Web/API/USBEndpoint/type) *[read-only]* *[experimental]*
  - : Returns the type of this endpoint, one of:
    - `"bulk"` - Provides reliable data transfer for large payloads. Data sent through a bulk endpoint is guaranteed to be delivered or generate an error but may be preempted by other data traffic.
    - `"interrupt"` - Provides reliable data transfer for small payloads. Data sent through an interrupt endpoint is guaranteed to be delivered or generate an error and is also given dedicated bus time for transmission.
    - `"isochronous"` - Provides unreliable data transfer for payloads that must be delivered periodically. They are given dedicated bus time but if a deadline is missed the data is dropped.

- [USBEndpoint.packetSize](https://developer.mozilla.org/en-US/docs/Web/API/USBEndpoint/packetSize) *[read-only]* *[experimental]*
  - : Returns the size of the packets that data sent through this endpoint will be divided into.

## Examples

While sometimes the developer knows ahead of time the exact layout of a device's endpoints there are cases where this must be discovered at runtime. For example, a USB serial device must provide bulk input and output endpoints but their endpoint numbers will depend on what other interfaces the device provides.

This code identifies the correct endpoints by searching for the interface implementing the USB CDC interface class and then identifying the candidate endpoints based on their type and direction.

```js
let inEndpoint = undefined;
let outEndpoint = undefined;

for (const { alternates } of device.configuration.interfaces) {
  // Only support devices with out multiple alternate interfaces.
  const alternate = alternates[0];

  // Identify the interface implementing the USB CDC class.
  const USB_CDC_CLASS = 10;
  if (alternate.interfaceClass !== USB_CDC_CLASS) {
    continue;
  }

  for (const endpoint of alternate.endpoints) {
    // Identify the bulk transfer endpoints.
    if (endpoint.type !== "bulk") {
      continue;
    }

    if (endpoint.direction === "in") {
      inEndpoint = endpoint.endpointNumber;
    } else if (endpoint.direction === "out") {
      outEndpoint = endpoint.endpointNumber;
    }
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/USBEndpoint)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/USBEndpoint)

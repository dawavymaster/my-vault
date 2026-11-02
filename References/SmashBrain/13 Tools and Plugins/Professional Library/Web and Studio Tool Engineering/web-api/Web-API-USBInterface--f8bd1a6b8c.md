---
title: MDN — USBInterface
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/USBInterface
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e60268f59d7e6ac05ea69f7f58dcd74f1d33aaa2bdf75e646eb265076c0b99d1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 166
upstream_status:
- experimental
---

# MDN — USBInterface

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebUSB API](Web-API-WebUSB_API--430c33e656.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/USBInterface) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/usbinterface/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/usbinterface/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.USBInterface`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/USBInterface)*[secure context required]**[worker availability: see upstream page]*

The `USBInterface` interface of the [WebUSB API](Web-API-WebUSB_API--430c33e656.md) provides information about an interface provided by the USB device. An interface represents a feature of the device which implements a particular protocol and may contain endpoints for bidirectional communication.

## Constructor

- [USBInterface()](https://developer.mozilla.org/en-US/docs/Web/API/USBInterface/USBInterface) *[experimental]*
  - : Creates a new `USBInterface` object which will be populated with information about the interface on the provided `USBConfiguration` with the given interface number.

## Instance properties

- [USBInterface.interfaceNumber](https://developer.mozilla.org/en-US/docs/Web/API/USBInterface/interfaceNumber) *[read-only]* *[experimental]*
  - : Returns the interface number of this interface. This is equal to the `bInterfaceNumber` field of the interface descriptor defining this interface.
- [USBInterface.alternate](https://developer.mozilla.org/en-US/docs/Web/API/USBInterface/alternate) *[read-only]* *[experimental]*
  - : Returns the currently selected alternative configuration of this interface. By default this is the `USBAlternateInterface` from `alternates` with `alternateSetting` equal to `0`. It can be changed by calling `USBDevice.selectAlternateInterface()` with any other value found in `alternates`.
- [USBInterface.alternates](https://developer.mozilla.org/en-US/docs/Web/API/USBInterface/alternates) *[read-only]* *[experimental]*
  - : Returns an array containing instances of the `USBAlternateInterface` interface describing each of the alternative configurations possible for this interface.
- [USBInterface.claimed](https://developer.mozilla.org/en-US/docs/Web/API/USBInterface/claimed) *[read-only]* *[experimental]*
  - : Returns whether or not this interface has been claimed by the current page by calling `USBDevice.claimInterface()`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/USBInterface)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/USBInterface)

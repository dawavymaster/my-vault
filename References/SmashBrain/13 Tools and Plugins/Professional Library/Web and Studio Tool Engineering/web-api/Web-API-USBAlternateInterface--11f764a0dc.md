---
title: MDN — USBAlternateInterface
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/USBAlternateInterface
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 218fb6a10bdb11c9aa62163cffdd02e93ee3919cf195c12b4b5f6037c46fa8bb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 263
upstream_status:
- experimental
---

# MDN — USBAlternateInterface

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebUSB API](Web-API-WebUSB_API--430c33e656.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/USBAlternateInterface) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/usbalternateinterface/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/usbalternateinterface/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.USBAlternateInterface`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/USBAlternateInterface)*[secure context required]**[worker availability: see upstream page]*

The `USBAlternateInterface` interface of the [WebUSB API](Web-API-WebUSB_API--430c33e656.md) provides information about a particular configuration of an interface provided by the USB device. An interface includes one or more alternate settings which can configure a set of endpoints based on the operating mode of the device.

## Constructor

- [USBAlternateInterface()](https://developer.mozilla.org/en-US/docs/Web/API/USBAlternateInterface/USBAlternateInterface) *[experimental]*
  - : Creates a new `USBAlternateInterface` object which will be populated with information about the alternate interface of the provided `USBInterface` with the given alternate setting number.

## Instance properties

- [USBAlternateInterface.alternateSetting](https://developer.mozilla.org/en-US/docs/Web/API/USBAlternateInterface/alternateSetting) *[read-only]* *[experimental]*
  - : Returns the alternate setting number of this interface. This is equal to the `bAlternateSetting` field of the interface descriptor defining this interface.
- [USBAlternateInterface.interfaceClass](https://developer.mozilla.org/en-US/docs/Web/API/USBAlternateInterface/interfaceClass) *[read-only]* *[experimental]*
  - : Returns the class of this interface. This is equal to the `bInterfaceClass` field of the interface descriptor defining this interface. [Standardized values](https://www.usb.org/defined-class-codes) for this field are defined by the USB Implementers Forum. A value of `0xFF` indicates a vendor-defined interface.
- [USBAlternateInterface.interfaceSubclass](https://developer.mozilla.org/en-US/docs/Web/API/USBAlternateInterface/interfaceSubclass) *[read-only]* *[experimental]*
  - : Returns the subclass of this interface. This is equal to the `bInterfaceSubClass` field of the interface descriptor defining this interface. The meaning of this value depends on the `interfaceClass` field.
- [USBAlternateInterface.interfaceProtocol](https://developer.mozilla.org/en-US/docs/Web/API/USBAlternateInterface/interfaceProtocol) *[read-only]* *[experimental]*
  - : Returns the protocol supported by this interface. This is equal to the `bInterfaceProtocol` field of the interface descriptor defining this interface. The meaning of this value depends on the `interfaceClass` and `interfaceSubclass` fields.
- [USBAlternateInterface.interfaceName](https://developer.mozilla.org/en-US/docs/Web/API/USBAlternateInterface/interfaceName) *[read-only]* *[experimental]*
  - : Returns the name of the interface, if one is provided by the device. This is the value of the string descriptor with the index specified by the `iInterface` field of the interface descriptor defining this interface.
- [USBAlternateInterface.endpoints](https://developer.mozilla.org/en-US/docs/Web/API/USBAlternateInterface/endpoints) *[read-only]* *[experimental]*
  - : Returns an array containing instances of the `USBEndpoint` interface describing each of the endpoints that are part of this interface.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/USBAlternateInterface)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/USBAlternateInterface)

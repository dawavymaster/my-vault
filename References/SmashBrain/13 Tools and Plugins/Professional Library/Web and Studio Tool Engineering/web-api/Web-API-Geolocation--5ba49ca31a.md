---
title: MDN — Geolocation
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Geolocation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 234bbc7def4496bfe44054972df4253edd9c26fca85fe25ab52e245db1c6c023
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 170
---

# MDN — Geolocation

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Geolocation: getCurrentPosition() method](Web-API-Geolocation-getCurrentPosition--47edbb1983.md) · [Geolocation: watchPosition() method](Web-API-Geolocation-watchPosition--63c89573e8.md) · [Using the Geolocation API](Web-API-Geolocation_API-Using_the_Geolocation_API--8dacc178b6.md) · [Navigator](Web-API-Navigator--b2cd0cceb8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Geolocation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/geolocation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/geolocation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Geolocation`

## Reference text

*[secure context required]*

The **`Geolocation`** interface represents an object able to obtain the position of the device programmatically. It gives Web content access to the location of the device. This allows a website or app to offer customized results based on the user's location.

An object with this interface is obtained using the [navigator.geolocation](https://developer.mozilla.org/en-US/docs/Web/API/navigator/geolocation) property implemented by the [Navigator](Web-API-Navigator--b2cd0cceb8.md) object.

> [!NOTE]
> For security reasons, when a web page tries to access location information, the user is notified and asked to grant permission. Be aware that each browser has its own policies and methods for requesting this permission.

## Instance properties

_The `Geolocation` interface neither implements, nor inherits any property._

## Instance methods

_The `Geolocation` interface doesn't inherit any method._

- [Geolocation.getCurrentPosition()](Web-API-Geolocation-getCurrentPosition--47edbb1983.md)
  - : Determines the device's current location and gives back a [GeolocationPosition](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationPosition) object with the data.
- [Geolocation.watchPosition()](Web-API-Geolocation-watchPosition--63c89573e8.md)
  - : Returns a `long` value representing the newly established callback function to be invoked whenever the device location changes.
- [Geolocation.clearWatch()](https://developer.mozilla.org/en-US/docs/Web/API/Geolocation/clearWatch)
  - : Removes the particular handler previously installed using `watchPosition()`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Geolocation)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Geolocation)

## See also

- [Using geolocation](Web-API-Geolocation_API-Using_the_Geolocation_API--8dacc178b6.md)

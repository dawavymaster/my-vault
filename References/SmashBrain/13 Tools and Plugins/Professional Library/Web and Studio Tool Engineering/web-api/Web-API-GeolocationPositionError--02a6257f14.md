---
title: MDN — GeolocationPositionError
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GeolocationPositionError
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 77138369a60c9424a600dd64a5e6bb5d0694657e2472839ad669e9c6c7b39b45
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 173
---

# MDN — GeolocationPositionError

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Geolocation](Web-API-Geolocation--5ba49ca31a.md) · [Using the Geolocation API](Web-API-Geolocation_API-Using_the_Geolocation_API--8dacc178b6.md) · [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationPositionError) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/geolocationpositionerror/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/geolocationpositionerror/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.GeolocationPositionError`

## Reference text

*[secure context required]*

The **`GeolocationPositionError`** interface represents the reason of an error occurring when using the geolocating device.

## Instance properties

_The `GeolocationPositionError` interface doesn't inherit any property._

- [GeolocationPositionError.code](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationPositionError/code) *[read-only]*
  - : Returns an `unsigned short` representing the error code. The following values are possible:

    | Value | Associated constant    | Description                                                                                                                                                                                                               |
    | ----- | ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `1`   | `PERMISSION_DENIED`    | The acquisition of the geolocation information failed because the page didn't have the necessary permissions, for example because it is blocked by a [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) |
    | `2`   | `POSITION_UNAVAILABLE` | The acquisition of the geolocation failed because at least one internal source of position returned an internal error.                                                                                                    |
    | `3`   | `TIMEOUT`              | The time allowed to acquire the geolocation was reached before the information was obtained.                                                                                                                              |

- [GeolocationPositionError.message](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationPositionError/message) *[read-only]*
  - : Returns a human-readable string describing the details of the error. Specifications note that this is primarily intended for debugging use and not to be shown directly in a user interface.

## Instance methods

_The `GeolocationPositionError` interface neither implements nor inherits any method._

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationPositionError)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationPositionError)

## See also

- [Using the Geolocation API](Web-API-Geolocation_API-Using_the_Geolocation_API--8dacc178b6.md)
- [Geolocation](Web-API-Geolocation--5ba49ca31a.md)

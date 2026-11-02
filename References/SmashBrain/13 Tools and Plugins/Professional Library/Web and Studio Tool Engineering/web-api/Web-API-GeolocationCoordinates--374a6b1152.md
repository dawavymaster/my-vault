---
title: MDN — GeolocationCoordinates
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GeolocationCoordinates
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4cda26875685c4e85604ae8803b287a2d2559833f8dc405506310a8662b3dd07
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 262
---

# MDN — GeolocationCoordinates

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Geolocation](Web-API-Geolocation--5ba49ca31a.md) · [GeolocationCoordinates: longitude property](Web-API-GeolocationCoordinates-longitude--262d6af15e.md) · [Using the Geolocation API](Web-API-Geolocation_API-Using_the_Geolocation_API--8dacc178b6.md) · [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationCoordinates) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/geolocationcoordinates/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/geolocationcoordinates/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.GeolocationCoordinates`

## Reference text

*[secure context required]*

The **`GeolocationCoordinates`** interface represents the position and altitude of the device on Earth, as well as the accuracy with which these properties are calculated.
The geographic position information is provided in terms of World Geodetic System coordinates (WGS84).

## Instance properties

_The `GeolocationCoordinates` interface doesn't inherit any properties._

- [GeolocationCoordinates.latitude](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationCoordinates/latitude) *[read-only]*
  - : Returns a `double` representing the position's latitude in decimal degrees.
- [GeolocationCoordinates.longitude](Web-API-GeolocationCoordinates-longitude--262d6af15e.md) *[read-only]*
  - : Returns a `double` representing the position's longitude in decimal degrees.
- [GeolocationCoordinates.altitude](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationCoordinates/altitude) *[read-only]*
  - : Returns a `double` representing the position's altitude in meters, relative to nominal sea level. This value can be `null` if the implementation cannot provide the data.
- [GeolocationCoordinates.accuracy](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationCoordinates/accuracy) *[read-only]*
  - : Returns a `double` representing the accuracy of the `latitude` and `longitude` properties, expressed in meters.
- [GeolocationCoordinates.altitudeAccuracy](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationCoordinates/altitudeAccuracy) *[read-only]*
  - : Returns a `double` representing the accuracy of the `altitude` expressed in meters. This value can be `null` if the implementation cannot provide the data.
- [GeolocationCoordinates.heading](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationCoordinates/heading) *[read-only]*
  - : Returns a `double` representing the direction towards which the device is facing. This value, specified in degrees, indicates how far off from heading true north the device is. `0` degrees represents true north, and the direction is determined clockwise (which means that east is `90` degrees and west is `270` degrees). If `speed` is `0` or the device is unable to provide `heading` information, `heading` is `null`.
- [GeolocationCoordinates.speed](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationCoordinates/speed) *[read-only]*
  - : Returns a `double` representing the velocity of the device in meters per second. This value can be `null`.

## Instance methods

_The `GeolocationCoordinates` interface doesn't inherit any methods._

- [GeolocationCoordinates.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationCoordinates/toJSON)
  - : Returns a JSON-serializable plain object representing the `GeolocationCoordinates` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationCoordinates)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationCoordinates)

## See also

- [Using the Geolocation API](Web-API-Geolocation_API-Using_the_Geolocation_API--8dacc178b6.md)
- [Geolocation](Web-API-Geolocation--5ba49ca31a.md)

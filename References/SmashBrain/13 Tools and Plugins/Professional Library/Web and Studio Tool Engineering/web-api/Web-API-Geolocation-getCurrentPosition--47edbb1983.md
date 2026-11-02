---
title: 'MDN — Geolocation: getCurrentPosition() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Geolocation/getCurrentPosition
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 14dd91f99986291f7baca0c6278d40c48072e610cccb8c8c75ed77db504d055a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 329
---

# MDN — Geolocation: getCurrentPosition() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Geolocation](Web-API-Geolocation--5ba49ca31a.md) · [GeolocationPositionError](Web-API-GeolocationPositionError--02a6257f14.md) · [Using the Geolocation API](Web-API-Geolocation_API-Using_the_Geolocation_API--8dacc178b6.md) · [Permissions API](Web-API-Permissions_API--f6a5cf408a.md) · [Permissions-Policy: geolocation directive](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-geolocation--a05f6705c3.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Geolocation/getCurrentPosition) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/geolocation/getcurrentposition/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/geolocation/getcurrentposition/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Geolocation.getCurrentPosition`

## Reference text

*[secure context required]*

The **`getCurrentPosition()`** method of the [Geolocation](Web-API-Geolocation--5ba49ca31a.md) interface is used to get the current position of the device.

Note that in addition to requiring a secure context this feature may be blocked by the [`geolocation`](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-geolocation--a05f6705c3.md) `Permissions-Policy`, and also requires that explicit permission be granted by the user.
If required, the user will be prompted when this method is called.
The permission state can be queried using the `geolocation` user permission in the [Permissions API](Web-API-Permissions_API--f6a5cf408a.md).

## Syntax

```js-nolint
getCurrentPosition(success)
getCurrentPosition(success, error)
getCurrentPosition(success, error, options)
```

### Parameters

- `success`
  - : A callback function that takes a [GeolocationPosition](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationPosition) object as its
    sole input parameter.
- `error` *[optional]*
  - : An optional callback function that takes a [GeolocationPositionError](Web-API-GeolocationPositionError--02a6257f14.md)
    object as its sole input parameter.
- `options` *[optional]*
  - : An optional object including the following parameters:
    - `maximumAge` *[optional]*
      - : A positive `long` value indicating the maximum age in milliseconds of a possible cached position that is acceptable to return. If set to `0`, it means that the device cannot use a cached position and must attempt to retrieve the real current position. If set to [Infinity](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Infinity) the device must return a cached position regardless of its age. Default: `0`.
    - `timeout` *[optional]*
      - : A positive `long` value representing the maximum length of time (in milliseconds) the device is allowed to take in order to return a position. The default value is [Infinity](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Infinity), meaning that `getCurrentPosition()` won't return until the position is available.
    - `enableHighAccuracy` *[optional]*
      - : A boolean value that indicates the application would like to receive the best possible results. If `true` and if the device is able to provide a more accurate position, it will do so. Note that this can result in slower response times or increased power consumption (with a GPS chip on a mobile device for example). On the other hand, if `false`, the device can take the liberty to save resources by responding more quickly and/or using less power. Default: `false`.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

```js
const options = {
  enableHighAccuracy: true,
  timeout: 5000,
  maximumAge: 0,
};

function success(pos) {
  const crd = pos.coords;

  console.log("Your current position is:");
  console.log(`Latitude: ${crd.latitude}`);
  console.log(`Longitude: ${crd.longitude}`);
  console.log(`More or less ${crd.accuracy} meters.`);
}

function error(err) {
  console.warn(`ERROR(${err.code}): ${err.message}`);
}

navigator.geolocation.getCurrentPosition(success, error, options);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Geolocation/getCurrentPosition)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Geolocation/getCurrentPosition)

## See also

- [Using the Geolocation API](Web-API-Geolocation_API-Using_the_Geolocation_API--8dacc178b6.md)
- [Navigator.geolocation](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/geolocation)

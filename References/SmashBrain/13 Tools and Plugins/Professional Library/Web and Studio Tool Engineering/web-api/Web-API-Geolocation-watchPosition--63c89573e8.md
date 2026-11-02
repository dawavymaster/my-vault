---
title: 'MDN — Geolocation: watchPosition() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Geolocation/watchPosition
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 24f61c5cdc80c4b9d0f123e07fcb0879ebfb2dfc664812dcc7086ddbfca56f87
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 210
---

# MDN — Geolocation: watchPosition() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Geolocation](Web-API-Geolocation--5ba49ca31a.md) · [Geolocation: getCurrentPosition() method](Web-API-Geolocation-getCurrentPosition--47edbb1983.md) · [GeolocationPositionError](Web-API-GeolocationPositionError--02a6257f14.md) · [Using the Geolocation API](Web-API-Geolocation_API-Using_the_Geolocation_API--8dacc178b6.md) · [Permissions API](Web-API-Permissions_API--f6a5cf408a.md) · [Permissions-Policy: geolocation directive](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-geolocation--a05f6705c3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Geolocation/watchPosition) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/geolocation/watchposition/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/geolocation/watchposition/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Geolocation.watchPosition`

## Reference text

*[secure context required]*

The **`watchPosition()`** method of the [Geolocation](Web-API-Geolocation--5ba49ca31a.md) interface is used to register a handler function that will be called automatically each time the position of the device changes.
You can also, optionally, specify an error handling callback function.

Note that in addition to requiring a secure context this feature may be blocked by the [`geolocation`](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-geolocation--a05f6705c3.md) `Permissions-Policy`, and also requires that explicit permission be granted by the user.
If required, the user will be prompted when this method is called.
The permission state can be queried using the `geolocation` user permission in the [Permissions API](Web-API-Permissions_API--f6a5cf408a.md).

## Syntax

```js-nolint
watchPosition(success)
watchPosition(success, error)
watchPosition(success, error, options)
```

### Parameters

- `success`
  - : A callback function that takes a [GeolocationPosition](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationPosition) object as an input parameter.
- `error` *[optional]*
  - : An optional callback function that takes a [GeolocationPositionError](Web-API-GeolocationPositionError--02a6257f14.md) object as an input parameter.
- `options` *[optional]*
  - : An optional object that provides configuration options for the location watch.
    See [Geolocation.getCurrentPosition()](Web-API-Geolocation-getCurrentPosition--47edbb1983.md) for more details on possible options.

### Return value

An integer ID that identifies the registered handler.
The ID can be passed to the [Geolocation.clearWatch()](https://developer.mozilla.org/en-US/docs/Web/API/Geolocation/clearWatch) to unregister the handler.

## Examples

```js
let id;
let target;
let options;

function success(pos) {
  const crd = pos.coords;

  if (target.latitude === crd.latitude && target.longitude === crd.longitude) {
    console.log("Congratulations, you reached the target");
    navigator.geolocation.clearWatch(id);
  }
}

function error(err) {
  console.error(`ERROR(${err.code}): ${err.message}`);
}

target = {
  latitude: 0,
  longitude: 0,
};

options = {
  enableHighAccuracy: false,
  timeout: 5000,
  maximumAge: 0,
};

id = navigator.geolocation.watchPosition(success, error, options);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Geolocation/watchPosition)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Geolocation/watchPosition)

## See also

- [Using the Geolocation API](Web-API-Geolocation_API-Using_the_Geolocation_API--8dacc178b6.md)
- The interface it belongs to, [Geolocation](Web-API-Geolocation--5ba49ca31a.md), and the way to access it —
  [Navigator.geolocation](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/geolocation).
- The opposite operation: [Geolocation.clearWatch()](https://developer.mozilla.org/en-US/docs/Web/API/Geolocation/clearWatch)
- A similar method: [Geolocation.getCurrentPosition()](Web-API-Geolocation-getCurrentPosition--47edbb1983.md)

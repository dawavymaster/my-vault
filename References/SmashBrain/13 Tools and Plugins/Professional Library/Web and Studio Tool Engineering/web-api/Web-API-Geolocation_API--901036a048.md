---
title: MDN — Geolocation API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Geolocation_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c80dd2f0c91352e1aa7beeba9d308de42c3973172107e486322ce3b5d6e98bba
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 724
---

# MDN — Geolocation API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Geolocation](Web-API-Geolocation--5ba49ca31a.md) · [Geolocation: getCurrentPosition() method](Web-API-Geolocation-getCurrentPosition--47edbb1983.md) · [Geolocation: watchPosition() method](Web-API-Geolocation-watchPosition--63c89573e8.md) · [GeolocationCoordinates](Web-API-GeolocationCoordinates--374a6b1152.md) · [GeolocationPositionError](Web-API-GeolocationPositionError--02a6257f14.md) · [Using the Geolocation API](Web-API-Geolocation_API-Using_the_Geolocation_API--8dacc178b6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Geolocation_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/geolocation_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/geolocation_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.Geolocation`

## Reference text

*[secure context required]*[MDN DefaultAPISidebar — Geolocation API](https://developer.mozilla.org/en-US/docs/Web/API/Geolocation_API)

The **Geolocation API** allows the user to provide their location to web applications if they so desire. For privacy reasons, the user is asked for permission to report location information.

WebExtensions that wish to use the `Geolocation` object must add the `"geolocation"` permission to their manifest. The user's operating system will prompt the user to allow location access the first time it is requested.

> [!NOTE]
> The [geolocation](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md) element provides an alternative mechanism for accessing and handling geolocation data that solves some of the shortcomings of the Geolocation API: It provides a consistent UI, and a more intuitive permission management process.

## Concepts and usage

You will often want to retrieve a user's location information in your web app, for example to plot their location on a map, or display personalized information relevant to their location.

The Geolocation API is accessed via a call to [navigator.geolocation](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/geolocation); this will cause the user's browser to ask them for permission to access their location data. If they accept, then the browser will use the best available functionality on the device to access this information (for example, GPS).

The developer can now access this location information in a couple of different ways:

- [Geolocation.getCurrentPosition()](Web-API-Geolocation-getCurrentPosition--47edbb1983.md): Retrieves the device's current location.
- [Geolocation.watchPosition()](Web-API-Geolocation-watchPosition--63c89573e8.md): Registers a handler function that will be called automatically each time the position of the device changes, returning the updated location.

In both cases, the method call takes up to three arguments:

- A mandatory success callback: If the location retrieval is successful, the callback executes with a [GeolocationPosition](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationPosition) object as its only parameter, providing access to the location data.
- An optional error callback: If the location retrieval is unsuccessful, the callback executes with a [GeolocationPositionError](Web-API-GeolocationPositionError--02a6257f14.md) object as its only parameter, providing access information on what went wrong.
- An optional object which provides options for retrieval of the position data.

For further information on Geolocation usage, read [Using the Geolocation API](Web-API-Geolocation_API-Using_the_Geolocation_API--8dacc178b6.md).

## Interfaces

- [Geolocation](Web-API-Geolocation--5ba49ca31a.md)
  - : The main class of this API — contains methods to retrieve the user's current position, watch for changes in their position, and clear a previously-set watch.
- [GeolocationPosition](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationPosition)
  - : Represents the position of a user. A `GeolocationPosition` instance is returned by a successful call to one of the methods contained inside [Geolocation](Web-API-Geolocation--5ba49ca31a.md), inside a success callback, and contains a timestamp plus a [GeolocationCoordinates](Web-API-GeolocationCoordinates--374a6b1152.md) object instance.
- [GeolocationCoordinates](Web-API-GeolocationCoordinates--374a6b1152.md)
  - : Represents the coordinates of a user's position; a `GeolocationCoordinates` instance contains latitude, longitude, and other important related information.
- [GeolocationPositionError](Web-API-GeolocationPositionError--02a6257f14.md)
  - : A `GeolocationPositionError` is returned by an unsuccessful call to one of the methods contained inside [Geolocation](Web-API-Geolocation--5ba49ca31a.md), inside an error callback, and contains an error code and message.

### Extensions to other interfaces

- [Navigator.geolocation](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/geolocation)
  - : The entry point into the API. Returns a [Geolocation](Web-API-Geolocation--5ba49ca31a.md) object instance, from which all other functionality can be accessed.

## Security considerations

The Geolocation API allows users to programmatically access location information in [secure contexts](../web-security/Web-Security-Defenses-Secure_Contexts--e2300c7b1e.md).

Access may further be controlled by the [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) directive [geolocation](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-geolocation--a05f6705c3.md).
The default allowlist for `geolocation` is `self`, which allows access to location information in same-origin nested frames only.
Third-party usage is enabled by setting a `Permissions-Policy` response header to grant permission to a particular third-party origin:

```http
Permissions-Policy: geolocation=(self b.example.com)
```

The `allow="geolocation"` attribute must then be added to the iframe element with sources from that origin:

```html
<iframe src="https://b.example.com" allow="geolocation"></iframe>
```

Geolocation data may reveal information that the device owner does not want to share.
Therefore, users must grant explicit permission via a prompt when either [Geolocation.getCurrentPosition()](Web-API-Geolocation-getCurrentPosition--47edbb1983.md) or [Geolocation.watchPosition()](Web-API-Geolocation-watchPosition--63c89573e8.md) is called (unless the permission state is already `granted` or `denied`).
The lifetime of a granted permission depends on the user agent, and may be time based, session based, or even permanent.
The [Permissions API](Web-API-Permissions_API--f6a5cf408a.md) `geolocation` permission can be used to test whether access to use location information is `granted`, `denied` or `prompt` (requires user acknowledgement of a prompt).

## Examples

See [Using the Geolocation API](Web-API-Geolocation_API-Using_the_Geolocation_API--8dacc178b6.md) for example code.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Geolocation_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Geolocation_API)

### Availability

As Wi-Fi-based locating is often provided by Google, the vanilla Geolocation API may be unavailable in China. You may use local third-party providers such as [Baidu](https://lbsyun.baidu.com/index.php?title=jspopular/guide/geolocation), [Autonavi](https://lbs.amap.com/api/javascript-api/guide/services/geolocation#geolocation), or [Tencent](https://lbs.qq.com/service/webService/webServiceGuide/position/webServiceIp). These services use the user's IP address and/or a local app to provide enhanced positioning.

## See also

- [geolocation](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md) element
- [Using the Geolocation API](Web-API-Geolocation_API-Using_the_Geolocation_API--8dacc178b6.md)
- [Who moved my geolocation?](https://hacks.mozilla.org/2013/10/who-moved-my-geolocation/) (Hacks blog)

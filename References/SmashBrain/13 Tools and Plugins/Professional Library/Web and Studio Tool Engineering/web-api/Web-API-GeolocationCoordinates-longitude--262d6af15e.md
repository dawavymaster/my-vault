---
title: 'MDN — GeolocationCoordinates: longitude property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GeolocationCoordinates/longitude
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: adaa14f38c10ea59840cbeb1a599ae0fa971658dde04b4fdb099ace8ddc0fbc7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 389
---

# MDN — GeolocationCoordinates: longitude property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: click event](Web-API-Element-click_event--d744aafd10.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [Geolocation: getCurrentPosition() method](Web-API-Geolocation-getCurrentPosition--47edbb1983.md) · [Geolocation: watchPosition() method](Web-API-Geolocation-watchPosition--63c89573e8.md) · [GeolocationCoordinates](Web-API-GeolocationCoordinates--374a6b1152.md) · [Using the Geolocation API](Web-API-Geolocation_API-Using_the_Geolocation_API--8dacc178b6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationCoordinates/longitude) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/geolocationcoordinates/longitude/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/geolocationcoordinates/longitude/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.GeolocationCoordinates.longitude`

## Reference text

*[secure context required]*

The **`longitude`** read-only property of the [GeolocationCoordinates](Web-API-GeolocationCoordinates--374a6b1152.md) interface is a number which represents the longitude of a geographical position, specified in decimal degrees.
Together with a timestamp, given as [Unix time](https://developer.mozilla.org/en-US/docs/Glossary/Unix%20time) in milliseconds, indicating a time of measurement, the `GeolocationCoordinates` object is part of the [GeolocationPosition](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationPosition) interface, which is the object type returned by Geolocation API functions that obtain and return a geographical position.

## Value

The value in `longitude` is the geographical longitude of the location on
Earth described by the `Coordinates` object, in decimal degrees. The value is
defined by the World Geodetic System 1984 specification (WGS 84).

> [!NOTE]
> The zero meridian (also known as the prime meridian or the
> reference meridian) is not precisely the same as the Greenwich meridian that most
> people think of. It is, instead, the [IERS Reference Meridian](https://en.wikipedia.org/wiki/IERS_Reference_Meridian), which is located 5.3 [arcseconds](https://en.wikipedia.org/wiki/Arcseconds) (102
> meters / 335 feet) east of the [Greenwich meridian](https://en.wikipedia.org/wiki/Greenwich_meridian). This
> is the same standard used by the [Global Positioning System](https://en.wikipedia.org/wiki/Global_Positioning_System) (GPS).

## Examples

In this simple example, we fetch the user's location and display the resulting
coordinates once they're returned.

### JavaScript

The JavaScript code below creates an event listener so that when the user clicks on a
button, the location information is retrieved and displayed.

```js
let button = document.getElementById("get-location");
let latText = document.getElementById("latitude");
let longText = document.getElementById("longitude");

button.addEventListener("click", () => {
  navigator.geolocation.getCurrentPosition((position) => {
    let lat = position.coords.latitude;
    let long = position.coords.longitude;

    latText.innerText = lat.toFixed(2);
    longText.innerText = long.toFixed(2);
  });
});
```

After setting up variables to more conveniently reference the button element and the
two elements into which the latitude and longitude will be drawn, the event listener is
established by calling [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md)
on the [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element. When the user clicks the button, we'll fetch
and display the location information.

Upon receiving a [click](Web-API-Element-click_event--d744aafd10.md) event, we call
[getCurrentPosition()](Web-API-Geolocation-getCurrentPosition--47edbb1983.md) to request the
device's current position. This is an asynchronous request, so we provide a callback
which receives as in put a [GeolocationPosition](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationPosition) object describing the
determined position.

From the `GeolocationPosition` object, we obtain the user's latitude and
longitude using [position.coords.latitude](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationCoordinates/latitude) and
`position.coords.longitude` so we can update the displayed coordinates. The
two [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) elements are updated to display the corresponding values
after being converted to a value with two decimal places.

### HTML

The HTML used to present the results looks like this:

```html
<p>
  Your location is <span id="latitude">0.00</span>° latitude by
  <span id="longitude">0.00</span>° longitude.
</p>
<button id="get-location">Get My Location</button>
```

### Result

Take this example for a test drive here:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationCoordinates/longitude)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationCoordinates/longitude)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationCoordinates/longitude)

## See also

- [Using the Geolocation API](Web-API-Geolocation_API-Using_the_Geolocation_API--8dacc178b6.md)
- The [GeolocationCoordinates](Web-API-GeolocationCoordinates--374a6b1152.md) interface it belongs to.
- The [GeolocationPosition](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationPosition) interface, which is the top-level interface
  used to return geolocation data from the Geolocation API functions
  [Geolocation.getCurrentPosition()](Web-API-Geolocation-getCurrentPosition--47edbb1983.md) and
  [watchPosition()](Web-API-Geolocation-watchPosition--63c89573e8.md).

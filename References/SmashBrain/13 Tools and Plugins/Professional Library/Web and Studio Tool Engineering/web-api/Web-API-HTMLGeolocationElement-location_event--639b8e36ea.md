---
title: 'MDN — HTMLGeolocationElement: location event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/location_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5163ff6daf77031308e6d0c5eb34a5376dd979bde92443b7a53a6d6a841017d1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 156
upstream_status:
- experimental
---

# MDN — HTMLGeolocationElement: location event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLGeolocationElement](Web-API-HTMLGeolocationElement--a16687beef.md) · [HTMLGeolocationElement: position property](Web-API-HTMLGeolocationElement-position--f01fdd175d.md) · [`<geolocation>` HTML geolocation element](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/location_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlgeolocationelement/location_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlgeolocationelement/location_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.HTMLGeolocationElement.location_event`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/location_event)

The **`location`** event of the [HTMLGeolocationElement](Web-API-HTMLGeolocationElement--a16687beef.md) interface is fired whenever the browser receives location data, or error information when a location data request was unsuccessful.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("location", (event) => { })

onlocation = (event) => { }
```

## Event type

An [Event](Web-API-Event--dafe6b375e.md).

## Examples

### Using `location` to respond to location data and errors

In our [Embedded map demo](https://mdn.github.io/dom-examples/geolocation-element/embedded-map/) ([source code](https://github.com/mdn/dom-examples/tree/main/geolocation-element/embedded-map)), we use a `location` event handler to respond to location data and errors being received:

```js
geo.addEventListener("location", () => {
  if (geo.position) {
    console.log(
      `${geo.position.coords.latitude},${geo.position.coords.longitude}`,
    );
    drawMap(geo.position.coords.latitude, geo.position.coords.longitude, geo);
  } else if (geo.error) {
    console.log(geo.error.message);
  }
});
```

If location data is returned successfully, we access it via the [HTMLGeolocationElement.position](Web-API-HTMLGeolocationElement-position--f01fdd175d.md) property, and retrieve the latitude and longitude values. We log those to the console, then plot them on a map by passing them into the `drawMap()` function along with a reference to the `HTMLGeolocationElement` object. If the data request fails, we access the error via the [HTMLGeolocationElement.error](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/error) property and log the error message to the console.

See the main [HTMLGeolocationElement](Web-API-HTMLGeolocationElement--a16687beef.md) page for a full walkthrough of this example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/location_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/location_event)

## See also

- [geolocation](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md) element

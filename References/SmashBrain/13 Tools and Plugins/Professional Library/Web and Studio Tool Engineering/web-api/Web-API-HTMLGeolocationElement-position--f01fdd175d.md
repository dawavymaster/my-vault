---
title: 'MDN — HTMLGeolocationElement: position property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/position
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a5c46d0acb6d0981380bc552348e00e50f190d13888c9686cb7e84b929e10eb3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 166
upstream_status:
- experimental
---

# MDN — HTMLGeolocationElement: position property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLGeolocationElement](Web-API-HTMLGeolocationElement--a16687beef.md) · [HTMLGeolocationElement: location event](Web-API-HTMLGeolocationElement-location_event--639b8e36ea.md) · [`<geolocation>` HTML geolocation element](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/position) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlgeolocationelement/position/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlgeolocationelement/position/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLGeolocationElement.position`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/position)

The **`position`** read-only property of the [HTMLGeolocationElement](Web-API-HTMLGeolocationElement--a16687beef.md) interface returns a [GeolocationPosition](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationPosition) object representing the user's position, in the event of successful location data retrieval.

The retrieved position may or may not be up to date. The user's position will only be retrieved once when the `<geolocation>` element's button control is pressed, unless you set the [`watch`](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md) attribute to `true`, in which case a new position will be retrieved each time the user's device moves. To read the user's current position, you should read the `position` property in response to the [location](Web-API-HTMLGeolocationElement-location_event--639b8e36ea.md) event firing.

If location data retrieval fails, associated error information will be available in the [HTMLGeolocationElement.error](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/error) property.

## Value

A [GeolocationPosition](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationPosition) object, or `null` if location data retrieval failed or data has not yet been retrieved.

## Examples

### Basic usage

```html
<geolocation autolocate></geolocation>
```

```js
const geo = document.querySelector("geolocation");
geo.addEventListener("location", () => {
  if (geo.position) {
    console.log(
      `(${geo.position.coords.latitude},${geo.position.coords.longitude})`,
    );
  } else if (geo.error) {
    console.log(geo.error.message);
  }
});
```

See our [Embedded map example walkthrough](Web-API-HTMLGeolocationElement--a16687beef.md) for a real-world example that includes `position`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/position)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/position)

## See also

- [geolocation](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md) element

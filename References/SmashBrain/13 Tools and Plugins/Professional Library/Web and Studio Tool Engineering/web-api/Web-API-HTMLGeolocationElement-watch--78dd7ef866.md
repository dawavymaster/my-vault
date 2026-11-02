---
title: 'MDN — HTMLGeolocationElement: watch property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/watch
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b2e92e6cabc03c7eba70bb267950d304ad0c34fd00e6934a796960badb79e8eb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 350
upstream_status:
- experimental
---

# MDN — HTMLGeolocationElement: watch property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Geolocation: getCurrentPosition() method](Web-API-Geolocation-getCurrentPosition--47edbb1983.md) · [Geolocation: watchPosition() method](Web-API-Geolocation-watchPosition--63c89573e8.md) · [HTMLGeolocationElement](Web-API-HTMLGeolocationElement--a16687beef.md) · [HTMLGeolocationElement: location event](Web-API-HTMLGeolocationElement-location_event--639b8e36ea.md) · [HTMLGeolocationElement: position property](Web-API-HTMLGeolocationElement-position--f01fdd175d.md) · [`<geolocation>` HTML geolocation element](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/watch) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlgeolocationelement/watch/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlgeolocationelement/watch/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLGeolocationElement.watch`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/watch)

The **`watch`** property of the [HTMLGeolocationElement](Web-API-HTMLGeolocationElement--a16687beef.md) interface gets and sets a boolean value indicating whether the browser should continuously update the user's location data whenever the position of their device changes, or only retrieve it once.

It reflects the value of the `<geolocation>` [`watch`](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md) attribute.

## Value

A boolean value:

- If `true`, location data is requested continuously, as if the [Geolocation.watchPosition()](Web-API-Geolocation-watchPosition--63c89573e8.md) method was called.
- If `false`, location data is only requested once, as if the [Geolocation.getCurrentPosition()](Web-API-Geolocation-getCurrentPosition--47edbb1983.md) method was called.

Defaults to `false`.

## Examples

### Basic usage

```html
<geolocation watch></geolocation>
```

```js
const geo = document.querySelector("geolocation");
console.log(geo.watch); // true
```

### Retrieving location data continuously

In this example, we retrieve location data continuously and print it to the page.

#### HTML

We include a [geolocation](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md) element with a `watch` attribute set on it. When the user clicks on the resulting button and grants permission to use the `geolocation` feature, the browser will start to request location data continuously, whenever the position of the user's device changes. We also include a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element to output location data and errors into.

```html
<geolocation watch></geolocation>
<p id="output"></p>
```

#### JavaScript

In our JavaScript, we start by grabbing references to the output paragraph and `<geolocation>` element, and test the `watch` value by accessing the `watch` property.

```js
const outputElem = document.querySelector("#output");
const geo = document.querySelector("geolocation");
console.log(geo.watch); // true
```

Next, we add a [location](Web-API-HTMLGeolocationElement-location_event--639b8e36ea.md) event listener to the resulting `HTMLGeolocationElement` object, to detect when the location data request is returned. If the data is returned successfully, we access it via the [HTMLGeolocationElement.position](Web-API-HTMLGeolocationElement-position--f01fdd175d.md) property, and print the latitude and longitude values to output paragraph. If the data request fails, we access the error via the [HTMLGeolocationElement.error](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/error) property and print the error message to the output paragraph.

```js
geo.addEventListener("location", () => {
  if (geo.position) {
    outputElem.textContent += `(${geo.position.coords.latitude},${geo.position.coords.longitude}), `;
  } else if (geo.error) {
    outputElem.textContent += `${geo.error.message}, `;
  }
});
```

#### Result

See this code [running live](https://mdn.github.io/dom-examples/geolocation-element/basic-watch-example/) ([source code](https://github.com/mdn/dom-examples/tree/main/geolocation-element/basic-watch-example)). The full code also includes a fallback for browsers that don't support the `<geolocation>` element.

Try viewing the demo in a supported browser and an unsupported browser if possible, and note the difference in permissions dialog flow when you choose to allow or deny permission to use `geolocation`.

Note also that, because the `<geolocation>` `watch` attribute is set to `true`, the location data will be requested and the `location` event will fire continuously, each time the user changes location.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/watch)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/watch)

## See also

- [geolocation](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md) element

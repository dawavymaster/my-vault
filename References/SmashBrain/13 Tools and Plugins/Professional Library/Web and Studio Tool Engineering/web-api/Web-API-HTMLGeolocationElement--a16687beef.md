---
title: MDN — HTMLGeolocationElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 08063e5fc69ac5e1dcf80ae524d0eced32edbe924ac38bbdabfcaf9f4c52db4e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1406
upstream_status:
- experimental
---

# MDN — HTMLGeolocationElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: createElement() method](Web-API-Document-createElement--9564d3a467.md) · [Geolocation: getCurrentPosition() method](Web-API-Geolocation-getCurrentPosition--47edbb1983.md) · [Geolocation: watchPosition() method](Web-API-Geolocation-watchPosition--63c89573e8.md) · [GeolocationPositionError](Web-API-GeolocationPositionError--02a6257f14.md) · [Geolocation API](Web-API-Geolocation_API--901036a048.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlgeolocationelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlgeolocationelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLGeolocationElement`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement)

The **`HTMLGeolocationElement`** interface of the [HTML DOM API](Web-API-HTML_DOM_API--7b98315e5a.md) represents the [geolocation](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md) element, and provides access to its properties and events.

This element is based on, and inherits properties and methods from, the [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface.

> [!NOTE]
> The `<geolocation>` element and `HTMLGeolocationElement` interface allow the user to share their location data with the page in a more consistent and intuitive way than the older [Geolocation API](Web-API-Geolocation_API--901036a048.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement)

## Constructor

- [HTMLGeolocationElement()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/HTMLGeolocationElement) *[experimental]*
  - : Creates a new `HTMLGeolocationElement` object instance. Note that this constructor is not called directly, but via a DOM method such as [Document.createElement()](Web-API-Document-createElement--9564d3a467.md).

## Instance properties

_Also inherits properties from its parent interface, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [autolocate](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/autolocate) *[experimental]*
  - : A boolean value indicating whether the browser should immediately request location data when the `<geolocation>` element is rendered, provided permission is previously granted. Reflects the value of the `<geolocation>` [`autolocate`](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md) attribute.
- [error](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/error) *[read-only]* *[experimental]*
  - : A [GeolocationPositionError](Web-API-GeolocationPositionError--02a6257f14.md) object representing error information, in the event of a failure to retrieve data.
- [initialPermissionStatus](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/initialPermissionStatus) *[read-only]* *[experimental]* *[deprecated]*
  - : An enumerated value representing the permission status for the `geolocation` feature when the page first loads.
- [invalidReason](Web-API-HTMLGeolocationElement-invalidReason--b6ccf13a4f.md) *[read-only]* *[experimental]*
  - : An enumerated value representing the reason why the `<geolocation>` element is invalid ([blocked](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md)), if that is the case.
- [isValid](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/isValid) *[read-only]* *[experimental]*
  - : A boolean value indicating whether the `<geolocation>` element is valid or invalid (blocked).
- [permissionStatus](Web-API-HTMLGeolocationElement-permissionStatus--6d3688ac32.md) *[read-only]* *[experimental]*
  - : A string representing the current permission status for the `geolocation` feature.
- [position](Web-API-HTMLGeolocationElement-position--f01fdd175d.md) *[read-only]* *[experimental]*
  - : A [GeolocationPosition](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationPosition) object representing the user's position, in the event of successful location data retrieval.
- [watch](Web-API-HTMLGeolocationElement-watch--78dd7ef866.md) *[experimental]*
  - : A boolean value indicating whether the browser should continuously update the user's location data whenever the position of their device changes, or only retrieve it once. Reflects the value of the `<geolocation>` [`watch`](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md) attribute.

## Instance methods

_Inherits properties from its parent interface, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

## Events

_Also inherits events from its parent interface, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [location](Web-API-HTMLGeolocationElement-location_event--639b8e36ea.md) *[experimental]*
  - : Fired whenever the browser receives location data, or error information when the location data request was unsuccessful.
- [promptaction](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/promptaction_event) *[experimental]*
  - : Fired whenever the user activates the `<geolocation>` element and selects an option from the resulting dialog, either to grant or deny `geolocation` permission.
- [promptdismiss](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/promptdismiss_event) *[experimental]*
  - : Fired whenever the user activates the `<geolocation>` element and dismisses the resulting dialog, by pressing the "close" button or the <kbd>Esc</kbd> key.
- [validationstatuschange](Web-API-HTMLGeolocationElement-validationstatuschange_event--babdda2b85.md) *[experimental]*
  - : Fired whenever the `<geolocation>` element's [isValid](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/isValid) value changes.

## Description

The `HTMLGeolocationElement` interface represents the [geolocation](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md) element, which creates an interactive control to allow the user to share their location data with the page.

When the user activates the control, they are presented with a dialog box that asks them for permission to share their location data. If they grant permission, the browser will attempt to retrieve the user's location data using the Geolocation API in the background.

By default, the browser requests location data once, as if the [Geolocation.getCurrentPosition()](Web-API-Geolocation-getCurrentPosition--47edbb1983.md) method was called. However, if the [`watch`](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md) attribute is set to `true`, the browser updates the data whenever the device position changes, as if [Geolocation.watchPosition()](Web-API-Geolocation-watchPosition--63c89573e8.md) was called.

When the data request returns, the [location](Web-API-HTMLGeolocationElement-location_event--639b8e36ea.md) event fires, allowing you to respond appropriately, for example by grabbing the data and plotting the location on a map.

- If location data is successfully retrieved, it is available in the [HTMLGeolocationElement.position](Web-API-HTMLGeolocationElement-position--f01fdd175d.md) property, which contains a [GeolocationPosition](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationPosition) object.
- If data retrieval is unsuccessful, error information is available in the [HTMLGeolocationElement.error](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/error) property, which contains a [GeolocationPositionError](Web-API-GeolocationPositionError--02a6257f14.md) object.

The [promptaction](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/promptaction_event) and [promptdismiss](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/promptdismiss_event) events allow you to respond to the user's interactions with the `<geolocation>` dialog box, for example to ask them to make a different choice if they denied permission to access the data.

When a [blocker](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md) is active on a [geolocation](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md) element, it is prevented from functioning (invalid), either temporarily or permanently, depending on the reason. You can check whether it is invalid by querying the [HTMLGeolocationElement.isValid](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/isValid) property. You can also return the reason why it is invalid via the [HTMLGeolocationElement.invalidReason](Web-API-HTMLGeolocationElement-invalidReason--b6ccf13a4f.md) property — see that page for a full list of possible reasons.

## Examples

### Basic usage

For minimal examples that use the `<geolocation>` element and its associated `HTMLGeolocationElement` object to return location data, see our [basic example](https://mdn.github.io/dom-examples/geolocation-element/basic-example/) ([source code](https://github.com/mdn/dom-examples/tree/main/geolocation-element/basic-example)) and [basic watch example](https://mdn.github.io/dom-examples/geolocation-element/basic-watch-example/) ([source code](https://github.com/mdn/dom-examples/tree/main/geolocation-element/basic-watch-example)).

See the [`<geolocation>`](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md) reference page for a walkthrough.

### Embedded map example

This example uses the `<geolocation>` element to retrieve your current location, which is plotted on a map rendered using [Leaflet JS](https://leafletjs.com/). The example also uses a regular `<button>` fallback to retrieve the location data in non-supporting browsers.

#### HTML

We include a `<geolocation>` element with an `autolocate` attribute so that the browser will attempt to retrieve location data automatically, provided `geolocation` permission was previously granted. Inside the `<geolocation>` element we nest a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) fallback, which will be rendered in browsers that do not support `<geolocation>` to enable location data to be requested.

```html
<geolocation autolocate>
  <button id="fallback">Use location</button>
</geolocation>
```

Next, we include a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element to print status messages and errors into.

```html
<p id="status">Status:</p>
```

Finally, we include a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element to render the map into.

```html
<div id="map"></div>
```

#### JavaScript

In our script, we start off by grabbing a reference to the status `<p>` element:

```js
const statusElem = document.querySelector("#status");
```

Next, we detect whether the `<geolocation>` element is supported by testing `typeof HTMLGeolocationElement === "function"`:

```js
if (typeof HTMLGeolocationElement === "function") {
  // <geolocation> is supported
} else {
  // <geolocation> is not supported; use fallback button
}
```

If `<geolocation>` is supported, the `if` block executes. It starts by grabbing a reference to the `<geolocation>` element:

```js
const geo = document.querySelector("geolocation");
```

Next, we add a [location](Web-API-HTMLGeolocationElement-location_event--639b8e36ea.md) event listener to the resulting `HTMLGeolocationElement` object, to detect when the location data request is returned. If the data is returned successfully, we access it via the [HTMLGeolocationElement.position](Web-API-HTMLGeolocationElement-position--f01fdd175d.md) property, and retrieve the latitude and longitude values. We log those to the console, then plot them on a map by passing them into the `drawMap()` function (which we will define later) along with a reference to the `HTMLGeolocationElement` object. If the data request fails, we access the error via the [HTMLGeolocationElement.error](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/error) property and log the error message to the console.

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

Next up, we add [promptdismiss](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/promptdismiss_event) and [promptaction](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/promptaction_event) event listeners to the resulting `HTMLGeolocationElement` object. These allow us to run functions in response to the user dismissing the `<geolocation>` prompt, or choosing an option from the prompt, respectively.

```js
geo.addEventListener("promptdismiss", notifyUserRetrySelection);
geo.addEventListener("promptaction", notifyUserGrantPermission);
```

Finally for the `if` block, we define the `notifyUserRetrySelection()` and `notifyUserGrantPermission()` functions referenced in the previous two event listeners. The former prints a message to the status paragraph telling the user to press the button again and allow location, as in this case, we will always want them to retry. The latter uses the [HTMLGeolocationElement.permissionStatus](Web-API-HTMLGeolocationElement-permissionStatus--6d3688ac32.md) property to check whether the permission status is `denied` or `prompt` and if so, we ask them to press the button again and allow location. We don't need to ask this if they already granted permission.

```js
function notifyUserRetrySelection() {
  statusElem.textContent =
    'Please press the "Use location" button again and allow location for this site.';
}

function notifyUserGrantPermission() {
  if (geo.permissionStatus === "denied" || geo.permissionStatus === "prompt") {
    statusElem.textContent =
      'Please press the "Use location" button again and allow location for this site.';
  }
}
```

If `<geolocation>` is not supported, the `else` block executes. This starts by grabbing a reference to the fallback `<button>` element:

```js
const fallback = document.querySelector("#fallback");
```

Next, we add a `click` event handler to the resulting `HTMLButtonElement` object. Inside, we use a [Geolocation.getCurrentPosition()](Web-API-Geolocation-getCurrentPosition--47edbb1983.md) call to emulate the success and failure cases in the `HTMLGeolocationElement` code path. The result is the same — we either plot the location data on a map by passing it into the `drawMap()` function (along with a reference to the `HTMLButtonElement` object), or print the error message to the status paragraph.

```js
fallback.addEventListener("click", () => {
  navigator.geolocation.getCurrentPosition(
    (position) => {
      drawMap(position.coords.latitude, position.coords.longitude, fallback);
    },
    (error) => {
      statusElem.textContent += `${error.message}, `;
    },
  );
});
```

The final step is to define the `drawMap()` function, which takes the latitude and longitude data as arguments, along with a reference to the button that triggered the command. The function body uses [Leaflet JS](https://leafletjs.com/) code (see the [Leaflet Quick Start Guide](https://leafletjs.com/examples/quick-start/) for an explanation) to plot the user's location on a map, prints a success message to the status paragraph, and hides the button. The last step is a simplification to stop the code erroring if the user presses the button again after success.

```js
function drawMap(lat, long, btn) {
  const map = L.map("map").setView([lat, long], 13);
  L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {
    maxZoom: 19,
    attribution:
      '&copy; <a href="http://www.openstreetmap.org/copyright">OpenStreetMap</a>',
  }).addTo(map);
  const marker = L.marker([lat, long]).addTo(map);

  statusElem.textContent = "Map drawn successfully.";
  btn.style.display = "none";
}
```

#### Result

See this code [running live](https://mdn.github.io/dom-examples/geolocation-element/embedded-map/) ([source code](https://github.com/mdn/dom-examples/tree/main/geolocation-element/embedded-map)). Try viewing the demos in a supported browser and an unsupported browser if possible, and note the difference in permissions dialog flow when you allow permission to use `geolocation`.

Also try the following:

- After you've allowed `geolocation` permission and seen the map render, try revoking that permission using the available browser controls and then refresh the page to rest the example.
- Now try denying permission to use `geolocation` or dismissing the permission dialog and note how the `promptdismiss` and `promptaction` event listeners we set up earlier cause a message to be printed to the status paragraph to help the user use the page.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement)

## See also

- [geolocation](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md) element
- The [geolocation](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-geolocation--a05f6705c3.md) [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)
- [Geolocation API](Web-API-Geolocation_API--901036a048.md)
- [Permissions API](Web-API-Permissions_API--f6a5cf408a.md)
- [Introducing the `<geolocation>` HTML element](https://developer.chrome.com/blog/geolocation-html-element) on developer.chrome.com (2026)

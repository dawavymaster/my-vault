---
title: 'MDN — HTMLGeolocationElement: permissionStatus property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/permissionStatus
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 721f51372e2c8935eb73f45999a2f0466b7e5b9661685ecfb5feebf4efb4140d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 393
upstream_status:
- experimental
---

# MDN — HTMLGeolocationElement: permissionStatus property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLGeolocationElement](Web-API-HTMLGeolocationElement--a16687beef.md) · [`<geolocation>` HTML geolocation element](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/permissionStatus) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlgeolocationelement/permissionstatus/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlgeolocationelement/permissionstatus/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLGeolocationElement.permissionStatus`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/permissionStatus)

The **`permissionStatus`** read-only property of the [HTMLGeolocationElement](Web-API-HTMLGeolocationElement--a16687beef.md) interface returns an enumerated value representing the current permission status for the `geolocation` feature.

If you want to access the initial permission status for the `geolocation` feature as it was when the page first loaded, use the [initialPermissionStatus](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/initialPermissionStatus) property.

## Value

An enumerated value, which can be one of:

- `granted`
  - : The user has granted permission for the browser to use the `geolocation` feature, either via the [geolocation](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md) element or some other mechanism. When using the `<geolocation>` element, this means that the user has pressed the rendered button and selected an "allow" option, at which point the browser will start to request location data.
- `denied`
  - : The user has denied permission for the browser to use the `geolocation` feature, either via the `<geolocation>` element or some other mechanism. When using the `<geolocation>` element, this means that the user has pressed the rendered button and selected a "don't allow" option, at which point the browser will not request location data until the user presses the rendered button again and selects an "allow" option.
- `prompt`
  - : The user has not specifically granted or denied permission for the browser to use the `geolocation` feature, which means that the browser won't request location data until they grant permission. When using the `<geolocation>` element, this means that the user has not yet pressed the rendered button. When they do, they'll be given the option to grant or deny permission for the browser to request location data.

The permission status persists between page loads. If the `<geolocation>` element has its [`autolocate`](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md) attribute set to `true`, and permission was previously granted, the browser will start to request location data as soon as the `<geolocation>` element renders without requiring the user to press the button.

## Examples

### Basic usage

```html
<geolocation></geolocation>
```

```js
const geo = document.querySelector("geolocation");
console.log(geo.permissionStatus);
// "prompt" if this is the first time the user has accessed this page
```

### Using permission status to inform the user

In our [Embedded map](https://mdn.github.io/dom-examples/geolocation-element/embedded-map/) example ([source code](https://github.com/mdn/dom-examples/tree/main/geolocation-element/embedded-map)), we add a [promptaction](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/promptaction_event) event listener to the `HTMLGeolocationElement` object representing our `<geolocation>` element.

```js
geo.addEventListener("promptaction", notifyUserGrantPermission);
```

In the referenced `notifyUserGrantPermission()` function, we use the `permissionStatus` property to check whether the permission status is `denied` or `prompt` and if so, we ask the user to press the button again and allow location. We don't need to ask this if they grant permission.

```js
function notifyUserGrantPermission() {
  if (geo.permissionStatus === "denied" || geo.permissionStatus === "prompt") {
    statusElem.textContent =
      'Please press the "Use location" button again and allow location for this site.';
  }
}
```

See the main [HTMLGeolocationElement](Web-API-HTMLGeolocationElement--a16687beef.md) page for a full walkthrough of this example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/permissionStatus)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/permissionStatus)

## See also

- [geolocation](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md) element

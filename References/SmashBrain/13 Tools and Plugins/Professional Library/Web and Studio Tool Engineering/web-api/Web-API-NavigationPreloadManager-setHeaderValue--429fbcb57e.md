---
title: 'MDN — NavigationPreloadManager: setHeaderValue() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/NavigationPreloadManager/setHeaderValue
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6de182213129a4c2c75ed84ace8626362eb5045c989afc8dbcd291b527b1950b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 166
---

# MDN — NavigationPreloadManager: setHeaderValue() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [NavigationPreloadManager](Web-API-NavigationPreloadManager--4ffc939b95.md) · [Window: fetch() method](Web-API-Window-fetch--920006feb5.md) · [Service-Worker-Navigation-Preload header](../web-http/Web-HTTP-Reference-Headers-Service-Worker-Navigation-Preload--4b834f96ba.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/NavigationPreloadManager/setHeaderValue) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigationpreloadmanager/setheadervalue/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigationpreloadmanager/setheadervalue/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.NavigationPreloadManager.setHeaderValue`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`setHeaderValue()`** method of the [NavigationPreloadManager](Web-API-NavigationPreloadManager--4ffc939b95.md) interface sets the value of the [Service-Worker-Navigation-Preload](../web-http/Web-HTTP-Reference-Headers-Service-Worker-Navigation-Preload--4b834f96ba.md) header that will be sent with requests resulting from a [fetch()](Web-API-Window-fetch--920006feb5.md) operation made during service worker navigation preloading.
It returns an empty [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with `undefined`.

The presence of the [Service-Worker-Navigation-Preload](../web-http/Web-HTTP-Reference-Headers-Service-Worker-Navigation-Preload--4b834f96ba.md) header in preloading requests allows servers to configure the returned resource differently for preloading fetch requests than from normal fetch requests.
The default directive is set to `true`: this method allows the possibility of configuring multiple different responses to preload requests.

> [!NOTE]
> If a different response may result from setting this header, the server must set `Vary: Service-Worker-Navigation-Preload` to ensure that the different responses are cached.

## Syntax

```js-nolint
setHeaderValue(value)
```

### Parameters

- `value`
  - : An arbitrary string value, which the target server uses to determine what should be returned for the requested resource.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : There is no active worker associated with the registration to which this [NavigationPreloadManager](Web-API-NavigationPreloadManager--4ffc939b95.md) belongs.

## Examples

The code below demonstrates how the value might be set.

```js
navigator.serviceWorker.ready
  .then((registration) =>
    registration.navigationPreload.setHeaderValue(newValue),
  )
  .then(() => console.log("Done!"))
  .catch((e) =>
    console.error(`NavigationPreloadManager not supported: ${e.message}`),
  );
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigationPreloadManager/setHeaderValue)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigationPreloadManager/setHeaderValue)

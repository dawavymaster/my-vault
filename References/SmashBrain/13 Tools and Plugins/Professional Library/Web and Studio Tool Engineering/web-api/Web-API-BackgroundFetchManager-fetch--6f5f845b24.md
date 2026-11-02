---
title: 'MDN — BackgroundFetchManager: fetch() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchManager/fetch
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5675e5e1ba11ca7cd7bba5a17cbd37508ea86e4c712c1d393bd64d47cf2a991e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 346
upstream_status:
- experimental
---

# MDN — BackgroundFetchManager: fetch() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BackgroundFetchRegistration](Web-API-BackgroundFetchRegistration--4991c694d2.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Request](Web-API-Request--770242b0f7.md) · [Request: Request() constructor](Web-API-Request-Request--407a86aee6.md) · [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) · [Storage quotas and eviction criteria](Web-API-Storage_API-Storage_quotas_and_eviction_criteria--63c478bdb4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchManager/fetch) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/backgroundfetchmanager/fetch/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/backgroundfetchmanager/fetch/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.BackgroundFetchManager.fetch`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchManager/fetch)*[worker availability: see upstream page]*

The **`fetch()`** method of the [BackgroundFetchManager](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchManager) interface initiates a background fetch operation, given one or more URLs or [Request](Web-API-Request--770242b0f7.md) objects.

## Syntax

```js-nolint
fetch(id, requests)
fetch(id, requests, options)
```

### Parameters

- `id`
  - : A developer-defined identifier that can be passed to the other methods to retrieve the [BackgroundFetchRegistration](Web-API-BackgroundFetchRegistration--4991c694d2.md) for this operation.
- `requests`
  - : A `RequestInfo` object or an array of `RequestInfo` objects.

    Each `RequestInfo` object is a [Request](Web-API-Request--770242b0f7.md) object or a string that will be given as the `input` argument to the [Request()](Web-API-Request-Request--407a86aee6.md) constructor.

- `options` *[optional]*
  - : An object which will be used to customize the fetch progress dialog that the browser shows to the user. It has the following properties:
    - `title` *[optional]*
      - : A string that will be used as the title for the progress dialog.
    - `icons` *[optional]*
      - : An array of objects, each representing an icon that the browser may use for the progress dialog. Each object has the following properties:
        - `src`
          - : A string representing a URL to the icon file.
        - `sizes` *[optional]*
          - : A string representing the sizes of the image, expressed using the same syntax as the `sizes` attribute of the [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) element.
        - `type` *[optional]*
          - : A string representing the [MIME](https://developer.mozilla.org/en-US/docs/Glossary/MIME) type of the icon.
        - `label` *[optional]*
          - : A string representing the accessible name of the icon.
    - `downloadTotal` *[optional]*
      - : A number representing the estimated total download size, in bytes, for the fetch operation. This is used to show the user how big the download is and to show the user download progress.

        As soon as the total download size exceeds `downloadTotal`, then the fetch is aborted.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a [BackgroundFetchRegistration](Web-API-BackgroundFetchRegistration--4991c694d2.md) object.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Raised if no request is provided, if the mode of a request is `no-cors`, if no service worker is present, a request already exists with the requested `id`, or the request fails.
- `AbortError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Indicates that the fetch was aborted.
- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Indicates that user permission has not been granted to make background fetches.
- [QuotaExceededError](https://developer.mozilla.org/en-US/docs/Web/API/QuotaExceededError)
  - : Thrown if storing requests failed due to exceed the browser's [storage quota](Web-API-Storage_API-Storage_quotas_and_eviction_criteria--63c478bdb4.md).

## Examples

The following example shows how to use `fetch()` to initiate a background fetch operation. With an active
[service worker](Web-API-ServiceWorker--f41532192a.md), use the
[ServiceWorkerRegistration.backgroundFetch](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/backgroundFetch) property to access the
`BackgroundFetchManager` object and call its `fetch()`
method.

```js
navigator.serviceWorker.ready.then(async (swReg) => {
  const bgFetch = await swReg.backgroundFetch.fetch(
    "my-fetch",
    ["/ep-5.mp3", "ep-5-artwork.jpg"],
    {
      title: "Episode 5: Interesting things.",
      icons: [
        {
          sizes: "300x300",
          src: "/ep-5-icon.png",
          type: "image/png",
          label: "Downloading a show",
        },
      ],
      downloadTotal: 60 * 1024 * 1024,
    },
  );
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchManager/fetch)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchManager/fetch)

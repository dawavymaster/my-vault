---
title: 'MDN — Window: fetchLater() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/fetchLater
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4bedaa06c328dd7004f44c32305716d9f1df3c8749db439a8f2b3ccad6af0423
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 581
upstream_status:
- experimental
---

# MDN — Window: fetchLater() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [bfcache](../glossary/Glossary-bfcache--a2bd9f1ffa.md) · [DeferredRequestInit](Web-API-DeferredRequestInit--743d224528.md) · [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md) · [Using Deferred Fetch](Web-API-Fetch_API-Using_Deferred_Fetch--ed6d5a6e4f.md) · [Node: baseURI property](Web-API-Node-baseURI--386fa301b5.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/fetchLater) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/fetchlater/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/fetchlater/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Window.fetchLater`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Window/fetchLater)

The **`fetchLater()`** method of the [Window](Web-API-Window--0813be973f.md) interface creates a deferred fetch.

A `fetchLater()` request is sent once the page is navigated away from (it is destroyed or enters the [bfcache](../glossary/Glossary-bfcache--a2bd9f1ffa.md)), or after a provided `activateAfter` timeout — whichever comes first.

The `fetchLater()` method returns a [FetchLaterResult](https://developer.mozilla.org/en-US/docs/Web/API/FetchLaterResult) object containing a single `activated` value stating whether the request has been sent yet. Note the method does not return the result of the actual fetch when that happens (since it is often sent after the document has been destroyed) and the whole response of the fetch, including body and headers, is ignored.

Requests whose body is a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) cannot be deferred.

The `fetchLater()` method is controlled by the `connect-src` [Content Security Policy](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) directive rather than the directive of the retrieved resources.

## Syntax

```js-nolint
fetchLater(resource)
fetchLater(resource, options)
```

### Parameters

The `fetchLater()` method takes all the same parameters as [fetch()](Web-API-Window-fetch--920006feb5.md), but with one additional `activateAfter` option.

- `resource`
  - : This defines the resource that you wish to fetch. Identical to [fetch()](Web-API-Window-fetch--920006feb5.md), this can either be:
    - A string or any other object with a [stringifier](https://developer.mozilla.org/en-US/docs/Glossary/stringifier) — including a [URL](Web-API-URL--0c7990c7b3.md) object — that provides the URL of the resource you want to fetch. The URL may be relative to the base URL, which is the document's [baseURI](Web-API-Node-baseURI--386fa301b5.md) in a window context.
    - A [Request](Web-API-Request--770242b0f7.md) object.

- `options` *[optional]*
  - : A [DeferredRequestInit](Web-API-DeferredRequestInit--743d224528.md) object containing any custom settings that you want to apply to the request, including an `activateAfter` timeout value that defines how long the result should be deferred for before sending.

### Exceptions

The [same exceptions for `fetch()`](Web-API-Window-fetch--920006feb5.md) can be raised for `fetchLater()`, along with the following additional exceptions:

- [QuotaExceededError](https://developer.mozilla.org/en-US/docs/Web/API/QuotaExceededError)
  - : Use of this feature was blocked due to exceeding the available quota. See [`fetchLater()` quotas](Web-API-Fetch_API-Using_Deferred_Fetch--ed6d5a6e4f.md) for more details. Callers of `fetchLater()` should be defensive and catch `QuotaExceededError` errors in almost all cases, especially if they are embedding third-party JavaScript.

- [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown when a negative `activateAfter` value is specified.

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : In addition to the reasons for `fetch()`, this exception will also be thrown for a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) request (which cannot be deferred) or for use of untrustworthy URLs (such as `http://`).

### Return value

A [FetchLaterResult](https://developer.mozilla.org/en-US/docs/Web/API/FetchLaterResult) containing an `activated` boolean property indicating if the request has been sent yet.

> [!NOTE]
> Once the fetch request is sent, its response — including the body and headers — is not made available and will be ignored.

## Examples

The [`fetchLater()` quotas](Web-API-Fetch_API-Using_Deferred_Fetch--ed6d5a6e4f.md) article provides examples of how the quotas are applied.

### Defer a `GET` request until the page is navigated away from or closed

```js
fetchLater("/send_beacon");
```

### Defer a `POST` request for around one minute

In this example we create a [Request](Web-API-Request--770242b0f7.md), and provide an `activateAfter` value to delay sending the request for 60,000 milliseconds (or one minute):

```js
fetchLater("/send_beacon", {
  method: "POST",
  body: getBeaconData(),
  activateAfter: 60000, // 1 minute
});
```

> [!NOTE]
> The actual sending time is unknown, as the browser may wait for a longer or shorter period of time, for example to optimize batching of deferred fetches.

### Defer a `POST` request for around one minute with a try/catch

The same example as above, but the best practice is to enclose this in a try/catch:

```js
try {
  fetchLater("/send_beacon", {
    method: "POST",
    body: getBeaconData(),
    activateAfter: 60000, // 1 minute
  });
} catch (e) {
  if (e instanceof QuotaExceededError) {
    // Handle the quota error
  } else {
    // Handle other errors
  }
}
```

### Defer a `POST` request for around one minute and create a function to check if sent

```js
const result = fetchLater("https://report.example.com", {
  method: "POST",
  body: JSON.stringify(myReport),
  activateAfter: 60000 /* 1 minute */,
});

function checkIfFetched() {
  return result.activated;
}
```

### Update a pending request

In this example we use an [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController) to cancel and recreate the request:

```js
let beaconResult = null;
let beaconAbort = null;

function updateBeacon(data) {
  const pending = !beaconResult || !beaconResult.activated;
  if (pending && beaconAbort) {
    beaconAbort.abort();
  }

  createBeacon(data);
}

function createBeacon(data) {
  if (beaconResult && !beaconResult.activated) {
    // Avoid creating duplicated beacon if the previous one is still pending.
    return;
  }

  beaconAbort = new AbortController();
  beaconResult = fetchLater({
    url: data,
    signal: beaconAbort.signal,
  });
}
```

### Invalid examples

Any of the following calls to `fetchLater()` would throw:

```js
// Only potentially trustworthy URLs are supported
fetchLater("http://untrusted.example.com");

// The length of the deferred request has to be known
fetchLater("https://origin.example.com", { body: someDynamicStream });

// Deferred fetching only works on active windows
const detachedWindow = iframe.contentWindow;
iframe.remove();
detachedWindow.fetchLater("https://origin.example.com");
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/fetchLater)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/fetchLater)

## See also

- [Using Deferred Fetch](Web-API-Fetch_API-Using_Deferred_Fetch--ed6d5a6e4f.md)
- [FetchLaterResult](https://developer.mozilla.org/en-US/docs/Web/API/FetchLaterResult)
- [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md)

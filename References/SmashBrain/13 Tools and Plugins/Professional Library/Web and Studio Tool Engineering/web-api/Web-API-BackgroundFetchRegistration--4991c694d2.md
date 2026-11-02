---
title: MDN — BackgroundFetchRegistration
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 251a038e99355b2c77eb5829feb7ad4db800d12d05686e33653da14499dc263f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 281
upstream_status:
- experimental
---

# MDN — BackgroundFetchRegistration

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BackgroundFetchManager: fetch() method](Web-API-BackgroundFetchManager-fetch--6f5f845b24.md) · [BackgroundFetchRegistration: failureReason property](Web-API-BackgroundFetchRegistration-failureReason--c785ba80d6.md) · [BackgroundFetchRegistration: match() method](Web-API-BackgroundFetchRegistration-match--9b8a97f53d.md) · [BackgroundFetchRegistration: matchAll() method](Web-API-BackgroundFetchRegistration-matchAll--4c1f932ffb.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/backgroundfetchregistration/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/backgroundfetchregistration/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.BackgroundFetchRegistration`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration)*[worker availability: see upstream page]*

The **`BackgroundFetchRegistration`** interface of the [Background Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Background%20Fetch%20API) represents an individual background fetch.

A `BackgroundFetchRegistration` instance is returned by the [BackgroundFetchManager.fetch()](Web-API-BackgroundFetchManager-fetch--6f5f845b24.md) or [BackgroundFetchManager.get()](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchManager/get) methods, and therefore there has no constructor.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration)

## Instance properties

_Also inherits properties from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [BackgroundFetchRegistration.id](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/id) *[read-only]* *[experimental]*
  - : A string containing the background fetch's ID.
- [BackgroundFetchRegistration.uploadTotal](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/uploadTotal) *[read-only]* *[experimental]*
  - : A [Number](../web-javascript/Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) containing the total number of bytes to be uploaded.
- [BackgroundFetchRegistration.uploaded](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/uploaded) *[read-only]* *[experimental]*
  - : A [Number](../web-javascript/Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) containing the size in bytes successfully sent, initially `0`.
- [BackgroundFetchRegistration.downloadTotal](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/downloadTotal) *[read-only]* *[experimental]*
  - : A [Number](../web-javascript/Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) containing the total size in bytes of this download. This is the value set when the background fetch was registered, or `0`.
- [BackgroundFetchRegistration.downloaded](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/downloaded) *[read-only]* *[experimental]*
  - : A [Number](../web-javascript/Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) containing the size in bytes that has been downloaded, initially `0`.
- [BackgroundFetchRegistration.result](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/result) *[read-only]* *[experimental]*
  - : Returns an empty string initially, on completion either the string `"success"` or `"failure"`.
- [BackgroundFetchRegistration.failureReason](Web-API-BackgroundFetchRegistration-failureReason--c785ba80d6.md) *[read-only]* *[experimental]*
  - : A string with a value that indicates a reason for a background fetch failure. Can be one of the following values: `""`, `"aborted"`, `"bad-status"`, `"fetch-error"`, `"quota-exceeded"`, `"download-total-exceeded"`.
- [BackgroundFetchRegistration.recordsAvailable](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/recordsAvailable) *[read-only]* *[experimental]*
  - : A [Boolean](../web-javascript/Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) indicating whether the `recordsAvailable` flag is set.

## Instance methods

_Also inherits methods from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [BackgroundFetchRegistration.abort()](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/abort) *[experimental]*
  - : Aborts the background fetch. Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with `true` if the fetch was successfully aborted.
- [BackgroundFetchRegistration.match()](Web-API-BackgroundFetchRegistration-match--9b8a97f53d.md) *[experimental]*
  - : Returns a single [BackgroundFetchRecord](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRecord) object which is the first match for the arguments.
- [BackgroundFetchRegistration.matchAll()](Web-API-BackgroundFetchRegistration-matchAll--4c1f932ffb.md) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an array of [BackgroundFetchRecord](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRecord) objects containing requests and responses.

## Events

_Also inherits events from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

Listen to these events using [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `oneventname` property of this interface.

- [progress](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/progress_event) *[experimental]*
  - : Fired when there is a change to any of the following properties:
    [uploaded](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/uploaded),
    [downloaded](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/downloaded),
    [result](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/result) or
    [failureReason](Web-API-BackgroundFetchRegistration-failureReason--c785ba80d6.md).

## Examples

The following code creates a `BackGroundFetchRegistration` as `bgFetch`, with an `id` of `"my-fetch"`.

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
        },
      ],
      downloadTotal: 60 * 1024 * 1024,
    },
  );
});
```

Logging the [id](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/id) to the console returns `"my-fetch"`.

```js
console.log(bgFetch.id); // "my-fetch"
```

The [match()](Web-API-BackgroundFetchRegistration-match--9b8a97f53d.md) method can be used to find a particular [BackgroundFetchRecord](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRecord) from those that are part of the registration.

```js
bgFetch.match("/ep-5.mp3").then(async (record) => {
  if (!record) {
    console.log("No record found");
    return;
  }

  console.log(`Here's the request`, record.request);
  const response = await record.responseReady;
  console.log(`And here's the response`, response);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration)

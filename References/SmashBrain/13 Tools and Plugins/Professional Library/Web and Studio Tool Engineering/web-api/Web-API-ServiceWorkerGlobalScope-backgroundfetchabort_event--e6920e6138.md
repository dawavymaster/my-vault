---
title: 'MDN — ServiceWorkerGlobalScope: backgroundfetchabort event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/backgroundfetchabort_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 77a59fe8ca068025857cc0f63ae28ac4653df6a7d84a42773945e3186f409c3e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 198
upstream_status:
- experimental
---

# MDN — ServiceWorkerGlobalScope: backgroundfetchabort event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Background Fetch API](Web-API-Background_Fetch_API--8e31b71782.md) · [Cache](Web-API-Cache--8ee2b05d75.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/backgroundfetchabort_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serviceworkerglobalscope/backgroundfetchabort_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serviceworkerglobalscope/backgroundfetchabort_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.ServiceWorkerGlobalScope.backgroundfetchabort_event`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/backgroundfetchabort_event)*[secure context required]**[worker availability: see upstream page]*

The **`backgroundfetchabort`** event of the [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md) interface is fired when the user or the app itself cancels a [background fetch](Web-API-Background_Fetch_API--8e31b71782.md) operation.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("backgroundfetchabort", (event) => { })

onbackgroundfetchabort = (event) => { }
```

## Event type

A [BackgroundFetchEvent](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchEvent).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/backgroundfetchabort_event)

## Description

In the background fetch API, the browser shows a UI element to the user to indicate the progress of the operation. This element also enables the user to cancel the fetch. The app itself can also cancel the fetch by calling [BackgroundFetchRegistration.abort()](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/abort).

If the fetch is canceled, the browser aborts the fetch, starts the service worker, if necessary, and fires the `backgroundfetchabort` event in the service worker's global scope.

In the handler for this event, the service worker can clean up any related data for the operation. It can also retrieve and store any successful responses (for example, using the [Cache](Web-API-Cache--8ee2b05d75.md) API). To access the response data, the service worker uses the event's [registration](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchEvent/registration) property.

## Examples

### Cleaning up

This event handler might perform any cleanup of data associated with the aborted fetch.

```js
addEventListener("backgroundfetchabort", (event) => {
  // clean up any related data
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/backgroundfetchabort_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/backgroundfetchabort_event)

## See also

- [Background Fetch API](Web-API-Background_Fetch_API--8e31b71782.md)

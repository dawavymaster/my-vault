---
title: 'MDN — ServiceWorkerGlobalScope: backgroundfetchfail event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/backgroundfetchfail_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 05af969f2e0fcced61c7720f4df1f94c2ffd8f932dbc81b9e9be6641160c4b11
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 245
upstream_status:
- experimental
---

# MDN — ServiceWorkerGlobalScope: backgroundfetchfail event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BackgroundFetchUpdateUIEvent: updateUI() method](Web-API-BackgroundFetchUpdateUIEvent-updateUI--24805e858a.md) · [Background Fetch API](Web-API-Background_Fetch_API--8e31b71782.md) · [Cache](Web-API-Cache--8ee2b05d75.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/backgroundfetchfail_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serviceworkerglobalscope/backgroundfetchfail_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serviceworkerglobalscope/backgroundfetchfail_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.ServiceWorkerGlobalScope.backgroundfetchfail_event`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/backgroundfetchfail_event)*[secure context required]**[worker availability: see upstream page]*

The **`backgroundfetchfail`** event of the [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md) interface is fired when a [background fetch](Web-API-Background_Fetch_API--8e31b71782.md) operation has failed: that is, when at least one network request in the fetch has failed to complete successfully.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("backgroundfetchfail", (event) => { })

onbackgroundfetchfail = (event) => { }
```

## Event type

A [BackgroundFetchUpdateUIEvent](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchUpdateUIEvent).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/backgroundfetchfail_event)

## Description

When a [background fetch](Web-API-Background_Fetch_API--8e31b71782.md) operation fails (meaning that at least one of the individual network requests has not completed successfully), the browser starts the service worker, if necessary, and fires the `backgroundfetchfail` event in the service worker's global scope.

In the background fetch API, the browser shows a UI element to the user to indicate the progress of the operation. In the `backgroundfetchfail` handler, the service worker can update that UI to show that the operation has failed. To do this, the handler calls the event's [updateUI()](Web-API-BackgroundFetchUpdateUIEvent-updateUI--24805e858a.md) method, passing in a new title and/or icons.

In the handler for this `backgroundfetchfail`, the service worker can also clean up any related data for the operation. It can also retrieve and store any successful responses (for example, using the [Cache](Web-API-Cache--8ee2b05d75.md) API). To access the response data, the service worker uses the event's [registration](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchEvent/registration) property.

## Examples

### Updating UI

This event handler updates the UI to let the user know that the operation failed.

```js
addEventListener("backgroundfetchfail", (event) => {
  event.updateUI({ title: "Could not complete download" });
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/backgroundfetchfail_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/backgroundfetchfail_event)

## See also

- [Background Fetch API](Web-API-Background_Fetch_API--8e31b71782.md)

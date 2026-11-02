---
title: 'MDN — ServiceWorkerContainer: startMessages() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/startMessages
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4eff98b9f31c61ce7830361d716379b50767fa9db9aa1ebfc159323aac62eb91
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 158
---

# MDN — ServiceWorkerContainer: startMessages() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Client: postMessage() method](Web-API-Client-postMessage--35ddb7bbbd.md) · [Document: DOMContentLoaded event](Web-API-Document-DOMContentLoaded_event--fa78a994e5.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [ServiceWorkerContainer](Web-API-ServiceWorkerContainer--1569890662.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/startMessages) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serviceworkercontainer/startmessages/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serviceworkercontainer/startmessages/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.ServiceWorkerContainer.startMessages`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`startMessages()`** method of
the [ServiceWorkerContainer](Web-API-ServiceWorkerContainer--1569890662.md) interface explicitly starts the flow of
messages being dispatched from a service worker to pages under its control (e.g., sent
via [Client.postMessage()](Web-API-Client-postMessage--35ddb7bbbd.md)). This can be used to react to sent messages
earlier, even before that page's content has finished loading.

## Explanation

By default, all messages sent from a page's controlling service worker to the page
(using [Client.postMessage()](Web-API-Client-postMessage--35ddb7bbbd.md)) are queued while the page is loading, and
get dispatched once the page's HTML document has been loaded and parsed (i.e., after the
[DOMContentLoaded](Web-API-Document-DOMContentLoaded_event--fa78a994e5.md) event fires). It's possible to start dispatching these
messages earlier by calling `ServiceWorkerContainer.startMessages()`, for
example if you've invoked a message handler using
[EventTarget.addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) before the page has finished loading, but
want to start processing the messages right away.

> [!NOTE]
> The messages start being sent automatically when setting the
> handler directly using [onmessage](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/message_event). In this you
> don't need `startMessages()`.

## Syntax

```js-nolint
startMessages()
```

### Parameters

None.

### Return value

`undefined`.

## Examples

```js
if ("serviceWorker" in navigator) {
  navigator.serviceWorker.register("/sw.js").then(() => {
    console.log("Service Worker Registered");
  });
}

// …

navigator.serviceWorker.addEventListener("message", (e) => {
  // …
});

navigator.serviceWorker.startMessages();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/startMessages)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/startMessages)

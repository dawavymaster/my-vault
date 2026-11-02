---
title: MDN — Background Synchronization API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Background_Synchronization_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bf0688630fb06f7523711e68ccf068484959bbd81fcfce8db6570aa3c7e17fab
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 400
---

# MDN — Background Synchronization API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) · [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Background_Synchronization_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/background_synchronization_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/background_synchronization_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.SyncManager', 'api.ServiceWorkerGlobalScope.sync_event']`
- spec-urls: `https://wicg.github.io/background-sync/spec/`

## Reference text

[MDN DefaultAPISidebar — Background Sync](https://developer.mozilla.org/en-US/docs/Web/API/Background_Synchronization_API)*[secure context required]**[worker availability: see upstream page]*

The **Background Synchronization API** enables a web app to defer tasks so that they can be run in a [service worker](Web-API-Service_Worker_API--dd1581f80f.md) once the user has a stable network connection.

## Concepts and usage

The Background Synchronization API allows web applications to defer server synchronization work to their service worker to handle at a later time, if the device is offline. Uses may include sending requests in the background if they couldn't be sent while the application was being used.

For example, an email client application could let its users compose and send messages at any time, even when the device has no network connection. The application frontend just registers a sync request and the service worker gets alerted when the network is present again and handles the sync.

The [SyncManager](https://developer.mozilla.org/en-US/docs/Web/API/SyncManager) interface is available through [ServiceWorkerRegistration.sync](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/sync). A unique tag identifier is set to 'name' the sync event, which can then be listened for within the [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) script. Once the event is received you can then run any functionality available, such as sending requests to the server.

As this API relies on service workers, functionality provided by this API is only available in a secure context.

## Interfaces

- [SyncManager](https://developer.mozilla.org/en-US/docs/Web/API/SyncManager) *[experimental]*
  - : Registers tasks to be run in a service worker at a later time with network connectivity. These tasks are referred to as _background sync requests_.
- [SyncEvent](https://developer.mozilla.org/en-US/docs/Web/API/SyncEvent) *[experimental]*
  - : Represents a synchronization event, sent to the [global scope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md) of a [ServiceWorker](Web-API-ServiceWorker--f41532192a.md). It provides a way to run tasks in the service worker once the device has network connectivity.

### Extensions to other interfaces

The following additions to the [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md) provide an entry point for setting up background synchronization.

- [ServiceWorkerRegistration.sync](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/sync) *[read-only]*
  - : Returns a reference to the [SyncManager](https://developer.mozilla.org/en-US/docs/Web/API/SyncManager) interface for registering tasks to run once the device has network connectivity.
- [sync](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/sync_event) event
  - : An event handler fired whenever a [sync](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/sync_event) event occurs. This happens as soon as the network becomes available.

## Examples

The following examples show how to use the interface.

### Requesting a background sync

The following asynchronous function registers a background sync from a browsing context:

```js
async function syncMessagesLater() {
  const registration = await navigator.serviceWorker.ready;
  try {
    await registration.sync.register("sync-messages");
  } catch {
    console.log("Background Sync could not be registered!");
  }
}
```

### Verifying a background sync by Tag

This code checks to see if a background sync task with a given tag is registered.

```js
navigator.serviceWorker.ready.then((registration) => {
  registration.sync.getTags().then((tags) => {
    if (tags.includes("sync-messages")) {
      console.log("Messages sync already requested");
    }
  });
});
```

### Listening for a background sync within a Service Worker

The following example shows how to respond to a background sync event in the service worker.

```js
self.addEventListener("sync", (event) => {
  if (event.tag === "sync-messages") {
    event.waitUntil(sendOutboxMessages());
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Background_Synchronization_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Background_Synchronization_API)

## See also

- [Introducing Background Sync](https://developer.chrome.com/blog/background-sync/)

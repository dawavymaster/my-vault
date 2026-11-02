---
title: MDN — Web Periodic Background Synchronization API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Web_Periodic_Background_Synchronization_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 02e99fb4aaa732f14363ca2ad1ad98f993ab6a212ef56d53dcddea02d821e3ff
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 485
upstream_status:
- experimental
---

# MDN — Web Periodic Background Synchronization API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PeriodicSyncEvent](Web-API-PeriodicSyncEvent--12edcdb46c.md) · [PeriodicSyncManager](Web-API-PeriodicSyncManager--39a504b4a1.md) · [Permissions API](Web-API-Permissions_API--f6a5cf408a.md) · [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) · [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md) · [Installing and uninstalling web apps](../web-progressive_web_apps/Web-Progressive_web_apps-Guides-Installing--4299132f6c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Web_Periodic_Background_Synchronization_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_periodic_background_synchronization_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_periodic_background_synchronization_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.PeriodicSyncManager', 'api.ServiceWorkerGlobalScope.periodicsync_event']`
- spec-urls: `https://wicg.github.io/periodic-background-sync/`

## Reference text

[MDN DefaultAPISidebar — Periodic Background Sync](https://developer.mozilla.org/en-US/docs/Web/API/Web_Periodic_Background_Synchronization_API)*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Web_Periodic_Background_Synchronization_API)*[worker availability: see upstream page]*

The **Web Periodic Background Synchronization API** provides a way to register tasks to be run in a [service worker](https://developer.mozilla.org/en-US/docs/Web/API/Service%20Worker%20API) at periodic intervals with network connectivity. These tasks are referred to as periodic background sync requests.

## Concepts and Usage

The Periodic Background Sync API allows web applications to alert their service worker to make any updates, at a periodic time interval. Uses may include fetching latest content while a device is connected to Wi-Fi, or allowing background updates to an application.

The minimum time interval is set when the API is invoked; however the user agent might also take into account other factors which affect when the service worker receives the event. For instance previous website engagement, or connection to a known network.

The [PeriodicSyncManager](Web-API-PeriodicSyncManager--39a504b4a1.md) interface is available through [ServiceWorkerRegistration.periodicSync](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/periodicSync). A unique tag identifier is set to 'name' the sync event, which can then be listened for within the [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) script. Once the event is received you can then run any functionality available, such as updating caches or fetching new resources.

As this API relies on service workers, functionality provided by this API is only available in a secure context.

## Interfaces

- [PeriodicSyncManager](Web-API-PeriodicSyncManager--39a504b4a1.md) *[experimental]*
  - : Registers tasks to be run in a service worker at periodic intervals with network connectivity. These tasks are referred to as periodic background sync requests.
- [PeriodicSyncEvent](Web-API-PeriodicSyncEvent--12edcdb46c.md) *[experimental]*
  - : Represents a synchronization event, sent to the [global scope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md) of a [ServiceWorker](https://developer.mozilla.org/en-US/docs/Web/API/Service%20Worker%20API). It provides a way to run tasks in the service worker with network connectivity.

### Extensions to other interfaces

The following additions to the [Service Worker API](https://developer.mozilla.org/en-US/docs/Web/API/Service%20Worker%20API) are specified in the Periodic Background Sync specification to provide an entry point for using Periodic Background Sync.

- [ServiceWorkerRegistration.periodicSync](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/periodicSync) *[read-only]* *[experimental]*
  - : Returns a reference to the [PeriodicSyncManager](Web-API-PeriodicSyncManager--39a504b4a1.md) interface for registering tasks to run at specific intervals.
- [periodicsync](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/periodicsync_event) event *[experimental]*
  - : Occurs at periodic intervals, which were specified when registering a [PeriodicSyncManager](Web-API-PeriodicSyncManager--39a504b4a1.md).

## Security considerations

Access to periodic background sync is controlled by the `periodic-background-sync` permission.
You can use the [Permissions API](Web-API-Permissions_API--f6a5cf408a.md) to check whether this permission is granted:

```js
const status = await navigator.permissions.query({
  name: "periodic-background-sync",
});
```

In Chrome, the permission is granted only to an [installed web app](../web-progressive_web_apps/Web-Progressive_web_apps-Guides-Installing--4299132f6c.md) that has been launched as a separate application.
Chrome also uses the [site's engagement score](https://developer.chrome.com/docs/capabilities/periodic-background-sync#getting_user_engagement_right) to determine whether and how often to fire periodic sync events.

## Examples

The following examples show how to use the interface.

### Requesting a Periodic Background Sync

The following asynchronous function registers a periodic background sync at a minimum interval of one day from a browsing context:

```js
async function registerPeriodicNewsCheck() {
  const registration = await navigator.serviceWorker.ready;
  try {
    await registration.periodicSync.register("get-latest-news", {
      minInterval: 24 * 60 * 60 * 1000,
    });
  } catch {
    console.log("Periodic Sync could not be registered!");
  }
}
```

### Verifying a Background Periodic Sync by Tag

This code checks to see if a Periodic Background Sync task with a given tag is registered.

```js
navigator.serviceWorker.ready.then((registration) => {
  registration.periodicSync.getTags().then((tags) => {
    if (tags.includes("get-latest-news")) skipDownloadingLatestNewsOnPageLoad();
  });
});
```

### Removing a Periodic Background Sync Task

The following code removes a Periodic Background Sync task to stop articles syncing in the background.

```js
navigator.serviceWorker.ready.then((registration) => {
  registration.periodicSync.unregister("get-latest-news");
});
```

### Listening for a Periodic Background Sync within a Service Worker

The following example shows how to respond to a periodic sync event in the service worker.

```js
self.addEventListener("periodicsync", (event) => {
  if (event.tag === "get-latest-news") {
    event.waitUntil(fetchAndCacheLatestNews());
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_Periodic_Background_Synchronization_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_Periodic_Background_Synchronization_API)

## See also

- [An article on using Periodic Background Sync](https://developer.chrome.com/docs/capabilities/periodic-background-sync)

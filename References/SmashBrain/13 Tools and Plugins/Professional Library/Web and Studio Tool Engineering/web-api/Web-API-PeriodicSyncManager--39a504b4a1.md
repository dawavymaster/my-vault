---
title: MDN — PeriodicSyncManager
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PeriodicSyncManager
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b6c940ce573cd707924d825bf8840264d92fcb39fb9f116962cc1d7207934e20
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 196
upstream_status:
- experimental
---

# MDN — PeriodicSyncManager

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PeriodicSyncManager: register() method](Web-API-PeriodicSyncManager-register--5e467d1d82.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PeriodicSyncManager) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/periodicsyncmanager/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/periodicsyncmanager/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PeriodicSyncManager`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PeriodicSyncManager)*[worker availability: see upstream page]*

The **`PeriodicSyncManager`** interface of the [Web Periodic Background Synchronization API](https://developer.mozilla.org/en-US/docs/Web/API/Web%20Periodic%20Background%20Synchronization%20API) provides a way to register tasks to be run in a service worker at periodic intervals with network connectivity. These tasks are referred to as periodic background sync requests. Access `PeriodicSyncManager` through the [ServiceWorkerRegistration.periodicSync](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/periodicSync).

## Instance properties

None.

## Instance methods

- [PeriodicSyncManager.register()](Web-API-PeriodicSyncManager-register--5e467d1d82.md) *[experimental]*
  - : Registers a periodic sync request with the browser with the specified tag and options. Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when the registration completes.
- [PeriodicSyncManager.getTags()](https://developer.mozilla.org/en-US/docs/Web/API/PeriodicSyncManager/getTags) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a list of [strings](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) representing the tags that are currently registered for periodic syncing.
- [PeriodicSyncManager.unregister()](https://developer.mozilla.org/en-US/docs/Web/API/PeriodicSyncManager/unregister) *[experimental]*
  - : Unregisters the periodic sync request corresponding to the specified tag and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when unregistration completes.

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

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PeriodicSyncManager)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PeriodicSyncManager)

## See also

- [Richer offline experiences with the Periodic Background Sync API](https://developer.chrome.com/docs/capabilities/periodic-background-sync)

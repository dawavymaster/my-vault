---
title: MDN — PeriodicSyncEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PeriodicSyncEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7ea5f1de043ab14983ea8c77044faf6c5fefeea923901d279f12a73733c34d07
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 162
upstream_status:
- experimental
---

# MDN — PeriodicSyncEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ExtendableEvent](Web-API-ExtendableEvent--b4c2dd5e83.md) · [PeriodicSyncManager: register() method](Web-API-PeriodicSyncManager-register--5e467d1d82.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PeriodicSyncEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/periodicsyncevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/periodicsyncevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PeriodicSyncEvent`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PeriodicSyncEvent)*[worker availability: see upstream page]*

The **`PeriodicSyncEvent`** interface of the [Web Periodic Background Synchronization API](https://developer.mozilla.org/en-US/docs/Web/API/Web%20Periodic%20Background%20Synchronization%20API) provides a way to run tasks in the service worker with network connectivity.

An instance of this event is passed to the [periodicsync](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/periodicsync_event) handler. This happens periodically, at an interval greater than or equal to that set in the [PeriodicSyncManager.register()](Web-API-PeriodicSyncManager-register--5e467d1d82.md) method. Other implementation-specific factors such as the user's engagement with the site decide the actual interval.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PeriodicSyncEvent)

## Constructor

- [PeriodicSyncEvent()](https://developer.mozilla.org/en-US/docs/Web/API/PeriodicSyncEvent/PeriodicSyncEvent) *[experimental]*
  - : Creates a new `PeriodicSyncEvent` object. This constructor is not typically used. The browser creates these objects itself and provides them to [onperiodicsync](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/periodicsync_event) callback.

## Instance properties

_Inherits properties from its parent, [ExtendableEvent](Web-API-ExtendableEvent--b4c2dd5e83.md)._

- [PeriodicSyncEvent.tag](https://developer.mozilla.org/en-US/docs/Web/API/PeriodicSyncEvent/tag) *[read-only]* *[experimental]*
  - : Returns the developer-defined identifier for this `PeriodicSyncEvent`. Multiple tags can be used by the web app to run different periodic tasks at different frequencies.

## Instance methods

_Inherits methods from its parent, [ExtendableEvent](Web-API-ExtendableEvent--b4c2dd5e83.md)._

## Examples

The following example shows how to respond to a periodic sync event in the service worker.

```js
self.addEventListener("periodicsync", (event) => {
  if (event.tag === "get-latest-news") {
    event.waitUntil(fetchAndCacheLatestNews());
  }
});
```

`fetchAndCacheLatestNews` is a developer defined function.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PeriodicSyncEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PeriodicSyncEvent)

## See also

- [Richer offline experiences with the Periodic Background Sync API](https://developer.chrome.com/docs/capabilities/periodic-background-sync)

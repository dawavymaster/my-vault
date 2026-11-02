---
title: 'MDN — CacheStorage: keys() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage/keys
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4485bd4820c58270d2e25ff1b27b9214907be74b62d99dbb1e7f9dab6f75dc8c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 167
---

# MDN — CacheStorage: keys() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cache](Web-API-Cache--8ee2b05d75.md) · [CacheStorage](Web-API-CacheStorage--e131246ef0.md) · [CacheStorage: delete() method](Web-API-CacheStorage-delete--4e7bb57818.md) · [ExtendableEvent: waitUntil() method](Web-API-ExtendableEvent-waitUntil--a90188e257.md) · [Using Service Workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage/keys) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cachestorage/keys/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cachestorage/keys/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CacheStorage.keys`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`keys()`** method of the [CacheStorage](Web-API-CacheStorage--e131246ef0.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that will resolve with an array containing strings corresponding to all of the named [Cache](Web-API-Cache--8ee2b05d75.md) objects tracked by the [CacheStorage](Web-API-CacheStorage--e131246ef0.md) object in the order they were created.
Use this method to iterate over a list of all [Cache](Web-API-Cache--8ee2b05d75.md) objects.

You can access `CacheStorage` through the [Window.caches](https://developer.mozilla.org/en-US/docs/Web/API/Window/caches) property in windows or through the [WorkerGlobalScope.caches](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/caches) property in workers.

## Syntax

```js-nolint
keys()
```

### Parameters

None.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an array of the [Cache](Web-API-Cache--8ee2b05d75.md) names inside the [CacheStorage](Web-API-CacheStorage--e131246ef0.md) object.

## Examples

In this code snippet we wait for an [activate](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/activate_event) event, and then run a [waitUntil()](Web-API-ExtendableEvent-waitUntil--a90188e257.md) block that clears up any old, unused caches before a new service worker is activated.
Here we have an allowlist containing the names of the caches we want to keep (`cacheAllowlist`).
We return the keys of the caches in the [CacheStorage](Web-API-CacheStorage--e131246ef0.md) object using `keys()`, then check each key to see if it is in the allowlist.
If not, we delete it using [CacheStorage.delete()](Web-API-CacheStorage-delete--4e7bb57818.md).

```js
this.addEventListener("activate", (event) => {
  const cacheAllowlist = ["v2"];

  event.waitUntil(
    caches.keys().then((keyList) =>
      Promise.all(
        keyList.map((key) => {
          if (!cacheAllowlist.includes(key)) {
            return caches.delete(key);
          }
          return undefined;
        }),
      ),
    ),
  );
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage/keys)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage/keys)

## See also

- [Using Service Workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md)
- [Cache](Web-API-Cache--8ee2b05d75.md)
- [Window.caches](https://developer.mozilla.org/en-US/docs/Web/API/Window/caches) and [WorkerGlobalScope.caches](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/caches)

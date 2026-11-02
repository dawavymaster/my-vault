---
title: MDN — CacheStorage
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9a70c1ccebf7998733b24ec034017ff188b0728c760cfb5ce1988a128c0a07bd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 527
---

# MDN — CacheStorage

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cache](Web-API-Cache--8ee2b05d75.md) · [Cache: addAll() method](Web-API-Cache-addAll--17c9a4a0d0.md) · [Cache: match() method](Web-API-Cache-match--2b3b1d5b98.md) · [Cache: put() method](Web-API-Cache-put--bfd9b06353.md) · [CacheStorage: delete() method](Web-API-CacheStorage-delete--4e7bb57818.md) · [CacheStorage: keys() method](Web-API-CacheStorage-keys--d2ed1ba7fd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cachestorage/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cachestorage/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CacheStorage`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`CacheStorage`** interface represents the storage for [Cache](Web-API-Cache--8ee2b05d75.md) objects.

The interface:

- Provides a master directory of all the named caches that can be accessed by a [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) or other type of worker or [window](Web-API-Window--0813be973f.md) scope (you're not limited to only using it with service workers).
- Maintains a mapping of string names to corresponding [Cache](Web-API-Cache--8ee2b05d75.md) objects.

Use [CacheStorage.open()](https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage/open) to obtain a [Cache](Web-API-Cache--8ee2b05d75.md) instance.

Use [CacheStorage.match()](Web-API-CacheStorage-match--bc51398c12.md) to check if a given [Request](Web-API-Request--770242b0f7.md) is a key in any of the [Cache](Web-API-Cache--8ee2b05d75.md) objects that the `CacheStorage` object tracks.

You can access `CacheStorage` through the [Window.caches](https://developer.mozilla.org/en-US/docs/Web/API/Window/caches) property in windows or through the [WorkerGlobalScope.caches](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/caches) property in workers.

> [!NOTE]
> `CacheStorage` always rejects with a `SecurityError` on untrusted origins (i.e., those that aren't using HTTPS, although this definition will likely become more complex in the future.) When testing on Firefox, you can get around this by checking the **Enable Service Workers over HTTP (when toolbox is open)** option in the Firefox DevTools options/gear menu. Furthermore, because `CacheStorage` requires file-system access, it may be unavailable in private mode in Firefox.

> [!NOTE]
> [CacheStorage.match()](Web-API-CacheStorage-match--bc51398c12.md) is a convenience method. Equivalent functionality to match a cache entry can be implemented by returning an array of cache names from [CacheStorage.keys()](Web-API-CacheStorage-keys--d2ed1ba7fd.md), opening each cache with [CacheStorage.open()](https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage/open), and matching the one you want with [Cache.match()](Web-API-Cache-match--2b3b1d5b98.md).

## Instance methods

- [CacheStorage.match()](Web-API-CacheStorage-match--bc51398c12.md)
  - : Checks if a given [Request](Web-API-Request--770242b0f7.md) is a key in any of the [Cache](Web-API-Cache--8ee2b05d75.md) objects that the `CacheStorage` object tracks, and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to that match.
- [CacheStorage.has()](https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage/has)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to `true` if a [Cache](Web-API-Cache--8ee2b05d75.md) object matching the `cacheName` exists.
- [CacheStorage.open()](https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage/open)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to the [Cache](Web-API-Cache--8ee2b05d75.md) object matching the `cacheName` (a new cache is created if it doesn't already exist.)
- [CacheStorage.delete()](Web-API-CacheStorage-delete--4e7bb57818.md)
  - : Finds the [Cache](Web-API-Cache--8ee2b05d75.md) object matching the `cacheName`, and if found, deletes the [Cache](Web-API-Cache--8ee2b05d75.md) object and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to `true`. If no [Cache](Web-API-Cache--8ee2b05d75.md) object is found, it resolves to `false`.
- [CacheStorage.keys()](Web-API-CacheStorage-keys--d2ed1ba7fd.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that will resolve with an array containing strings corresponding to all of the named [Cache](Web-API-Cache--8ee2b05d75.md) objects tracked by the `CacheStorage`. Use this method to iterate over a list of all the [Cache](Web-API-Cache--8ee2b05d75.md) objects.

## Examples

This code snippet is from the MDN [simple service worker example](https://github.com/mdn/dom-examples/tree/main/service-worker/simple-service-worker) (see [simple service worker running live](https://bncb2v.csb.app/).)
This service worker script waits for an [install](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/install_event) event to fire, then runs [waitUntil](Web-API-ExtendableEvent-waitUntil--a90188e257.md) to handle the install process for the app. This consists of calling [CacheStorage.open](https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage/open) to create a new cache, then using [Cache.addAll](Web-API-Cache-addAll--17c9a4a0d0.md) to add a series of assets to it.

In the second code block, we wait for a [FetchEvent](Web-API-FetchEvent--91be10df86.md) to fire. We construct a custom response like so:

1. Check whether a match for the request is found in the CacheStorage. If so, serve that.
2. If not, fetch the request from the network, then also open the cache created in the first block and add a clone of the request to it using [Cache.put](Web-API-Cache-put--bfd9b06353.md) (`cache.put(event.request, response.clone())`.)
3. If this fails (e.g., because the network is down), return a fallback response.

Finally, return whatever the custom response ended up being equal to, using [FetchEvent.respondWith](Web-API-FetchEvent-respondWith--2b40a27dff.md).

```js
self.addEventListener("install", (event) => {
  event.waitUntil(
    caches
      .open("v1")
      .then((cache) =>
        cache.addAll([
          "/",
          "/index.html",
          "/style.css",
          "/app.js",
          "/image-list.js",
          "/star-wars-logo.jpg",
          "/gallery/bountyHunters.jpg",
          "/gallery/myLittleVader.jpg",
          "/gallery/snowTroopers.jpg",
        ]),
      ),
  );
});

self.addEventListener("fetch", (event) => {
  event.respondWith(
    caches.match(event.request).then((response) => {
      // caches.match() always resolves
      // but in case of success response will have value
      if (response !== undefined) {
        return response;
      }
      return fetch(event.request)
        .then((response) => {
          // response may be used only once
          // we need to save clone to put one copy in cache
          // and serve second one
          let responseClone = response.clone();

          caches
            .open("v1")
            .then((cache) => cache.put(event.request, responseClone));
          return response;
        })
        .catch(() => caches.match("/gallery/myLittleVader.jpg"));
    }),
  );
});
```

This snippet shows how the API can be used outside of a service worker context, and uses the `await` operator for much more readable code.

```js
// Try to get data from the cache, but fall back to fetching it live.
async function getData() {
  const cacheVersion = 1;
  const cacheName = `myapp-${cacheVersion}`;
  const url = "https://jsonplaceholder.typicode.com/todos/1";
  let cachedData = await getCachedData(cacheName, url);

  if (cachedData) {
    console.log("Retrieved cached data");
    return cachedData;
  }

  console.log("Fetching fresh data");

  const cacheStorage = await caches.open(cacheName);
  await cacheStorage.add(url);
  cachedData = await getCachedData(cacheName, url);
  await deleteOldCaches(cacheName);

  return cachedData;
}

// Get data from the cache.
async function getCachedData(cacheName, url) {
  const cacheStorage = await caches.open(cacheName);
  const cachedResponse = await cacheStorage.match(url);

  if (!cachedResponse || !cachedResponse.ok) {
    return false;
  }

  return await cachedResponse.json();
}

// Delete any old caches to respect user's disk space.
async function deleteOldCaches(currentCache) {
  const keys = await caches.keys();

  for (const key of keys) {
    const isOurCache = key.startsWith("myapp-");
    if (currentCache === key || !isOurCache) {
      continue;
    }
    caches.delete(key);
  }
}

try {
  const data = await getData();
  console.log({ data });
} catch (error) {
  console.error({ error });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage)

## See also

- [Using Service Workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md)
- [Cache](Web-API-Cache--8ee2b05d75.md)
- [Window.caches](https://developer.mozilla.org/en-US/docs/Web/API/Window/caches) and [WorkerGlobalScope.caches](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/caches)
- [Private Browsing / Incognito modes](Web-API-Web_Storage_API--76be8558d5.md)

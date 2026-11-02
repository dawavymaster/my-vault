---
title: 'MDN — CacheStorage: delete() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage/delete
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8669ccfd8f1a8121ac5859852dea7feaf7a8c822c71f2b8b1a9ac85705c78898
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 167
---

# MDN — CacheStorage: delete() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cache](Web-API-Cache--8ee2b05d75.md) · [CacheStorage](Web-API-CacheStorage--e131246ef0.md) · [CacheStorage: keys() method](Web-API-CacheStorage-keys--d2ed1ba7fd.md) · [ExtendableEvent: waitUntil() method](Web-API-ExtendableEvent-waitUntil--a90188e257.md) · [Using Service Workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage/delete) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cachestorage/delete/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cachestorage/delete/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CacheStorage.delete`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`delete()`** method of the [CacheStorage](Web-API-CacheStorage--e131246ef0.md) interface finds the [Cache](Web-API-Cache--8ee2b05d75.md) object matching the `cacheName`, and if found, deletes the [Cache](Web-API-Cache--8ee2b05d75.md) object and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to `true`.
If no [Cache](Web-API-Cache--8ee2b05d75.md) object is found, it resolves to `false`.

You can access `CacheStorage` through the [Window.caches](https://developer.mozilla.org/en-US/docs/Web/API/Window/caches) property in windows or through the [WorkerGlobalScope.caches](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/caches) property in workers.

## Syntax

```js-nolint
delete(cacheName)
```

### Parameters

- `cacheName`
  - : The name of the cache you want to delete.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to `true` if the [Cache](Web-API-Cache--8ee2b05d75.md)
object is found and deleted, and `false` otherwise.

## Examples

In this code snippet we wait for an activate event, and then run a
[waitUntil()](Web-API-ExtendableEvent-waitUntil--a90188e257.md) block that clears up any old,
unused caches before a new service worker is activated. Here we have an array of cache
names we want to keep (`cachesToKeep`). We return the keys of the caches in
the [CacheStorage](Web-API-CacheStorage--e131246ef0.md) object using [CacheStorage.keys](Web-API-CacheStorage-keys--d2ed1ba7fd.md), then
check each key to see if it is in the array. If not, we delete it using
`delete()`.

```js
this.addEventListener("activate", (event) => {
  const cachesToKeep = ["v2"];

  event.waitUntil(
    caches.keys().then((keyList) =>
      Promise.all(
        keyList.map((key) => {
          if (!cachesToKeep.includes(key)) {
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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage/delete)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage/delete)

## See also

- [Using Service Workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md)
- [Cache](Web-API-Cache--8ee2b05d75.md)
- [Window.caches](https://developer.mozilla.org/en-US/docs/Web/API/Window/caches) and [WorkerGlobalScope.caches](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/caches)

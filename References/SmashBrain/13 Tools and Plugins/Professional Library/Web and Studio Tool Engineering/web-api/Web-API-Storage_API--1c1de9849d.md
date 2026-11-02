---
title: MDN — Storage API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Storage_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fb252084b0b1d97723f180f2a8d5e2cddf33f1f555307db29c242a1b402de768
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 876
---

# MDN — Storage API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [Cache](Web-API-Cache--8ee2b05d75.md) · [IndexedDB API](Web-API-IndexedDB_API--e275a22abb.md) · [Permissions API](Web-API-Permissions_API--f6a5cf408a.md) · [Using the Permissions API](Web-API-Permissions_API-Using_the_Permissions_API--7632e44b66.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Storage_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/storage_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/storage_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.StorageManager`

## Reference text

*[secure context required]*[MDN DefaultAPISidebar — Storage](https://developer.mozilla.org/en-US/docs/Web/API/Storage_API) *[worker availability: see upstream page]*

The [Storage Standard](https://storage.spec.whatwg.org/) defines a shared storage system designed to be used by all APIs and technologies that websites can use to store data in a user's browser.

The data stored for a website which is managed by the Storage Standard usually includes [IndexedDB databases](Web-API-IndexedDB_API--e275a22abb.md) and [Cache API data](Web-API-Cache--8ee2b05d75.md), but may include other kind of site-accessible data such as [Web Storage API data](Web-API-Web_Storage_API--76be8558d5.md).

The Storage API gives websites the ability to find out how much space they can use, how much they are already using, and even control whether or not they need to be alerted before the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) disposes of data in order to make room for other things.

This article gives an overview of the way user agents store and maintain websites' data. For more information about storage limits and eviction, see [Browser storage quotas and eviction criteria](Web-API-Storage_API-Storage_quotas_and_eviction_criteria--63c478bdb4.md).

This article also gives an overview of the [StorageManager](https://developer.mozilla.org/en-US/docs/Web/API/StorageManager) interface used to estimate available storage for a site.

## Concepts and usage

### Storage buckets

The storage system described by the Storage Standard, where site data is stored, usually consists of a single _bucket_ for each [origin](../glossary/Glossary-Origin--63ebd9f4a6.md).

In essence, every website has its own storage space into which its data gets placed. In some cases however, user agents may decide to store a single origin's data in multiple different buckets, for example when this origin is embedded in different third-party origins.

To learn more, see [How do browsers separate data from different websites?](Web-API-Storage_API-Storage_quotas_and_eviction_criteria--63c478bdb4.md)

### Bucket modes

Each site storage bucket has a _mode_ that describes the data retention policy for that bucket. There are two modes:

- `"best-effort"`
  - : The user agent will try to retain the data contained in the bucket for as long as it can, _but will not warn users_ if storage space runs low and it becomes necessary to clear the bucket in order to relieve the storage pressure.
- `"persistent"`
  - : The user agent will retain the data as long as possible, clearing all `"best-effort"` buckets before considering clearing a bucket marked `"persistent"`. If it becomes necessary to consider clearing persistent buckets, the user agent will notify the user and provide a way to clear one or more persistent buckets as needed.

You can change an origin's storage bucket mode by using the [navigator.storage.persist()](https://developer.mozilla.org/en-US/docs/Web/API/StorageManager/persist) method, which requires the `"persistent-storage"` [user permission](Web-API-Permissions_API--f6a5cf408a.md).

```js
if (navigator.storage && navigator.storage.persist) {
  navigator.storage.persist().then((persistent) => {
    if (persistent) {
      console.log("Storage will not be cleared except by explicit user action");
    } else {
      console.log("Storage may be cleared by the UA under storage pressure.");
    }
  });
}
```

You can also use the [navigator.storage.persisted()](https://developer.mozilla.org/en-US/docs/Web/API/StorageManager/persisted) method to know whether an origin's storage is persistent or not:

```js
if (navigator.storage && navigator.storage.persist) {
  navigator.storage.persisted().then((persistent) => {
    if (persistent) {
      console.log("Storage will not be cleared except by explicit user action");
    } else {
      console.log("Storage may be cleared by the UA under storage pressure.");
    }
  });
}
```

To learn more, see [Does browser-stored data persist?](Web-API-Storage_API-Storage_quotas_and_eviction_criteria--63c478bdb4.md).

### Quotas and usage estimates

The user agent determines, using whatever mechanism it chooses, the maximum amount of storage a given site can use. This maximum is the origin's **quota**. The amount of this space which is in use by the site is called its **usage**. Both of these values are estimates; there are several reasons why they're not precise:

- User agents are encouraged to obscure the exact size of the data used by a given origin, to prevent these values from being used for [fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md) purposes.
- De-duplication, compression, and other methods to reduce the physical size of the stored data may be used.
- Quotas are conservative estimates of the space available for the origin's use, and should be less than the available space on the device to help prevent overruns.

To determine the estimated quota and usage values for a given origin, use the [navigator.storage.estimate()](Web-API-StorageManager-estimate--7f412b959f.md) method, which returns a promise that, when resolved, receives an object that contains these figures. For example:

```js
navigator.storage.estimate().then((estimate) => {
  // estimate.quota is the estimated quota
  // estimate.usage is the estimated number of bytes used
});
```

For more information about how much data an origin can store, see [How much data can be stored?](Web-API-Storage_API-Storage_quotas_and_eviction_criteria--63c478bdb4.md).

### Data eviction

Data eviction is the process by which a user agent deletes an origin's stored data. This can happen, for example, when the device used to store the data is running low on storage space.

When clearing the data stored by an origin, the origin's bucket is treated as a single entity. The entire data stored by this origin is cleared.

If a bucket is marked as `"persistent"`, the contents won't be cleared by the user agent without either the data's origin itself or the user specifically doing so. This includes scenarios such as the user selecting a "Clear Caches" or "Clear Recent History" option. The user will be asked specifically for permission to remove persistent site storage buckets.

To learn more, see [When is data evicted?](Web-API-Storage_API-Storage_quotas_and_eviction_criteria--63c478bdb4.md).

## Interfaces

- [StorageManager](https://developer.mozilla.org/en-US/docs/Web/API/StorageManager)
  - : Provides an interface for managing persistence permissions and estimating available storage.

### Extensions to other interfaces

- [Navigator.storage](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/storage) *[read-only]*
  - : Returns the singleton [StorageManager](https://developer.mozilla.org/en-US/docs/Web/API/StorageManager) object used for managing persistence permissions and estimating available storage on a site-by-site/app-by-app basis.
- [WorkerNavigator.storage](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/storage) *[read-only]*
  - : Returns a [StorageManager](https://developer.mozilla.org/en-US/docs/Web/API/StorageManager) interface for managing persistence permissions and estimating available storage.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Storage_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Storage_API)

## See also

- [Using the Permissions API](Web-API-Permissions_API-Using_the_Permissions_API--7632e44b66.md)
- [Storage for the web on web.dev](https://web.dev/articles/storage-for-the-web)
- [Persistent storage on web.dev](https://web.dev/articles/persistent-storage)
- [Chrome Web Storage and Quota Concepts](https://docs.google.com/document/d/19QemRTdIxYaJ4gkHYf2WWBNPbpuZQDNMpUVf8dQxj4U/edit)

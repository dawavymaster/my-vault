---
title: MDN — StorageAccessHandle
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/StorageAccessHandle
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2dbfe87100994c3432e52de1bc3e15941fd34669644341ff54393c90b727f24d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 188
---

# MDN — StorageAccessHandle

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BroadcastChannel](Web-API-BroadcastChannel--d8b5b393dd.md) · [CacheStorage](Web-API-CacheStorage--e131246ef0.md) · [Document: requestStorageAccess() method](Web-API-Document-requestStorageAccess--6d3e6d7b2d.md) · [FileSystemDirectoryHandle](Web-API-FileSystemDirectoryHandle--8944f9ac6b.md) · [IDBFactory](Web-API-IDBFactory--3e45feb387.md) · [SharedWorker](Web-API-SharedWorker--7e151cc5c5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/StorageAccessHandle) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/storageaccesshandle/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/storageaccesshandle/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.StorageAccessHandle`

## Reference text

The **`StorageAccessHandle`** interface represents access to [unpartitioned state](../web-privacy/Web-Privacy-Guides-State_Partitioning--0a27eccc67.md) granted by a call to [Document.requestStorageAccess()](Web-API-Document-requestStorageAccess--6d3e6d7b2d.md).

## Instance properties

- [StorageAccessHandle.sessionStorage](https://developer.mozilla.org/en-US/docs/Web/API/StorageAccessHandle/sessionStorage) *[read-only]*
  - : Returns an unpartitioned session [Storage](Web-API-Storage--c74e9baa70.md) object if access was granted.
- [StorageAccessHandle.localStorage](https://developer.mozilla.org/en-US/docs/Web/API/StorageAccessHandle/localStorage) *[read-only]*
  - : Returns an unpartitioned local [Storage](Web-API-Storage--c74e9baa70.md) object if access was granted.
- [StorageAccessHandle.indexedDB](https://developer.mozilla.org/en-US/docs/Web/API/StorageAccessHandle/indexedDB) *[read-only]*
  - : Returns an unpartitioned [IDBFactory](Web-API-IDBFactory--3e45feb387.md) object if access was granted.
- [StorageAccessHandle.locks](https://developer.mozilla.org/en-US/docs/Web/API/StorageAccessHandle/locks) *[read-only]*
  - : Returns an unpartitioned [LockManager](https://developer.mozilla.org/en-US/docs/Web/API/LockManager) object if access was granted.
- [StorageAccessHandle.caches](https://developer.mozilla.org/en-US/docs/Web/API/StorageAccessHandle/caches) *[read-only]*
  - : Returns an unpartitioned [CacheStorage](Web-API-CacheStorage--e131246ef0.md) object if access was granted.

## Instance methods

- [StorageAccessHandle.getDirectory()](https://developer.mozilla.org/en-US/docs/Web/API/StorageAccessHandle/getDirectory)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with an unpartitioned [FileSystemDirectoryHandle](Web-API-FileSystemDirectoryHandle--8944f9ac6b.md) object if access was granted, and rejects otherwise.
- [StorageAccessHandle.estimate()](https://developer.mozilla.org/en-US/docs/Web/API/StorageAccessHandle/estimate)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with an unpartitioned [StorageEstimate](Web-API-StorageManager-estimate--7f412b959f.md) object if access was granted, and rejects otherwise.
- [StorageAccessHandle.createObjectURL()](https://developer.mozilla.org/en-US/docs/Web/API/StorageAccessHandle/createObjectURL)
  - : Returns a string representing the unpartitioned blob storage url created if access was granted, and throws otherwise.
- [StorageAccessHandle.revokeObjectURL()](https://developer.mozilla.org/en-US/docs/Web/API/StorageAccessHandle/revokeObjectURL)
  - : Revokes the unpartitioned blob storage url passed in if access was granted, and throws otherwise.
- [StorageAccessHandle.BroadcastChannel()](https://developer.mozilla.org/en-US/docs/Web/API/StorageAccessHandle/BroadcastChannel)
  - : Returns the unpartitioned [BroadcastChannel](Web-API-BroadcastChannel--d8b5b393dd.md) created if access was granted, and throws otherwise.
- [StorageAccessHandle.SharedWorker()](https://developer.mozilla.org/en-US/docs/Web/API/StorageAccessHandle/SharedWorker)
  - : Returns the unpartitioned [SharedWorker](Web-API-SharedWorker--7e151cc5c5.md) created if access was granted, and throws otherwise.

## Example

```js
document.requestStorageAccess({ localStorage: true }).then(
  (handle) => {
    console.log("localStorage access granted");
    handle.localStorage.setItem("foo", "bar");
  },
  () => {
    console.log("localStorage access denied");
  },
);
```

> [!NOTE]
> See [Using the Storage Access API](Web-API-Storage_Access_API-Using--207b45cee0.md) for a more complete example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/StorageAccessHandle)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/StorageAccessHandle)

## See also

- [Document.requestStorageAccess()](Web-API-Document-requestStorageAccess--6d3e6d7b2d.md)
- [Using the Storage Access API](Web-API-Storage_Access_API-Using--207b45cee0.md)

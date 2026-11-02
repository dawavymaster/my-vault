---
title: 'MDN — FileSystemSyncAccessHandle: truncate() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FileSystemSyncAccessHandle/truncate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 24180e2ee0d5cee567714d454e8a784a6e4c3832470d729eb9a8c71f5ab52215
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 165
---

# MDN — FileSystemSyncAccessHandle: truncate() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [FileSystemSyncAccessHandle](Web-API-FileSystemSyncAccessHandle--3abf7f3c97.md) · [FileSystemSyncAccessHandle: close() method](Web-API-FileSystemSyncAccessHandle-close--05cde03a42.md) · [FileSystemSyncAccessHandle: flush() method](Web-API-FileSystemSyncAccessHandle-flush--48602e0ce8.md) · [FileSystemSyncAccessHandle: getSize() method](Web-API-FileSystemSyncAccessHandle-getSize--33789df27f.md) · [File System API](Web-API-File_System_API--ad68eb0532.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemSyncAccessHandle/truncate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemsyncaccesshandle/truncate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemsyncaccesshandle/truncate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.FileSystemSyncAccessHandle.truncate`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`truncate()`** method of the
[FileSystemSyncAccessHandle](Web-API-FileSystemSyncAccessHandle--3abf7f3c97.md) interface resizes the file associated with the handle to a specified number of bytes.

> [!NOTE]
> In earlier versions of the spec, [close()](Web-API-FileSystemSyncAccessHandle-close--05cde03a42.md), [flush()](Web-API-FileSystemSyncAccessHandle-flush--48602e0ce8.md), [getSize()](Web-API-FileSystemSyncAccessHandle-getSize--33789df27f.md), and `truncate()` were wrongly specified as asynchronous methods, and older versions of some browsers implement them in this way. However, all current browsers that support these methods implement them as synchronous methods.

## Syntax

```js-nolint
truncate(newSize)
```

### Parameters

- `newSize`
  - : The number of bytes to resize the file to.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the associated access handle is already closed, or if the modification of the file's binary data otherwise fails.
- [QuotaExceededError](https://developer.mozilla.org/en-US/docs/Web/API/QuotaExceededError)
  - : Thrown if the `newSize` is larger than the original size of the file, and exceeds the browser's [storage quota](Web-API-Storage_API-Storage_quotas_and_eviction_criteria--63c478bdb4.md).
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the underlying file system does not support setting the file size to the new size.

## Examples

```js
async function truncateFile() {
  // Get handle to draft file
  const root = await navigator.storage.getDirectory();
  const draftHandle = await root.getFileHandle("draft.txt", { create: true });
  // Get sync access handle
  const accessHandle = await draftHandle.createSyncAccessHandle();

  // Truncate the file to 0 bytes
  accessHandle.truncate(0);

  // Persist changes to disk.
  accessHandle.flush();

  // Always close FileSystemSyncAccessHandle if done.
  accessHandle.close();
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemSyncAccessHandle/truncate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemSyncAccessHandle/truncate)

## See also

- [File System API](Web-API-File_System_API--ad68eb0532.md)
- [The File System Access API: simplifying access to local files](https://developer.chrome.com/docs/capabilities/web-apis/file-system-access)

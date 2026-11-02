---
title: 'MDN — FileSystemEntry: getParent() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FileSystemEntry/getParent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3135e9d7008a527b4cab819af5f48f182c178327f23d84b53b3975e61e5d9d81
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 234
---

# MDN — FileSystemEntry: getParent() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md) · [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md) · [File and Directory Entries API](Web-API-File_and_Directory_Entries_API--41e40f50c8.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemEntry/getParent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystementry/getparent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystementry/getparent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.FileSystemEntry.getParent`

## Reference text

The [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md) interface's method
**`getParent()`** obtains a
[FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md).

## Syntax

```js-nolint
getParent(successCallback, errorCallback)
getParent(successCallback)
```

### Parameters

- `successCallback`
  - : A function which is called when the parent directory entry has been retrieved. The
    callback receives a single input parameter: a [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md)
    object representing the parent directory. The parent of the root directory is
    considered to be the root directory, itself, so be sure to watch for that.
- `errorCallback` *[optional]*
  - : An optional callback which is executed if an error occurs. There's a single
    parameter: a [DOMException](Web-API-DOMException--e2b088cb9e.md) describing what went wrong.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `DOMException.INVALID_STATE_ERR`
  - : The operation failed because the file system's state doesn't permit it. This can
    happen, for example, if the file system's cached state differs from the actual state
    of the file system.
- `DOMException.NOT_FOUND_ERR`
  - : The specified path could not be found.
- `DOMException.SECURITY_ERR`
  - : Security restrictions prohibit obtaining the parent directory's information.

## Examples

This example renames the file specified by the variable `fileEntry` to
`"newname.html"`.

```js
fileEntry.getParent(
  (parent) => {
    fileEntry.moveTo(parent, "newname.html", (updatedEntry) => {
      console.log(`File ${fileEntry.name} renamed to newname.html.`);
    });
  },
  (error) => {
    console.error(
      `An error occurred: Unable to rename ${fileEntry.name} to newname.html.`,
    );
  },
);
```

This is accomplished by first obtaining a [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md)
object representing the directory the file is currently located in. Then
[moveTo()](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemEntry/moveTo) is used to rename the file within that
directory.

## Using promises

Currently, there isn't a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)-based version of this method. You can,
however, create a simple helper function to adapt it, like this:

```js
function getParentPromise(entry) {
  return new Promise((resolve, reject) => {
    entry.getParent(resolve, reject);
  });
}
```

A similar approach can be taken elsewhere in the File and Directory Entries API.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemEntry/getParent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemEntry/getParent)

## See also

- [File and Directory Entries API](Web-API-File_and_Directory_Entries_API--41e40f50c8.md)

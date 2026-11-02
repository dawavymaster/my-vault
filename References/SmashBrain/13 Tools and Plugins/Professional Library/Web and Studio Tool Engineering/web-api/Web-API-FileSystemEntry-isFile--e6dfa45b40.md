---
title: 'MDN — FileSystemEntry: isFile property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FileSystemEntry/isFile
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d4dc19e766a88210aeb4e6c08ba4b5abc4a1770b7e96bf9edba3442e6c6d6f41
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 154
---

# MDN — FileSystemEntry: isFile property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md) · [FileSystemEntry: isDirectory property](Web-API-FileSystemEntry-isDirectory--b248e55504.md) · [File and Directory Entries API](Web-API-File_and_Directory_Entries_API--41e40f50c8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemEntry/isFile) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystementry/isfile/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystementry/isfile/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.FileSystemEntry.isFile`

## Reference text

The read-only **`isFile`** property of
the [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md) interface is `true` if the entry
represents a file (meaning it's a [FileSystemFileEntry](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry)) and
`false` if it's not.

You can also use [isDirectory](Web-API-FileSystemEntry-isDirectory--b248e55504.md) to determine
if the entry is a directory.

> [!WARNING]
> You should not assume that any entry which isn't a file is a directory or vice versa.
> There are other types of file descriptors on many operating systems. Be sure to use
> both `isDirectory` and `isFile` as needed to ensure that the
> entry is something you know how to work with.

## Value

A Boolean indicating whether or not the [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md) is a file.

## Examples

This example shows how this property might be used to determine whether to process the
entry as a directory or file. If the entry is neither, an error handler is called with
an appropriate message.

```js
if (entry.isDirectory) {
  processSubdirectory(entry);
} else if (entry.isFile) {
  processFile(entry);
} else {
  displayErrorMessage("Unsupported file system entry specified.");
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemEntry/isFile)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemEntry/isFile)

## See also

- [File and Directory Entries API](Web-API-File_and_Directory_Entries_API--41e40f50c8.md)
- [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md)
- [FileSystemEntry.isDirectory](Web-API-FileSystemEntry-isDirectory--b248e55504.md)
- [FileSystemFileEntry](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry)

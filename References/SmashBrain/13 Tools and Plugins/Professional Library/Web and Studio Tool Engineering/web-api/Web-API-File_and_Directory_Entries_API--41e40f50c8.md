---
title: MDN — File and Directory Entries API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/File_and_Directory_Entries_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bf722692eacbd8047da66f45a487473e6a8d17fff6ab648e80a1c0aadf213650
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 568
---

# MDN — File and Directory Entries API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DataTransferItem: webkitGetAsEntry() method](Web-API-DataTransferItem-webkitGetAsEntry--7ddd7bd702.md) · [File](Web-API-File--8e419181af.md) · [FileSystem](Web-API-FileSystem--0da53eadf4.md) · [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md) · [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md) · [File API](Web-API-File_API--615531f1f5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/File_and_Directory_Entries_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/file_and_directory_entries_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/file_and_directory_entries_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.FileSystem`

## Reference text

[MDN DefaultAPISidebar — File and Directory Entries API](https://developer.mozilla.org/en-US/docs/Web/API/File_and_Directory_Entries_API)

The File and Directory Entries API provides a way to process directories and file lists provided by the user via a form input or a drag-and-drop operation. It is a more advanced version of the [File API](Web-API-File--8e419181af.md), which allows you to work with a single file. It was originally intended to support a full virtual file system, but now only supports read operations on user-provided data.

See [Relationship to other file-related APIs](Web-API-File_API--615531f1f5.md) for a comparison between this API, the [File System API](Web-API-File_System_API--ad68eb0532.md), and the [File API](Web-API-File_API--615531f1f5.md).

## Getting access to a file system

There are two ways to get access to file systems defined in the current specification draft:

- When handling a [drop](Web-API-HTMLElement-drop_event--1f422d5a9a.md) event for drag and drop, you can call [DataTransferItem.webkitGetAsEntry()](Web-API-DataTransferItem-webkitGetAsEntry--7ddd7bd702.md) to get the [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md) for a dropped item. If the result isn't `null`, then it's a dropped file or directory, and you can use file system calls to work with it.
- The [HTMLInputElement.webkitEntries](Web-API-HTMLInputElement-webkitEntries--b791cc3495.md) property lets you access the [FileSystemFileEntry](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry) objects for the currently selected files, but only if they are dragged-and-dropped onto the file chooser ([Firefox bug 1326031](https://bugzil.la/1326031)). If [HTMLInputElement.webkitdirectory](Web-API-HTMLInputElement-webkitdirectory--04d8841550.md) is `true`, the [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element is instead a directory picker, and you get [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md) objects for each selected directory.

## History

The original File System API was created to let browsers implement support for accessing a sandboxed virtual file system on the user's storage device. Work to standardize the specification was abandoned back in 2012, but by that point, Google Chrome included its own implementation of the API. Over time, a number of popular sites and Web applications came to use it, often without providing any means of falling back to standard APIs or even checking to be sure the API is available before using it. Mozilla instead opted to implement other APIs which can be used to solve many of the same problems, such as [IndexedDB](Web-API-IndexedDB_API--e275a22abb.md); see the blog post [Why no FileSystem API in Firefox?](https://hacks.mozilla.org/2012/07/why-no-filesystem-api-in-firefox/) for more insights.

As a result, a number of popular websites did not work properly on browsers other than Chrome. To resolve that, the features of Google's API for which consensus could be reached were standardized as the File and Directory Entries API, and this was then implemented in other browsers.

## Interfaces

The File and Directory Entries API includes the following interfaces:

- [FileSystem](Web-API-FileSystem--0da53eadf4.md)
  - : Represents a file system.
- [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md)
  - : The basic interface representing a single entry in a file system. This is implemented by other interfaces which represent files or directories.
- [FileSystemFileEntry](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry)
  - : Represents a single file in a file system.
- [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md)
  - : Represents a single directory in a file system.
- [FileSystemDirectoryReader](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryReader)
  - : Created by calling [FileSystemDirectoryEntry.createReader()](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryEntry/createReader), this interface provides the functionality which lets you read the contents of a directory.

### Extensions to other interfaces

- [DataTransferItem.webkitGetAsEntry()](Web-API-DataTransferItem-webkitGetAsEntry--7ddd7bd702.md)
  - : Returns an object based on [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md) representing the selected file's entry in its file system. This will generally be either a [FileSystemFileEntry](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry) or [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md) object.
- [File.webkitRelativePath](https://developer.mozilla.org/en-US/docs/Web/API/File/webkitRelativePath)
  - : Returns the path the URL of the `File` is relative to.
- [HTMLInputElement.webkitdirectory](Web-API-HTMLInputElement-webkitdirectory--04d8841550.md)
  - : A boolean that represents the [`webkitdirectory`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute. If `true`, the file-system-picker interface only accepts directories instead of files.
- [HTMLInputElement.webkitEntries](Web-API-HTMLInputElement-webkitEntries--b791cc3495.md)
  - : Describes the currently selected files or directories.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/File_and_Directory_Entries_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/File_and_Directory_Entries_API)

## See also

- [File API](Web-API-File_API--615531f1f5.md)
- [File System API](Web-API-File_System_API--ad68eb0532.md)

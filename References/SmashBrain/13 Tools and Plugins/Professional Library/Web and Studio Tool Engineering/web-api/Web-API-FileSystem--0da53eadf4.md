---
title: MDN — FileSystem
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FileSystem
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a68135d71f16b9afd07d53f51a82b3452c9b89adbca029e5aaff51efbb7406f7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 239
---

# MDN — FileSystem

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md) · [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md) · [File and Directory Entries API](Web-API-File_and_Directory_Entries_API--41e40f50c8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FileSystem) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystem/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystem/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.FileSystem`

## Reference text

The File and Directory Entries API interface **`FileSystem`** is used to represent a file system. These objects can be obtained from the [filesystem](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemEntry/filesystem) property on any file system entry. Some browsers offer additional APIs to create and manage file systems, such as Chrome's [requestFileSystem()](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestFileSystem) method.

This interface will not grant you access to the users' filesystem. Instead, you will have a "virtual drive" within the browser sandbox if you want to gain access to the users' file system, you need to invoke the user, for example by installing a Chrome extension. The relevant Chrome API can be found [in the Chrome developer docs](https://developer.chrome.com/docs/apps/reference/fileSystem).

## Basic concepts

There are two ways to get access to a `FileSystem` object:

1. You can directly ask for one representing a sandboxed file system created just for your web app directly by calling `window.requestFileSystem()`. If that call is successful, it executes a callback handler, which receives as a parameter a `FileSystem` object describing the file system.
2. You can get it from a file system entry object, through its [filesystem](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemEntry/filesystem) property.

## Instance properties

- [FileSystem.name](https://developer.mozilla.org/en-US/docs/Web/API/FileSystem/name) *[read-only]*
  - : A string representing the file system's name. This name is unique among the entire list of exposed file systems.
- [FileSystem.root](https://developer.mozilla.org/en-US/docs/Web/API/FileSystem/root) *[read-only]*
  - : A [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md) object which represents the file system's root directory. Through this object, you can gain access to all files and directories in the file system.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystem)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystem)

## See also

- [File and Directory Entries API](Web-API-File_and_Directory_Entries_API--41e40f50c8.md)
- [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md), [FileSystemFileEntry](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry), and [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md)

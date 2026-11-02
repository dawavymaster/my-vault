---
title: MDN — FileSystemEntry
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FileSystemEntry
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a6dde8c1b8fe937ddc9d0bb64605d6f0a26fa31429af8b8b3793016b2084492a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 487
---

# MDN — FileSystemEntry

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [FileSystem](Web-API-FileSystem--0da53eadf4.md) · [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md) · [FileSystemEntry: getParent() method](Web-API-FileSystemEntry-getParent--a044dd5ea3.md) · [FileSystemEntry: isDirectory property](Web-API-FileSystemEntry-isDirectory--b248e55504.md) · [FileSystemEntry: isFile property](Web-API-FileSystemEntry-isFile--e6dfa45b40.md) · [File and Directory Entries API](Web-API-File_and_Directory_Entries_API--41e40f50c8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemEntry) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystementry/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystementry/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.FileSystemEntry`

## Reference text

The **`FileSystemEntry`** interface of the File and Directory Entries API represents a single entry in a file system. The entry can be a file or a directory (directories are represented by the [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md) interface). It includes methods for working with files—including copying, moving, removing, and reading files—as well as information about a file it points to—including the file name and its path from the root to the entry.

## Basic concepts

You don't create `FileSystemEntry` objects directly. Instead, you will receive an object based on this interface through other APIs. This interface serves as a base class for the [FileSystemFileEntry](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry) and [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md) interfaces, which provide features specific to file system entries representing files and directories, respectively.

The `FileSystemEntry` interface includes methods that you would expect for manipulating files and directories, but it also includes a convenient method for obtaining the URL of the entry: [`toURL()`](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemEntry/toURL). It also introduces a new URL scheme: `filesystem:`.

You can use the `filesystem:` scheme on Google Chrome to see all the files and folders that are stored in the origin of your app. Just use `filesystem:` scheme for the root directory of the origin of the app. For example, if your app is in [`http://www.example.com`](https://www.example.com/), open `filesystem:http://www.example.com/temporary/` in a tab. Chrome shows a read-only list of all the files and folders stored the origin of your app.

### Example

To see an example of how `toURL()` works, see the [method description](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemEntry/toURL). The snippet below shows you how you can remove a file by name.

```js
// Taking care of the browser-specific prefixes.
window.requestFileSystem =
  window.requestFileSystem || window.webkitRequestFileSystem;

// …

// Opening a file system with temporary storage
window.requestFileSystem(
  TEMPORARY,
  1024 * 1024 /* 1MB */,
  (fs) => {
    fs.root.getFile(
      "log.txt",
      {},
      (fileEntry) => {
        fileEntry.remove(() => {
          console.log("File removed.");
        }, onError);
      },
      onError,
    );
  },
  onError,
);
```

## Instance properties

_This interface provides the following properties._

- [filesystem](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemEntry/filesystem) *[read-only]*
  - : A [FileSystem](Web-API-FileSystem--0da53eadf4.md) object representing the file system in which the entry is located.
- [fullPath](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemEntry/fullPath) *[read-only]*
  - : A string which provides the full, absolute path from the file system's root to the entry; it can also be thought of as a path which is relative to the root directory, prepended with a "/" character.
- [isDirectory](Web-API-FileSystemEntry-isDirectory--b248e55504.md) *[read-only]*
  - : A boolean value which is `true` if the entry represents a directory; otherwise, it's `false`.
- [isFile](Web-API-FileSystemEntry-isFile--e6dfa45b40.md) *[read-only]*
  - : A Boolean which is `true` if the entry represents a file. If it's not a file, this value is `false`.
- [name](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemEntry/name) *[read-only]*
  - : A string containing the name of the entry (the final part of the path, after the last "/" character).

## Instance methods

_This interface defines the following methods._

- [copyTo()](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemEntry/copyTo) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Copies the file or directory to a new location on the file system.
- [getMetadata()](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemEntry/getMetadata) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Obtains metadata about the file, such as its modification date and size.
- [getParent()](Web-API-FileSystemEntry-getParent--a044dd5ea3.md)
  - : Returns a [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md) representing the entry's parent directory.
- [moveTo()](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemEntry/moveTo) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Moves the file or directory to a new location on the file system, or renames the file or directory.
- [remove()](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemEntry/remove) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Removes the specified file or directory. You can only remove directories which are empty.
- [toURL()](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemEntry/toURL) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Creates and returns a URL which identifies the entry. This URL uses the URL scheme `"filesystem:"`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemEntry)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemEntry)

## See also

- [File and Directory Entries API](Web-API-File_and_Directory_Entries_API--41e40f50c8.md)
- [FileSystemFileEntry](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry) and [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md) are based on `FileSystemEntry`.

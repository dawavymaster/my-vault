---
title: MDN — DataTransferItem
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItem
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0bc110a033cd89b707c6e83349e98c5e671edd285646b79a064a91d23e88fe51
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 235
---

# MDN — DataTransferItem

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DataTransferItem: getAsFileSystemHandle() method](Web-API-DataTransferItem-getAsFileSystemHandle--225a374b57.md) · [DataTransferItem: kind property](Web-API-DataTransferItem-kind--2169206837.md) · [DataTransferItem: type property](Web-API-DataTransferItem-type--10d17ce891.md) · [DataTransferItem: webkitGetAsEntry() method](Web-API-DataTransferItem-webkitGetAsEntry--7ddd7bd702.md) · [DataTransferItemList](Web-API-DataTransferItemList--b272e7752f.md) · [DragEvent](Web-API-DragEvent--80a300d580.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItem) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/datatransferitem/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/datatransferitem/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.DataTransferItem`

## Reference text

The **`DataTransferItem`** object represents one drag data item. During a _drag operation_, each [DragEvent](Web-API-DragEvent--80a300d580.md) has a [dataTransfer](https://developer.mozilla.org/en-US/docs/Web/API/DragEvent/dataTransfer) property which contains a [list](Web-API-DataTransferItemList--b272e7752f.md) of drag data items. Each item in the list is a `DataTransferItem` object.

`DataTransferItem` was primarily designed for the [HTML Drag and Drop API](Web-API-HTML_Drag_and_Drop_API--71be6696d2.md), and is still specified in the HTML drag-and-drop section, but it is now also used by other APIs, such as [ClipboardEvent.clipboardData](https://developer.mozilla.org/en-US/docs/Web/API/ClipboardEvent/clipboardData) and [InputEvent.dataTransfer](https://developer.mozilla.org/en-US/docs/Web/API/InputEvent/dataTransfer). Documentation of `DataTransferItem` will primarily discuss its usage in drag-and-drop operations, and you should refer to the other APIs' documentation for usage of `DataTransferItem` in those contexts.

This interface has no constructor.

## Instance properties

- [DataTransferItem.kind](Web-API-DataTransferItem-kind--2169206837.md) *[read-only]*
  - : The _kind_ of drag data item, `string` or `file`.
- [DataTransferItem.type](Web-API-DataTransferItem-type--10d17ce891.md) *[read-only]*
  - : The drag data item's type, typically a MIME type.

## Instance methods

- [DataTransferItem.getAsFile()](https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItem/getAsFile)
  - : Returns the [File](Web-API-File--8e419181af.md) object associated with the drag data item (or null if the drag item is not a file).
- [DataTransferItem.getAsFileSystemHandle()](Web-API-DataTransferItem-getAsFileSystemHandle--225a374b57.md) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a [FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md) if the dragged item is a file, or fulfills with a [FileSystemDirectoryHandle](Web-API-FileSystemDirectoryHandle--8944f9ac6b.md) if the dragged item is a directory.
- [DataTransferItem.getAsString()](https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItem/getAsString)
  - : Invokes the specified callback with the drag data item string as its argument.
- [DataTransferItem.webkitGetAsEntry()](Web-API-DataTransferItem-webkitGetAsEntry--7ddd7bd702.md)
  - : Returns an object based on [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md) representing the selected file's entry in its file system. This will generally be either a [FileSystemFileEntry](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry) or [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md) object.

## Example

All of this interface's methods and properties have their own reference page, and each reference page has an example of its usage.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItem)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItem)

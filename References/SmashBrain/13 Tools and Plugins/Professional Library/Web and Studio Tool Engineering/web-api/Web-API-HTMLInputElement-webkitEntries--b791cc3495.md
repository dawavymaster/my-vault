---
title: 'MDN — HTMLInputElement: webkitEntries property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/webkitEntries
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4b196b1e2459c00014c2f8eecc4ccc1656ffba457ed57151063de0a0104e80a4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 195
---

# MDN — HTMLInputElement: webkitEntries property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [FileSystem](Web-API-FileSystem--0da53eadf4.md) · [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md) · [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md) · [File and Directory Entries API](Web-API-File_and_Directory_Entries_API--41e40f50c8.md) · [HTMLElement: change event](Web-API-HTMLElement-change_event--3e16bb6ca6.md) · [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/webkitEntries) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/webkitentries/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/webkitentries/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLInputElement.webkitEntries`

## Reference text

The read-only **`webkitEntries`**
property of the [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) interface contains an array of file
system entries (as objects based on [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md)) representing files
and/or directories selected by the user using an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element of
type `file`, but only if that selection was made using drag-and-drop:
selecting a file in the dialog will leave the property empty.

The array can only contain directories if the
[webkitdirectory](Web-API-HTMLInputElement-webkitdirectory--04d8841550.md) property is
`true`. This means the `<input>` element was configured to
let the user choose directories.

> [!NOTE]
> This property is called `webkitEntries` in the specification due to its
> origins as a Google Chrome-specific API. It's likely to be renamed someday.

## Value

An array of objects based on [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md), each representing one file
which is selected in the [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element. More specifically, files are
represented by [FileSystemFileEntry](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry) objects, and, if they're allowed,
directories are represented by [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md) objects.

## Examples

This example shows how to create a file selection `<input>` element
and process the selected files.

### HTML

```html
<input id="files" type="file" multiple />
```

### JavaScript

```js
document.getElementById("files").addEventListener("change", (event) => {
  event.target.webkitEntries.forEach((entry) => {
    /* do stuff with the entry */
  });
});
```

Each time a [change](Web-API-HTMLElement-change_event--3e16bb6ca6.md) event occurs, this code iterates over the selected
files, obtaining their [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md)-based objects and acting on them.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/webkitEntries)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/webkitEntries)

## See also

- [File and Directory Entries API](Web-API-File_and_Directory_Entries_API--41e40f50c8.md)
- [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md)
- [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md)
- [FileSystem](Web-API-FileSystem--0da53eadf4.md)

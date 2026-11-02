---
title: 'MDN — DataTransfer: files property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DataTransfer/files
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 543228939de8bb44f75e67e7ee5e93e11c2f900def761598574927a0fa33d7e7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 177
---

# MDN — DataTransfer: files property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DataTransfer](Web-API-DataTransfer--cceb46f6c4.md) · [Element: paste event](Web-API-Element-paste_event--3cf3d98454.md) · [FileList](Web-API-FileList--feb71d5c59.md) · [HTMLElement: drop event](Web-API-HTMLElement-drop_event--1f422d5a9a.md) · [Working with the drag data store](Web-API-HTML_Drag_and_Drop_API-Drag_data_store--302af9c779.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DataTransfer/files) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/datatransfer/files/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/datatransfer/files/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.DataTransfer.files`

## Reference text

The **`files`** read-only property of the [DataTransfer](Web-API-DataTransfer--cceb46f6c4.md) interface is a [list of the files](Web-API-FileList--feb71d5c59.md) in the drag operation. If the operation includes no files, the list is empty.

This feature can be used to drag files from a user's desktop to the browser.

During a drag operation, this property can only be used to read files in the handlers for the [dragstart](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragstart_event) and [drop](Web-API-HTMLElement-drop_event--1f422d5a9a.md) events, because those are the only times the drag data store is readable. Accessing it from any other drag event returns an empty list. See [Reading the drag data store](Web-API-HTML_Drag_and_Drop_API-Drag_data_store--302af9c779.md) for details.

For clipboard operations, files can also be read in the handler for the [paste](Web-API-Element-paste_event--3cf3d98454.md) event, using [ClipboardEvent.clipboardData](https://developer.mozilla.org/en-US/docs/Web/API/ClipboardEvent/clipboardData).

## Value

A [FileList](Web-API-FileList--feb71d5c59.md) of the files in a drag operation, one list item for
each file in the operation. If the drag operation had no files, the list is empty.

## Examples

### Reading the files list

This example creates a basic area that you can drop files into and displays some metadata.

```html
<pre id="output">Drop files here from your file system.</pre>
```

```css
#output {
  min-height: 200px;
  border: 1px solid black;
  padding: 1em;
}
```

```js
const output = document.getElementById("output");

function log(text) {
  output.innerText += text;
}

output.addEventListener("dragenter", (e) => {
  e.stopPropagation();
  e.preventDefault();
  output.textContent = "";
});
output.addEventListener("dragover", (e) => {
  e.stopPropagation();
  e.preventDefault();
});
output.addEventListener("drop", (e) => {
  e.stopPropagation();
  e.preventDefault();
  const files = event.dataTransfer.files;
  log(`File Count: ${files.length}\n`);

  for (const file of files) {
    log(`  File: ${file}, ${file.name}, ${file.size} bytes\n`);
  }
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataTransfer/files)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataTransfer/files)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataTransfer/files)

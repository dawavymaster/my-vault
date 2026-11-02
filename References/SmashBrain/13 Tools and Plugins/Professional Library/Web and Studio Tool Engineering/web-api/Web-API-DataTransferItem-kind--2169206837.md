---
title: 'MDN — DataTransferItem: kind property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItem/kind
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 16f15c471896af631a275f76c52bb8a63c9a2e4b6c416893ad8e32eda5a69411
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 178
---

# MDN — DataTransferItem: kind property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DataTransferItem](Web-API-DataTransferItem--502d6c3a04.md) · [HTMLElement: drop event](Web-API-HTMLElement-drop_event--1f422d5a9a.md) · [HTML Drag and Drop API](Web-API-HTML_Drag_and_Drop_API--71be6696d2.md) · [Working with the drag data store](Web-API-HTML_Drag_and_Drop_API-Drag_data_store--302af9c779.md) · [Drag operations](Web-API-HTML_Drag_and_Drop_API-Drag_operations--fff4e2a15f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItem/kind) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/datatransferitem/kind/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/datatransferitem/kind/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.DataTransferItem.kind`

## Reference text

The **`kind`** read-only property of the [DataTransferItem](Web-API-DataTransferItem--502d6c3a04.md) interface returns the kind–a string or a file–of the object representing the _drag data item_.

During a drag operation, this property can be read in any drag event handler, even when the drag data store is in [protected mode](Web-API-HTML_Drag_and_Drop_API-Drag_data_store--302af9c779.md). The item's kind remains accessible, but its data can only be read in the handlers for the [dragstart](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragstart_event) and [drop](Web-API-HTMLElement-drop_event--1f422d5a9a.md) events. See [Reading the drag data store](Web-API-HTML_Drag_and_Drop_API-Drag_data_store--302af9c779.md) for details.

## Value

A string representing the drag data item's kind.
It must be one of the following values:

- `'file'`
  - : If the drag data item is a file.
- `'string'`
  - : If the kind of drag data item is a _plain Unicode string_.

## Examples

This example shows the use of the `kind` property.

```js
function dropHandler(ev) {
  console.log("Drop");
  ev.preventDefault();
  for (const item of ev.dataTransfer.items) {
    if (item.kind === "string" && item.type === "text/plain") {
      // This item is the target node
      item.getAsString((s) => {
        ev.target.appendChild(document.getElementById(s));
      });
    } else if (item.kind === "string" && item.type === "text/html") {
      // Drag data item is HTML
      console.log("… Drop: HTML");
    } else if (item.kind === "file" && item.type.startsWith("image/")) {
      // Drag data item is an image file
      const f = item.getAsFile();
      console.log("… Drop: File");
    }
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItem/kind)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItem/kind)

## See also

- [Drag and drop](Web-API-HTML_Drag_and_Drop_API--71be6696d2.md)
- [Drag Operations](Web-API-HTML_Drag_and_Drop_API-Drag_operations--fff4e2a15f.md)
- [Working with the drag data store](Web-API-HTML_Drag_and_Drop_API-Drag_data_store--302af9c779.md)

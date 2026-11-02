---
title: 'MDN — DataTransferItem: type property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItem/type
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 513e67984a290cdc864b4fa653f7ffe99ccf2ddbf6725873ceb3cf58a2f5471a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 252
---

# MDN — DataTransferItem: type property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DataTransfer: types property](Web-API-DataTransfer-types--286210358e.md) · [DataTransferItem](Web-API-DataTransferItem--502d6c3a04.md) · [HTMLElement: drop event](Web-API-HTMLElement-drop_event--1f422d5a9a.md) · [Working with the drag data store](Web-API-HTML_Drag_and_Drop_API-Drag_data_store--302af9c779.md) · [Common media types](../web-http/Web-HTTP-Guides-MIME_types-Common_types--b7bec2afb7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItem/type) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/datatransferitem/type/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/datatransferitem/type/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.DataTransferItem.type`

## Reference text

The **`type`** read-only property of the [DataTransferItem](Web-API-DataTransferItem--502d6c3a04.md) interface returns the type (format) of the object representing the drag data item. The `type` is a Unicode string generally given by a MIME type, although a MIME type is not required.

The type is a _protocol_ that is expected to be understood by both the origin of the drag and the target of the drag, which may be the operating system, external applications, other webpages, or a webpage under your control. Some commonly used types and their semantics are introduced in [Working with the drag data store](Web-API-HTML_Drag_and_Drop_API-Drag_data_store--302af9c779.md). When dragging files from the operating system, the MIME type is usually determined based on the extension without inspecting the file's contents. All browsers return an empty string when the MIME type cannot be determined, although the specification requires `application/octet-stream`.

During a drag operation, this property can be read in any drag event handler, even when the drag data store is in [protected mode](Web-API-HTML_Drag_and_Drop_API-Drag_data_store--302af9c779.md). The item's type remains accessible, but its data can only be read in the handlers for the [dragstart](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragstart_event) and [drop](Web-API-HTMLElement-drop_event--1f422d5a9a.md) events. See [Reading the drag data store](Web-API-HTML_Drag_and_Drop_API-Drag_data_store--302af9c779.md) for details.

## Value

A string representing the drag data item's type.

## Examples

This example shows the use of the `type` property.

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
    } else if (item.kind === "string" && item.type === "text/uri-list") {
      // Drag data item is URI
      console.log("… Drop: URI");
    } else if (item.kind === "file" && item.type.startsWith("image/")) {
      // Drag data item is an image file
      const f = item.getAsFile();
      console.log("… Drop: File");
    }
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItem/type)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItem/type)

## See also

- [DataTransfer.types()](Web-API-DataTransfer-types--286210358e.md)
- [List of common MIME types](../web-http/Web-HTTP-Guides-MIME_types-Common_types--b7bec2afb7.md)

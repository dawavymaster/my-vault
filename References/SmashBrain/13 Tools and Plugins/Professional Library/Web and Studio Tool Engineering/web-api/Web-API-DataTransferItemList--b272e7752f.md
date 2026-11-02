---
title: MDN — DataTransferItemList
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItemList
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 52bb7ddf91d21892f4c3c3ea6dfbb9edc3123c6142078b594e7e9a889d37ca9d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 195
---

# MDN — DataTransferItemList

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DataTransferItem](Web-API-DataTransferItem--502d6c3a04.md) · [DataTransferItemList: add() method](Web-API-DataTransferItemList-add--bd1afb9068.md) · [DataTransferItemList: remove() method](Web-API-DataTransferItemList-remove--d586002362.md) · [DragEvent](Web-API-DragEvent--80a300d580.md) · [File](Web-API-File--8e419181af.md) · [HTML Drag and Drop API](Web-API-HTML_Drag_and_Drop_API--71be6696d2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItemList) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/datatransferitemlist/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/datatransferitemlist/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.DataTransferItemList`

## Reference text

The **`DataTransferItemList`** object is a list of [DataTransferItem](Web-API-DataTransferItem--502d6c3a04.md) objects representing items being dragged. During a _drag operation_, each [DragEvent](Web-API-DragEvent--80a300d580.md) has a [dataTransfer](https://developer.mozilla.org/en-US/docs/Web/API/DragEvent/dataTransfer) property and that property is a `DataTransferItemList`.

The individual items can be accessed using the [bracket notation](../web-javascript/Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md) `[]`.

`DataTransferItemList` was primarily designed for the [HTML Drag and Drop API](Web-API-HTML_Drag_and_Drop_API--71be6696d2.md), and is still specified in the HTML drag-and-drop section, but it is now also used by other APIs, such as [ClipboardEvent.clipboardData](https://developer.mozilla.org/en-US/docs/Web/API/ClipboardEvent/clipboardData) and [InputEvent.dataTransfer](https://developer.mozilla.org/en-US/docs/Web/API/InputEvent/dataTransfer). Documentation of `DataTransferItemList` will primarily discuss its usage in drag-and-drop operations, and you should refer to the other APIs' documentation for usage of `DataTransferItemList` in those contexts.

This interface has no constructor.

## Instance properties

- [DataTransferItemList.length](https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItemList/length) *[read-only]*
  - : An `unsigned long` that is the number of drag items in the list.

## Instance methods

- [DataTransferItemList.add()](Web-API-DataTransferItemList-add--bd1afb9068.md)
  - : Adds an item (either a [File](Web-API-File--8e419181af.md) object or a string) to the drag item list and returns a [DataTransferItem](Web-API-DataTransferItem--502d6c3a04.md) object for the new item.
- [DataTransferItemList.remove()](Web-API-DataTransferItemList-remove--d586002362.md)
  - : Removes the drag item from the list at the given index.
- [DataTransferItemList.clear()](https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItemList/clear)
  - : Removes all of the drag items from the list.

## Example

This example shows how to use drag and drop.

### HTML

```html
<div>
  <p id="source" draggable="true">
    Select this element, drag it to the Drop Zone and then release the selection
    to move the element.
  </p>
</div>
<div id="target">Drop Zone</div>
```

### CSS

```css
div {
  margin: 0em;
  padding: 2em;
}

#source {
  color: blue;
  border: 1px solid black;
}

#target {
  border: 1px solid black;
}
```

### JavaScript

```js
const source = document.getElementById("source");
const target = document.getElementById("target");

source.addEventListener("dragstart", (ev) => {
  console.log("dragStart");

  // Add this element's id to the drag payload so the drop handler will
  // know which element to add to its tree
  const dataList = ev.dataTransfer.items;
  dataList.add(ev.target.id, "text/plain");

  // Add some other items to the drag payload
  dataList.add("<p>Paragraph…</p>", "text/html");
  dataList.add("http://www.example.org", "text/uri-list");
});

source.addEventListener("dragend", (ev) => {
  console.log("dragEnd");
  const dataList = ev.dataTransfer.items;

  // Clear any remaining drag data
  dataList.clear();
});

target.addEventListener("drop", (ev) => {
  console.log("Drop");
  ev.preventDefault();

  // Loop through the dropped items and log their data
  for (const item of ev.dataTransfer.items) {
    if (item.kind === "string" && item.type.match(/^text\/plain/)) {
      // This item is the target node
      item.getAsString((s) => {
        ev.target.appendChild(document.getElementById(s));
      });
    } else if (item.kind === "string" && item.type.match(/^text\/html/)) {
      // Drag data item is HTML
      item.getAsString((s) => {
        console.log(`… Drop: HTML = ${s}`);
      });
    } else if (item.kind === "string" && item.type.match(/^text\/uri-list/)) {
      // Drag data item is URI
      item.getAsString((s) => {
        console.log(`… Drop: URI = ${s}`);
      });
    }
  }
});

target.addEventListener("dragover", (ev) => {
  console.log("dragOver");
  ev.preventDefault();

  // Set the dropEffect to move
  ev.dataTransfer.dropEffect = "move";
});
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItemList)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItemList)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItemList)

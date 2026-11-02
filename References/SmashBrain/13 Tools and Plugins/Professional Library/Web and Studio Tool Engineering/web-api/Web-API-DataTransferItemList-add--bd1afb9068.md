---
title: 'MDN — DataTransferItemList: add() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItemList/add
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 132b10d122beee5813287ebbe10c3429b2b0985ae4a460984f2eb93e960c50ae
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 225
---

# MDN — DataTransferItemList: add() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [DataTransfer](Web-API-DataTransfer--cceb46f6c4.md) · [DataTransferItem](Web-API-DataTransferItem--502d6c3a04.md) · [DataTransferItem: kind property](Web-API-DataTransferItem-kind--2169206837.md) · [DataTransferItemList](Web-API-DataTransferItemList--b272e7752f.md) · [File](Web-API-File--8e419181af.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItemList/add) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/datatransferitemlist/add/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/datatransferitemlist/add/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.DataTransferItemList.add`

## Reference text

The **`add()`** method of the [DataTransferItemList](Web-API-DataTransferItemList--b272e7752f.md) interface creates a new [DataTransferItem](Web-API-DataTransferItem--502d6c3a04.md) using the specified data and adds it to the drag data list. The item may be a [File](Web-API-File--8e419181af.md) or a string of a given type. If the item is successfully added to the list, the newly-created [DataTransferItem](Web-API-DataTransferItem--502d6c3a04.md) object is returned.

During a drag operation, this method can only be used in the handler for the [dragstart](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragstart_event) event, because that's the only time the drag operation's data store is writable. Calling it from any other drag event returns `null` without adding an item. See [Modifying the drag data store](Web-API-HTML_Drag_and_Drop_API-Drag_data_store--302af9c779.md) for details.

## Syntax

```js-nolint
add(data, type)
add(file)
```

### Parameters

- `data`
  - : A string representing the drag item's data.
- `type`
  - : A string of the drag item's type. Some example types are
    `text/html` and `text/plain`.
- `file`
  - : A [File](Web-API-File--8e419181af.md) object. No type needs to be given in this case.

### Return value

A [DataTransferItem](Web-API-DataTransferItem--502d6c3a04.md) containing the specified data. If the drag item
couldn't be created (for example, if the associated [DataTransfer](Web-API-DataTransfer--cceb46f6c4.md) object
has no data store), `null` is returned.

### Exceptions

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the string `data` parameter was provided, and the list already contains an
    item whose [kind](Web-API-DataTransferItem-kind--2169206837.md) is `"Plain Unicode string"` and
    whose type is equal to the specified type parameter.

## Examples

This example shows the use of the `add()` method.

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
  for (let i = 0; i < dataList.length; i++) {
    dataList.remove(i);
  }
  // Clear any remaining drag data
  dataList.clear();
});

target.addEventListener("drop", (ev) => {
  console.log("Drop");
  ev.preventDefault();
  // Loop through the dropped items and log their data
  for (const item of event.dataTransfer.items) {
    if (item.kind === "string" && item.type === "text/plain") {
      // This item is the target node
      item.getAsString((s) => {
        ev.target.appendChild(document.getElementById(s));
      });
    } else if (item.kind === "string" && item.type === "text/html") {
      // Drag data item is HTML
      item.getAsString((s) => {
        console.log(`… Drop: HTML = ${s}`);
      });
    } else if (item.kind === "string" && item.type === "text/uri-list") {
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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItemList/add)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItemList/add)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataTransferItemList/add)

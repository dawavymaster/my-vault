---
title: MDN — DataTransfer
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DataTransfer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c1ad3b2a9f74af6b27274b9a3c2519a2e9c389117f5ee2f6f0d67e4c66b395b8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 554
---

# MDN — DataTransfer

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DataTransfer: clearData() method](Web-API-DataTransfer-clearData--69e8e1697b.md) · [DataTransfer: dropEffect property](Web-API-DataTransfer-dropEffect--4e8cc06c02.md) · [DataTransfer: effectAllowed property](Web-API-DataTransfer-effectAllowed--1304ac4a6d.md) · [DataTransfer: files property](Web-API-DataTransfer-files--b7b97068cd.md) · [DataTransfer: getData() method](Web-API-DataTransfer-getData--e36582aa7e.md) · [DataTransfer: items property](Web-API-DataTransfer-items--9988967d49.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DataTransfer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/datatransfer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/datatransfer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.DataTransfer`

## Reference text

The **`DataTransfer`** object is used to hold any data transferred between contexts, such as a drag and drop operation, or clipboard read/write. It may hold one or more data items, each of one or more data types.

`DataTransfer` was primarily designed for the [HTML Drag and Drop API](Web-API-HTML_Drag_and_Drop_API--71be6696d2.md), as the [DragEvent.dataTransfer](https://developer.mozilla.org/en-US/docs/Web/API/DragEvent/dataTransfer) property, and is still specified in the HTML drag-and-drop section, but it is now also used by other APIs, such as [ClipboardEvent.clipboardData](https://developer.mozilla.org/en-US/docs/Web/API/ClipboardEvent/clipboardData) and [InputEvent.dataTransfer](https://developer.mozilla.org/en-US/docs/Web/API/InputEvent/dataTransfer). However, other APIs only use certain parts of its interface, ignoring properties such as `dropEffect`. Documentation of `DataTransfer` will primarily discuss its usage in drag-and-drop operations, and you should refer to the other APIs' documentation for usage of `DataTransfer` in those contexts.

## Constructor

- [DataTransfer()](https://developer.mozilla.org/en-US/docs/Web/API/DataTransfer/DataTransfer)
  - : Creates and returns a new `DataTransfer` object.

## Instance properties

- [DataTransfer.dropEffect](Web-API-DataTransfer-dropEffect--4e8cc06c02.md)
  - : Gets the type of drag-and-drop operation currently selected or sets the operation to a new type. The value must be `none`, `copy`, `link` or `move`.
- [DataTransfer.effectAllowed](Web-API-DataTransfer-effectAllowed--1304ac4a6d.md)
  - : Provides all of the types of operations that are possible. Must be one of `none`, `copy`, `copyLink`, `copyMove`, `link`, `linkMove`, `move`, `all` or `uninitialized`.
- [DataTransfer.files](Web-API-DataTransfer-files--b7b97068cd.md) *[read-only]*
  - : Contains a list of all the local files available on the data transfer. If the drag operation doesn't involve dragging files, this property is an empty list.
- [DataTransfer.items](Web-API-DataTransfer-items--9988967d49.md) *[read-only]*
  - : Gives a [DataTransferItemList](Web-API-DataTransferItemList--b272e7752f.md) object which is a list of all of the drag data.
- [DataTransfer.types](Web-API-DataTransfer-types--286210358e.md) *[read-only]*
  - : An array of strings giving the formats that were set in the [dragstart](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragstart_event) event.

## Instance methods

- [DataTransfer.addElement()](https://developer.mozilla.org/en-US/docs/Web/API/DataTransfer/addElement) *[experimental]* [Upstream template: non-standard_inline]
  - : Sets the drag source for the given element. This will be the element on which [drag](Web-API-HTMLElement-drag_event--8f8d16b85d.md) and [dragend](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragend_event) events are fired, and not the default target (the node that was dragged). Firefox-specific.
- [DataTransfer.clearData()](Web-API-DataTransfer-clearData--69e8e1697b.md)
  - : Remove the data associated with a given type. The type argument is optional. If the type is empty or not specified, the data associated with all types is removed. If data for the specified type does not exist, or the data transfer contains no data, this method will have no effect.
- [DataTransfer.getData()](Web-API-DataTransfer-getData--e36582aa7e.md)
  - : Retrieves the data for a given type, or an empty string if data for that type does not exist or the data transfer contains no data.
- [DataTransfer.setData()](Web-API-DataTransfer-setData--e26616ba92.md)
  - : Set the data for a given type. If data for the type does not exist, it is added at the end, such that the last item in the types list will be the new format. If data for the type already exists, the existing data is replaced in the same position.
- [DataTransfer.setDragImage()](Web-API-DataTransfer-setDragImage--24a4e05759.md)
  - : Set the image to be used for dragging if a custom one is desired.

## Examples

Every method and property listed in this document has its own reference page and each reference page either directly includes an example of the interface or has a link to an example.

### Reading the data in a paste or drop event

In the following example, we have a [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) containing three different types of text inputs: a text [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element, a [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element, and a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element with [`contenteditable`](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) set to `true`. The user can paste or drop text into any of these elements, and the data in the [ClipboardEvent.clipboardData](https://developer.mozilla.org/en-US/docs/Web/API/ClipboardEvent/clipboardData) or [DragEvent.dataTransfer](https://developer.mozilla.org/en-US/docs/Web/API/DragEvent/dataTransfer) object will be displayed.

#### HTML

```html
<form>
  <fieldset>
    <legend>&lt;input /></legend>
    <input type="text" />
    <table class="center">
      <tbody>
        <tr>
          <th scope="row">Operation type</th>
          <td></td>
        </tr>
        <tr>
          <th scope="row">Content type</th>
          <td></td>
        </tr>
      </tbody>
    </table>
  </fieldset>
  <fieldset>
    <legend>&lt;textarea /></legend>
    <textarea></textarea>
    <table class="center">
      <tbody>
        <tr>
          <th scope="row">Operation type</th>
          <td></td>
        </tr>
        <tr>
          <th scope="row">Content type</th>
          <td></td>
        </tr>
      </tbody>
    </table>
  </fieldset>
  <fieldset>
    <legend>&lt;div contenteditable /></legend>
    <div contenteditable></div>
    <table class="center">
      <tbody>
        <tr>
          <th scope="row">Operation type</th>
          <td></td>
        </tr>
        <tr>
          <th scope="row">Content type</th>
          <td></td>
        </tr>
      </tbody>
    </table>
  </fieldset>
  <p class="center">
    <input type="reset" />
  </p>
</form>
```

```js hidden
document.querySelector("form").addEventListener("submit", (event) => {
  event.preventDefault();
});
```

#### CSS

```css
.center {
  text-align: center;
}

form > fieldset > * {
  vertical-align: top;
}
form input,
form textarea,
form [contenteditable] {
  min-width: 15rem;
  padding: 0.25rem;
}
[contenteditable] {
  appearance: textfield;
  display: inline-block;
  min-height: 1rem;
  border: 1px solid;
}

form table {
  display: inline-table;
}
table ol {
  text-align: left;
}
```

#### JavaScript

```js
const form = document.querySelector("form");

function displayData(event) {
  if (event.type === "drop") event.preventDefault();

  const cells = event.target.nextElementSibling.querySelectorAll("td");
  cells[0].textContent = event.type;
  const transfer = event.clipboardData || event.dataTransfer;
  const ol = document.createElement("ol");
  cells[1].textContent = "";
  cells[1].appendChild(ol);
  for (const item of transfer.items) {
    const li = document.createElement("li");
    li.textContent = `${item.kind} ${item.type}`;
    ol.appendChild(li);
  }
}

form.addEventListener("paste", displayData);
form.addEventListener("drop", displayData);
form.addEventListener("reset", () => {
  for (const cell of form.querySelectorAll("[contenteditable], td")) {
    cell.textContent = "";
  }
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataTransfer)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataTransfer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataTransfer)

## See also

- [Drag and drop](Web-API-HTML_Drag_and_Drop_API--71be6696d2.md)
- [Drag Operations](Web-API-HTML_Drag_and_Drop_API-Drag_operations--fff4e2a15f.md)
- [Working with the drag data store](Web-API-HTML_Drag_and_Drop_API-Drag_data_store--302af9c779.md)

---
title: 'MDN — DataTransfer: effectAllowed property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DataTransfer/effectAllowed
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e2fd9693f5c3f970e0e67f6ac4a6479e3b6d7532cfd01d07a1387abb71749129
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 336
---

# MDN — DataTransfer: effectAllowed property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DataTransfer](Web-API-DataTransfer--cceb46f6c4.md) · [HTMLElement: dragenter event](Web-API-HTMLElement-dragenter_event--1a0f1e906d.md) · [HTMLElement: dragover event](Web-API-HTMLElement-dragover_event--51bb05bbd2.md) · [HTML Drag and Drop API](Web-API-HTML_Drag_and_Drop_API--71be6696d2.md) · [Working with the drag data store](Web-API-HTML_Drag_and_Drop_API-Drag_data_store--302af9c779.md) · [Drag operations](Web-API-HTML_Drag_and_Drop_API-Drag_operations--fff4e2a15f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DataTransfer/effectAllowed) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/datatransfer/effectallowed/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/datatransfer/effectallowed/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.DataTransfer.effectAllowed`

## Reference text

The **`effectAllowed`** property of the [DataTransfer](Web-API-DataTransfer--cceb46f6c4.md) interface specifies the effect that is allowed for a drag operation. The _copy_ operation is used to indicate that the data being dragged will be copied from its present location to the drop location. The _move_ operation is used to indicate that the data being dragged will be moved, and the _link_ operation is used to indicate that some form of relationship or connection will be created between the source and drop locations.

During a drag operation, this property can only be set in the handler for the [dragstart](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragstart_event) event, because that's the only time the drag operation's data store is writable. Assigning a value to it from any other drag event does nothing. See [Modifying the drag data store](Web-API-HTML_Drag_and_Drop_API-Drag_data_store--302af9c779.md) for details.

Within the [dragenter](Web-API-HTMLElement-dragenter_event--1a0f1e906d.md) and [dragover](Web-API-HTMLElement-dragover_event--51bb05bbd2.md) event handlers, this property will be set to whatever value was assigned during the [dragstart](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragstart_event) event, thus `effectAllowed` may be used to determine which effect is permitted.

## Value

A string representing the drag operation that is allowed. The
possible values are:

- `none`
  - : The item may not be dropped.
- `copy`
  - : A copy of the source item may be made at the new location.
- `copyLink`
  - : A copy or link operation is permitted.
- `copyMove`
  - : A copy or move operation is permitted.
- `link`
  - : A link may be established to the source at the new location.
- `linkMove`
  - : A link or move operation is permitted.
- `move`
  - : An item may be moved to a new location.
- `all`
  - : All operations are permitted.
- `uninitialized`
  - : The default value when the effect has not been set, equivalent to all.

Assigning any other value to `effectAllowed` has no effect and the old value
is retained.

## Examples

### Setting effectAllowed

In this example we set `effectAllowed` to `"move"` in the `dragstart` handler.

#### HTML

```html
<div>
  <p id="source" draggable="true">
    Select this element, drag it to the Drop Zone and then release the selection
    to move the element.
  </p>
</div>
<div id="target">Drop Zone</div>
<pre id="output"></pre>
<button id="reset">Reset</button>
```

#### CSS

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

#output {
  height: 100px;
  overflow: scroll;
}
```

#### JavaScript

```js
function dragstartHandler(ev) {
  log(`dragstart: effectAllowed = ${ev.dataTransfer.effectAllowed}`);

  // Add this element's id to the drag payload so the drop handler will
  // know which element to add to its tree
  ev.dataTransfer.setData("text", ev.target.id);
  ev.dataTransfer.effectAllowed = "move";
}

function dropHandler(ev) {
  log(`drop: effectAllowed = ${ev.dataTransfer.effectAllowed}`);

  ev.preventDefault();
  // Get the id of the target and add the element to the target's DOM
  const data = ev.dataTransfer.getData("text");
  ev.target.appendChild(document.getElementById(data));
}

function dragoverHandler(ev) {
  log(`dragover: effectAllowed = ${ev.dataTransfer.effectAllowed}`);
  ev.preventDefault();
}

const source = document.querySelector("#source");
const target = document.querySelector("#target");

source.addEventListener("dragstart", dragstartHandler);
target.addEventListener("dragover", dragoverHandler);
target.addEventListener("drop", dropHandler);

function log(message) {
  const output = document.querySelector("#output");
  output.textContent = `${output.textContent}\n${message}`;
  output.scrollTop = output.scrollHeight;
}

const reset = document.querySelector("#reset");
reset.addEventListener("click", () => document.location.reload());
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataTransfer/effectAllowed)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataTransfer/effectAllowed)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataTransfer/effectAllowed)

## See also

- [Drag and drop](Web-API-HTML_Drag_and_Drop_API--71be6696d2.md)
- [Drag Operations](Web-API-HTML_Drag_and_Drop_API-Drag_operations--fff4e2a15f.md)
- [Working with the drag data store](Web-API-HTML_Drag_and_Drop_API-Drag_data_store--302af9c779.md)

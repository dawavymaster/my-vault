---
title: 'MDN — DataTransfer: dropEffect property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DataTransfer/dropEffect
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6541272abfbc3df8c313b98ad6801a2732711576f4c70e6be240a24a7a1c287e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 333
---

# MDN — DataTransfer: dropEffect property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DataTransfer](Web-API-DataTransfer--cceb46f6c4.md) · [DataTransfer: effectAllowed property](Web-API-DataTransfer-effectAllowed--1304ac4a6d.md) · [HTMLElement: dragenter event](Web-API-HTMLElement-dragenter_event--1a0f1e906d.md) · [HTMLElement: dragover event](Web-API-HTMLElement-dragover_event--51bb05bbd2.md) · [HTMLElement: drop event](Web-API-HTMLElement-drop_event--1f422d5a9a.md) · [HTML Drag and Drop API](Web-API-HTML_Drag_and_Drop_API--71be6696d2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DataTransfer/dropEffect) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/datatransfer/dropeffect/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/datatransfer/dropeffect/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.DataTransfer.dropEffect`

## Reference text

The **`DataTransfer.dropEffect`** property controls the
feedback (typically visual) the user is given during a drag and drop operation. It will
affect which cursor is displayed while dragging. For example, when the user hovers over
a target drop element, the browser's cursor may indicate which type of operation will
occur.

When the [DataTransfer](Web-API-DataTransfer--cceb46f6c4.md) object is created, `dropEffect` is set
to a string value. On getting, it returns its current value. On setting, if the new
value is one of the values listed below, then the property's current value will be set
to the new value and other values will be ignored.

For the [dragenter](Web-API-HTMLElement-dragenter_event--1a0f1e906d.md) and [dragover](Web-API-HTMLElement-dragover_event--51bb05bbd2.md) events,
`dropEffect` will be initialized based on what action the user is requesting.
How this is determined is platform specific, but typically the user can press modifier
keys such as the alt key to adjust the desired action. Within event handlers for
[dragenter](Web-API-HTMLElement-dragenter_event--1a0f1e906d.md) and [dragover](Web-API-HTMLElement-dragover_event--51bb05bbd2.md) events, `dropEffect` should
be modified if a different action is desired than the action that the user is
requesting.

For the [drop](Web-API-HTMLElement-drop_event--1f422d5a9a.md) and [dragend](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragend_event) events, `dropEffect` will
be set to the action that was desired, which will be the value `dropEffect`
had after the last [dragenter](Web-API-HTMLElement-dragenter_event--1a0f1e906d.md) or [dragover](Web-API-HTMLElement-dragover_event--51bb05bbd2.md) event. In a
[dragend](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragend_event) event, for instance, if the desired dropEffect is "move", then the
data being dragged should be removed from the source.

## Value

A string representing the drag operation effect. The possible values
are:

- `copy`
  - : A copy of the source item is made at the new location.
- `move`
  - : An item is moved to a new location.
- `link`
  - : A link is established to the source at the new location.
- `none`
  - : The item may not be dropped.

Assigning any other value to `dropEffect` has no effect and the old value is
retained.

## Example

This example shows the use of the `dropEffect` and
[effectAllowed](Web-API-DataTransfer-effectAllowed--1304ac4a6d.md) properties.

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
  console.log(
    `dragStart: dropEffect = ${ev.dataTransfer.dropEffect} ; effectAllowed = ${ev.dataTransfer.effectAllowed}`,
  );

  // Add this element's id to the drag payload so the drop handler will
  // know which element to add to its tree
  ev.dataTransfer.setData("text", ev.target.id);
  ev.dataTransfer.effectAllowed = "move";
});

target.addEventListener("drop", (ev) => {
  console.log(
    `drop: dropEffect = ${ev.dataTransfer.dropEffect} ; effectAllowed = ${ev.dataTransfer.effectAllowed}`,
  );
  ev.preventDefault();

  // Get the id of the target and add the moved element to the target's DOM
  const data = ev.dataTransfer.getData("text");
  ev.target.appendChild(document.getElementById(data));
});

target.addEventListener("dragover", (ev) => {
  console.log(
    `dragOver: dropEffect = ${ev.dataTransfer.dropEffect} ; effectAllowed = ${ev.dataTransfer.effectAllowed}`,
  );
  ev.preventDefault();
  // Set the dropEffect to move
  ev.dataTransfer.dropEffect = "move";
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataTransfer/dropEffect)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataTransfer/dropEffect)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataTransfer/dropEffect)

## See also

- [Drag and drop](Web-API-HTML_Drag_and_Drop_API--71be6696d2.md)
- [Drag Operations](Web-API-HTML_Drag_and_Drop_API-Drag_operations--fff4e2a15f.md)
- [Working with the drag data store](Web-API-HTML_Drag_and_Drop_API-Drag_data_store--302af9c779.md)

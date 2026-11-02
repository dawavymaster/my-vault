---
title: 'MDN — HTMLElement: drag event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/drag_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 65f92e8e1d372f8597f229769132a4446a39297fee6826791b7cd9bc68f1567c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 167
---

# MDN — HTMLElement: drag event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [DragEvent](Web-API-DragEvent--80a300d580.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLElement: dragenter event](Web-API-HTMLElement-dragenter_event--1a0f1e906d.md) · [HTMLElement: dragleave event](Web-API-HTMLElement-dragleave_event--9ccc71110b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/drag_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/drag_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/drag_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.HTMLElement.drag_event`

## Reference text

The `drag` event is fired repeatedly as an element or text selection is being dragged by the user. The firing frequency depends on the browser, operating system, and pointer movement; do not rely on a fixed interval.

The firing frequency depends on the browser, operating system, and pointer movement. The `drag` event can continue to fire while the pointer is stationary, and can fire more frequently while it is moving. Do not rely on a fixed interval or expect an event for every pointer movement. The [HTML specification](https://html.spec.whatwg.org/multipage/dnd.html#drag-and-drop-processing-model) uses a firing frequency of roughly 350 ms (±200 ms). In practice, browsers use native drag updates and platform-specific timers to dispatch these events, so this interval does not describe all browser behavior.

This event is cancelable and may bubble up to the [Document](Web-API-Document--50ea3a2869.md) and [Window](Web-API-Window--0813be973f.md) objects.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("drag", (event) => { })

ondrag = (event) => { }
```

## Event type

A [DragEvent](Web-API-DragEvent--80a300d580.md). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/drag_event)

## Examples

### Drag and drop example

#### HTML

```html
<div class="dropzone">
  <div id="draggable" draggable="true">This div is draggable</div>
</div>
<div class="dropzone" id="drop-target"></div>
```

#### CSS

```css
body {
  /* Prevent the user selecting text in the example */
  user-select: none;
}

#draggable {
  text-align: center;
  background: white;
}

.dropzone {
  width: 200px;
  height: 20px;
  background: blueviolet;
  margin: 10px;
  padding: 10px;
}

.dropzone.dragover {
  background-color: purple;
}

.dragging {
  opacity: 0.5;
}
```

#### JavaScript

```js
let dragged;

/* events fired on the draggable target */
const source = document.getElementById("draggable");
source.addEventListener("drag", (event) => {
  console.log("dragging");
});

source.addEventListener("dragstart", (event) => {
  // store a ref. on the dragged elem
  dragged = event.target;
  // make it half transparent
  event.target.classList.add("dragging");
});

source.addEventListener("dragend", (event) => {
  // reset the transparency
  event.target.classList.remove("dragging");
});

/* events fired on the drop targets */
const target = document.getElementById("drop-target");
target.addEventListener("dragover", (event) => {
  // prevent default to allow drop
  event.preventDefault();
});

target.addEventListener("dragenter", (event) => {
  // highlight potential drop target when the draggable element enters it
  if (event.target.classList.contains("dropzone")) {
    event.target.classList.add("dragover");
  }
});

target.addEventListener("dragleave", (event) => {
  // reset background of potential drop target when the draggable element leaves it
  if (event.target.classList.contains("dropzone")) {
    event.target.classList.remove("dragover");
  }
});

target.addEventListener("drop", (event) => {
  // prevent default action (open as link for some elements)
  event.preventDefault();
  // move dragged element to the selected drop target
  if (event.target.classList.contains("dropzone")) {
    event.target.classList.remove("dragover");
    event.target.appendChild(dragged);
  }
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/drag_event)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/drag_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/drag_event)

## See also

- [dragstart](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragstart_event)
- [dragend](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragend_event)
- [dragover](Web-API-HTMLElement-dragover_event--51bb05bbd2.md)
- [dragenter](Web-API-HTMLElement-dragenter_event--1a0f1e906d.md)
- [dragleave](Web-API-HTMLElement-dragleave_event--9ccc71110b.md)
- [drop](Web-API-HTMLElement-drop_event--1f422d5a9a.md)

---
title: MDN — Drag operations
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTML_Drag_and_Drop_API/Drag_operations
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b9ba68e29b567b3146d868662d2994bd94c2e3f76985c9b086f5c2644e7cb980
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2701
---

# MDN — Drag operations

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DataTransfer: dropEffect property](Web-API-DataTransfer-dropEffect--4e8cc06c02.md) · [DataTransfer: effectAllowed property](Web-API-DataTransfer-effectAllowed--1304ac4a6d.md) · [DataTransfer: getData() method](Web-API-DataTransfer-getData--e36582aa7e.md) · [DataTransfer: setDragImage() method](Web-API-DataTransfer-setDragImage--24a4e05759.md) · [Element: pointercancel event](Web-API-Element-pointercancel_event--a6a629fcce.md) · [HTMLElement: drag event](Web-API-HTMLElement-drag_event--8f8d16b85d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTML_Drag_and_Drop_API/Drag_operations) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/html_drag_and_drop_api/drag_operations/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/html_drag_and_drop_api/drag_operations/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — HTML Drag and Drop API](https://developer.mozilla.org/en-US/docs/Web/API/HTML_Drag_and_Drop_API/Drag_operations)

Central to the Drag and Drop API are the various [drag events](Web-API-HTML_Drag_and_Drop_API--71be6696d2.md) that fire in a specific order and are expected to be handled in a specific way. This document describes the steps that occur during a drag and drop operation, and what the application is supposed to do within each handler.

At a high level, here are the possible steps in a drag and drop operation:

- The user [starts the drag](#starting_a_drag) on a source node; the [dragstart](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragstart_event) event is fired on the source node. Within this event, the source node prepares the context for the drag operation, including the drag data, feedback image, and allowed drop effects.
- The user [drags the item around](#dragging_over_elements_and_specifying_drop_targets): every time a new element is entered, the [dragenter](Web-API-HTMLElement-dragenter_event--1a0f1e906d.md) event is fired on that element, and the [dragleave](Web-API-HTMLElement-dragleave_event--9ccc71110b.md) event is fired on the previous element. The [dragover](Web-API-HTMLElement-dragover_event--51bb05bbd2.md) event fires repeatedly on the element the drag is currently inside, and the [drag](Web-API-HTMLElement-drag_event--8f8d16b85d.md) event fires repeatedly on the source node.
- The drag enters a valid drop target: the drop target cancels its `dragover` event to indicate that it is a valid drop target. Some form of [drop feedback](#drop_feedback) indicates the expected drop effect to the user.
- The user [performs the drop](#performing_a_drop): the [drop](Web-API-HTMLElement-drop_event--1f422d5a9a.md) event is fired on the drop target. Within this event, the target node reads the drag data.
- The [drag operation ends](#finishing_the_drag): the [dragend](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragend_event) event is fired on the source node. This event is fired regardless of whether the drop was successful or not.

## Starting a drag

The drag starts on a [draggable item](Web-API-HTML_Drag_and_Drop_API--71be6696d2.md), which can be a selection, a draggable element (including links, images, and any element with `draggable="true"`), a file from the operating system's file explorer, etc. First, the [dragstart](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragstart_event) event is fired on the _source node_, which is the draggable element or, for selections, the text node that the drag started on. If this event is canceled, then the drag operation is aborted. Otherwise, the [pointercancel](Web-API-Element-pointercancel_event--a6a629fcce.md) event is also fired on the source node.

The `dragstart` event is the only time you can modify the [dataTransfer](https://developer.mozilla.org/en-US/docs/Web/API/DragEvent/dataTransfer). For a custom draggable element, you almost always want to modify the drag data, which is covered in detail in [Modifying the drag data store](Web-API-HTML_Drag_and_Drop_API-Drag_data_store--302af9c779.md). There are two other things you can change: the [feedback image](#setting_the_drag_feedback_image) and the [allowed drop effects](#drop_effects).

In this example, we add a listener for the [dragstart](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragstart_event) event by using the `addEventListener()` method.

```html
<p draggable="true">This text <strong>may</strong> be dragged.</p>
```

```js
const draggableElement = document.querySelector('p[draggable="true"]');
draggableElement.addEventListener("dragstart", (event) => {
  event.dataTransfer.setData("text/plain", "This text may be dragged");
});
```

You could also listen to a higher ancestor as drag events bubble up as most other events do. For this reason, it is common to also check the event's target, so that dragging a selection contained within this element does not trigger the `setData` (although selecting text within the element is hard, it is not impossible):

```js
draggableElement.addEventListener("dragstart", (event) => {
  if (event.target === draggableElement) {
    event.dataTransfer.setData("text/plain", "This text may be dragged");
  }
});
```

### Setting the drag feedback image

When a drag occurs, a translucent image is generated from the source node, and follows the user's pointer during the drag. This image is created automatically, so you do not need to create it yourself. However, you can use [setDragImage()](Web-API-DataTransfer-setDragImage--24a4e05759.md) to specify a custom drag feedback image.

```js
draggableElement.addEventListener("dragstart", (event) => {
  event.dataTransfer.setDragImage(image, xOffset, yOffset);
});
```

Three arguments are necessary. The first is a reference to an image. This reference will typically be to an `<img>` element, but it can also be to a `<canvas>` or any other element. The feedback image will be generated from whatever the image looks like on screen, although for images, they will be drawn at their original size. The second and third arguments to the [setDragImage()](Web-API-DataTransfer-setDragImage--24a4e05759.md) method are offsets where the image should appear relative to the mouse pointer.

You can also use images and canvases that are not in a document. This technique is useful when drawing custom drag images using the canvas element, as in the following example:

```js
draggableElement.addEventListener("dragstart", (event) => {
  const canvas = document.createElement("canvas");
  canvas.width = canvas.height = 50;

  const ctx = canvas.getContext("2d");
  ctx.lineWidth = 4;
  ctx.moveTo(0, 0);
  ctx.lineTo(50, 50);
  ctx.moveTo(0, 50);
  ctx.lineTo(50, 0);
  ctx.stroke();

  event.dataTransfer.setDragImage(canvas, 25, 25);
});
```

In this example, we make one canvas the drag image. As the canvas is 50×50 pixels, we use offsets of half of this (`25`) so that the image appears centered on the mouse pointer.

## Dragging over elements and specifying drop targets

For the entire course of the drag operation, all device input events (such as mouse or keyboard) are suppressed. The dragged data can be moved over various elements in the document, or even elements in other documents. Whenever a new element is entered, a [dragenter](Web-API-HTMLElement-dragenter_event--1a0f1e906d.md) event is fired on that element, and a [dragleave](Web-API-HTMLElement-dragleave_event--9ccc71110b.md) event is fired on the previous element.

> [!NOTE]
> `dragleave` always fires _after_ `dragenter`, so conceptually, in between these two events, the target has entered a new element but has not exited the previous one yet.

During the drag, the [drag](Web-API-HTMLElement-drag_event--8f8d16b85d.md) event fires repeatedly at the source node, and the [dragover](Web-API-HTMLElement-dragover_event--51bb05bbd2.md) event fires repeatedly at the element the drag is currently inside. Most areas of a web page or application are not valid places to drop data, so elements by default ignore any drop that happened on it. The element can elect itself to be a valid drop target by canceling the `dragover` event. If the element is an editable text field, such as a [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) or [`<input type="text">`](../web-html/Web-HTML-Reference-Elements-input-text--c1b113d6dd.md), and the data store contains one `text/plain` item, then the element is a valid drop target by default without canceling `dragover`.

```html
<div id="drop-target">You can drag and then drop a draggable item here</div>
```

```js
const dropElement = document.getElementById("drop-target");

dropElement.addEventListener("dragover", (event) => {
  event.preventDefault();
});
```

> [!NOTE]
> The spec requires the `dragenter` event to be canceled too for a drop target, otherwise the `dragover` or `dragleave` events won't even start firing on this element; in practice no browser implements this, and the "current element" changes every time a new element is entered.

> [!NOTE]
> The spec requires that canceling the `drag` event [aborts](#a_failed_drop) the drag; in practice no browser implements this. See example below:
>
> [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTML_Drag_and_Drop_API/Drag_operations)

```html hidden live-sample___cancel_drag
<p draggable="true" id="draggable">Drag me for 1 second!</p>
<p id="output"></p>
```

```js hidden live-sample___cancel_drag
const draggableElement = document.getElementById("draggable");
const output = document.getElementById("output");
let time = null;
draggableElement.addEventListener("dragstart", (event) => {
  time = Date.now();
  output.textContent = "";
});
draggableElement.addEventListener("drag", (event) => {
  if (time !== null && Date.now() - time > 1000) {
    event.preventDefault();
    output.textContent =
      "Drag operation canceled; if you are still dragging the node, then your browser does not support canceling the drag programmatically.";
    time = null;
  }
});
```

### Conditional drop targets

You usually only want the drop target to accept drops in certain situations (for example, only if a link is being dragged). To do this, check a condition and only cancel the event when the condition is met. For example, you can check if the dragged data contains links:

```js
dropElement.addEventListener("dragover", (event) => {
  const isLink = event.dataTransfer.types.includes("text/uri-list");
  if (isLink) {
    event.preventDefault();
  }
});
```

In this example, we use the `includes` method to check if the type [`text/uri-list`](Web-API-HTML_Drag_and_Drop_API-Drag_data_store--302af9c779.md) is present in the list of types. If it is, we will cancel the event so that a drop may be allowed. If the drag data does not contain a link, the event will not be canceled, and a drop cannot occur at that location.

## Drop feedback

Now the user is dragging into a valid drop target. There are several ways in which you can indicate to the user that a drop is allowed at this location, and what might happen if the drop happens. Usually, the mouse pointer will update as necessary depending on the value of the [dropEffect](Web-API-DataTransfer-dropEffect--4e8cc06c02.md) property. Although the exact appearance depends on the user's platform, typically a plus sign icon will appear for a `copy` for example, and a "cannot drop here" icon will appear when a drop is not allowed. This mouse pointer feedback is sufficient in many cases.

### Drop effects

When dropping, there are several operations that may be performed:

- `copy`
  - : The data will be simultaneously present at the source and target locations after dropping.
- `move`
  - : The data will only be present at the target location, and will be removed from the source location.
- `link`
  - : Some form of linking will be created between the source and drop locations; there is only one instance of the data at the source location.
- `none`
  - : Nothing happens; the drop failed.

With the [dragenter](Web-API-HTMLElement-dragenter_event--1a0f1e906d.md) and [dragover](Web-API-HTMLElement-dragover_event--51bb05bbd2.md) events, the [dropEffect](Web-API-DataTransfer-dropEffect--4e8cc06c02.md) property is initialized to the effect that the user is requesting. The user can modify the desired effect by pressing modifier keys. Although the exact keys used vary by platform, typically the <kbd>Shift</kbd> and <kbd>Control</kbd> keys would be used to switch between copying, moving, and linking. The mouse pointer will change to indicate which operation is desired. For instance, for a `copy`, the cursor might appear with a plus sign next to it.

You can modify the [dropEffect](Web-API-DataTransfer-dropEffect--4e8cc06c02.md) property during the [dragenter](Web-API-HTMLElement-dragenter_event--1a0f1e906d.md) or [dragover](Web-API-HTMLElement-dragover_event--51bb05bbd2.md) events, if for example, a particular drop target only supports certain operations. You can modify the [dropEffect](Web-API-DataTransfer-dropEffect--4e8cc06c02.md) property to override the user effect, and enforce a specific drop operation to occur.

```js
target.addEventListener("dragover", (event) => {
  event.dataTransfer.dropEffect = "move";
});
```

In this example, move is the effect that is performed.

You can use the value `none` to indicate that no drop is allowed at this location. You should usually do this if the element is only temporarily not accepting drops; if it's not intended to be a drop target, you should just not cancel the event.

Note that setting `dropEffect` only indicates the desired effect _at this particular instant_; a later `dragover` dispatch may change it. To persist the choice, you must set it in every `dragover` event. Also, this effect is only _informational_, and what effects ends up being implemented depends on both the source and the target nodes (for example, if the source node cannot be modified, then even if a "move" effect is requested, it may not be possible).

For both user gestures and programmatically setting `dropEffect`, by default, all three drop effects are available. The draggable element can restrict itself to only allow certain effects by setting the [effectAllowed](Web-API-DataTransfer-effectAllowed--1304ac4a6d.md) property within a [dragstart](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragstart_event) event listener.

```js
draggableElement.addEventListener("dragstart", (event) => {
  event.dataTransfer.effectAllowed = "copyLink";
});
```

In this example, only a copy or link operation is allowed, but a move operation is not possible to be selected either via script or via user gestures.

The values of `effectAllowed` are combinations of `dropEffect`:

| Value           | Description                                                                                                                                  |
| --------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| `none`          | No operation is permitted                                                                                                                    |
| `copy`          | `copy` only                                                                                                                                  |
| `move`          | `move` only                                                                                                                                  |
| `link`          | `link` only                                                                                                                                  |
| `copyMove`      | `copy` or `move` only                                                                                                                        |
| `copyLink`      | `copy` or `link` only                                                                                                                        |
| `linkMove`      | `link` or `move` only                                                                                                                        |
| `all`           | `copy`, `move`, or `link`                                                                                                                    |
| `uninitialized` | The default value when the effect has not been set; generally equivalent to `all`, except the default `dropEffect` may not always be `copy`. |

By default, the `dropEffect` is initialized based on `effectAllowed`, in the order of `copy`, `link`, `move`, selecting the first one that is allowed. The unselected but allowed effects may also be selected as default if appropriate; for example, on Windows, holding the <kbd>Alt</kbd> key causes `link` to be used in priority. If `effectAllowed` is `uninitialized` and the dragged element is an `<a>` link, the default `dropEffect` is `link`; if `effectAllowed` is `uninitialized` and the dragged element is a selection from an editable text field, the default `dropEffect` is `move`.

```html hidden live-sample___drop_effects
<div class="sources-container">
  These are the sources with different <code>allowedEffect</code>
  <div id="sources"></div>
</div>
<div class="targets-container">
  These are the targets with different <code>dropEffect</code>
  <div id="targets"></div>
</div>
```

```css hidden live-sample___drop_effects
.sources-container,
.targets-container {
  width: calc(100% - 2rem);
  border: 2px dashed gray;
  padding: 0.5rem;
  margin: 1rem 0;
}

#sources,
#targets {
  display: grid;
  gap: 0.5rem;
  width: 100%;
}

#sources {
  grid-template-columns: 1fr 1fr 1fr;
}

#targets {
  grid-template-columns: 1fr 1fr;
}

#sources div,
#targets div {
  border: 2px solid black;
  flex: 1 0 auto;
  display: flex;
  align-items: center;
  justify-content: center;
}

#sources div {
  height: 50px;
}

#targets div {
  height: 75px;
}
```

```js hidden live-sample___drop_effects
for (const allowedEffect of [
  "none",
  "copy",
  "move",
  "link",
  "copyMove",
  "copyLink",
  "linkMove",
  "all",
  "uninitialized",
]) {
  const div = document.createElement("div");
  div.textContent = allowedEffect;
  div.draggable = true;
  div.addEventListener("dragstart", (event) => {
    event.dataTransfer.effectAllowed = allowedEffect;
  });
  document.getElementById("sources").appendChild(div);
}

for (const dropEffect of ["none", "copy", "move", "link"]) {
  const div = document.createElement("div");
  div.textContent = dropEffect;
  div.addEventListener("dragover", (event) => {
    event.preventDefault();
    event.dataTransfer.dropEffect = dropEffect;
  });
  document.getElementById("targets").appendChild(div);
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTML_Drag_and_Drop_API/Drag_operations)

### Custom drop feedback

For more complex visual effects, you can perform other operations during the [dragenter](Web-API-HTMLElement-dragenter_event--1a0f1e906d.md) event, for example, by inserting an element at the location where the drop will occur. This might be an insertion marker or an element that represents the dragged element in its new location. To do this, you could create an [`<img>`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element and insert it into the document during the [dragenter](Web-API-HTMLElement-dragenter_event--1a0f1e906d.md) event.

The [dragover](Web-API-HTMLElement-dragover_event--51bb05bbd2.md) event will fire at the element the mouse is pointing at. Naturally, you may need to move the insertion marker around inside the [dragover](Web-API-HTMLElement-dragover_event--51bb05bbd2.md) event handler as well. You can use the event's [clientX](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/clientX) and [clientY](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/clientY) properties as with other mouse events to determine the location of the mouse pointer.

Finally, the [dragleave](Web-API-HTMLElement-dragleave_event--9ccc71110b.md) event will fire at an element when the drag leaves the element. This is the time when you should remove any insertion markers or highlighting. You do not need to cancel this event. The [dragleave](Web-API-HTMLElement-dragleave_event--9ccc71110b.md) event will always fire, even if the drag is canceled, so you can always ensure that any insertion point cleanup can be done during this event.

For a practical example of using these events, see our [Kanban board example](Web-API-HTML_Drag_and_Drop_API-Kanban_board--7157f78973.md).

## Performing a drop

When the user releases the mouse, the drag and drop operation ends.

In order for the drop to be _potentially successful_, the drop must happen over a valid [drop target](#dragging_over_elements_and_specifying_drop_targets), and the `dropEffect` must not be `none` at the time of mouse release. Otherwise, the drop operation is considered [failed](#a_failed_drop).

If the drop is potentially successful, a [drop](Web-API-HTMLElement-drop_event--1f422d5a9a.md) event is fired on the drop target. You need to cancel this event using `preventDefault()` in order for the drop to be considered actually successful. Otherwise, the drop is also considered successful if the drop was dropping text (the data contains a `text/plain` item) into an editable text field. In this case, the text is inserted into the field (either at the cursor position or at the end, depending on platform conventions) and, if the `dropEffect` is `move` while the source is a selection within an editable region, the source is removed. Otherwise, for all other drag data and drop targets, the drop is considered failed.

During the [drop](Web-API-HTMLElement-drop_event--1f422d5a9a.md) event, you should retrieve the desired data from the drag data store using [DataTransfer.getData()](Web-API-DataTransfer-getData--e36582aa7e.md), and insert it at the drop location. You can use the [dropEffect](Web-API-DataTransfer-dropEffect--4e8cc06c02.md) property to determine which drag operation was desired. The `drop` event is the only time when you can read the drag data store, other than `dragstart`.

```js
target.addEventListener("drop", (event) => {
  event.preventDefault();
  const data = event.dataTransfer.getData("text/plain");
  target.textContent = data;
});
```

In the example here, once the data has been retrieved, we insert the string as the textual content of the target. This has the effect of inserting the dragged text where it was dropped, assuming that the drop target is an area of text such as a `p` or `div` element.

The `getData()` method returns an empty string if the data store does not contain data of the specified type. If you implemented [conditional drop targets](#conditional_drop_targets), this situation should not occur, because the drop target should only accept drops when the desired data is present.

You can retrieve other types of data as well. If the data is a link, it should have the type [`text/uri-list`](Web-API-HTML_Drag_and_Drop_API-Drag_data_store--302af9c779.md). You could then insert a link into the content.

```js
target.addEventListener("drop", (event) => {
  event.preventDefault();
  const lines = event.dataTransfer.getData("text/uri-list").split("\r\n");
  lines
    .filter((line) => !line.startsWith("#"))
    .forEach((line) => {
      const link = document.createElement("a");
      link.href = line;
      link.textContent = line;
      target.appendChild(link);
    });
});
```

For more information about how to read drag data, see [Working with the drag data store](Web-API-HTML_Drag_and_Drop_API-Drag_data_store--302af9c779.md).

It is also the source and the target elements' responsibility to collaborate to implement the `dropEffect`—the source listens for the `dragend` event and the target listens for the `drop` event. For example, if the `dropEffect` is `move`, then one of these elements must remove the dragged item from its old location (usually the source element itself, because the target element doesn't necessarily know or have control over the source).

<!-- TODO: default action of dropping files/links into browsers -->

## A failed drop

The drag-and-drop operation is considered failed if one of the following is true:

1. The user pressed the <kbd>Escape</kbd> key
2. The drop happened outside of a valid [drop target](#dragging_over_elements_and_specifying_drop_targets)
3. The drop effect was `none` at the time of mouse release
4. The `drop` event was not canceled and the drop was not dropping text (containing a `text/plain` data) into an editable text field (see [performing a drop](#performing_a_drop))

For cases 1 and 3, if the abortion happens while hovering over a valid drop target, the drop target receives a [dragleave](Web-API-HTMLElement-dragleave_event--9ccc71110b.md) event, as if the drop no longer happens over it, so that it can clean up any [drop feedback](#custom_drop_feedback). In all cases, the `dropEffect` is set to `none` for subsequent events.

Afterwards, a [dragend](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragend_event) event is fired at the source node. The browser may display an animation of the dragged selection going back to the source of the drag-and-drop operation.

## Finishing the drag

Once the drag is complete, a [dragend](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragend_event) event is fired at the source of the drag (the same element that received the [dragstart](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragstart_event) event). This event will fire regardless of whether the drag succeeded.

If the [dropEffect](Web-API-DataTransfer-dropEffect--4e8cc06c02.md) property has the value `none` during a [dragend](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragend_event), then the drag was canceled. Otherwise, the effect specifies which operation was performed. The source can use this information after a `move` operation to remove the dragged item from the old location.

A drop can occur inside the same window or over another application. The [dragend](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragend_event) event will always fire regardless. The event's [screenX](Web-API-MouseEvent-screenX--ea97d91402.md) and [screenY](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/screenY) properties will be set to the screen coordinates where the drop occurred.

After the [dragend](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragend_event) event has finished propagating, the drag and drop operation is complete.

## See also

- [HTML Drag and Drop API (Overview)](Web-API-HTML_Drag_and_Drop_API--71be6696d2.md)
- [Working with the drag data store](Web-API-HTML_Drag_and_Drop_API-Drag_data_store--302af9c779.md)

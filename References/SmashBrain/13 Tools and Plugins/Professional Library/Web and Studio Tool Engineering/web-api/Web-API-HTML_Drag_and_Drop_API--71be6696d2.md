---
title: MDN — HTML Drag and Drop API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTML_Drag_and_Drop_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bade3b7a67bc67b348917afc18a495c5001c9a4c69c156dd066364a3e5e4bf0b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1329
---

# MDN — HTML Drag and Drop API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Clipboard API](Web-API-Clipboard_API--12be9dc917.md) · [DataTransfer](Web-API-DataTransfer--cceb46f6c4.md) · [DataTransfer: setData() method](Web-API-DataTransfer-setData--e26616ba92.md) · [DataTransferItem](Web-API-DataTransferItem--502d6c3a04.md) · [DataTransferItemList](Web-API-DataTransferItemList--b272e7752f.md) · [DragEvent](Web-API-DragEvent--80a300d580.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTML_Drag_and_Drop_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/html_drag_and_drop_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/html_drag_and_drop_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- spec-urls: `https://html.spec.whatwg.org/multipage/dnd.html`

## Reference text

[MDN DefaultAPISidebar — HTML Drag and Drop API](https://developer.mozilla.org/en-US/docs/Web/API/HTML_Drag_and_Drop_API)

**HTML Drag and Drop** interfaces enable applications to use drag-and-drop features in browsers.

The user may select _draggable_ elements with a mouse, drag those elements to a _droppable_ element, and drop them by releasing the mouse button. A translucent representation of the _draggable_ elements follows the pointer during the drag operation.

You can customize which elements can become _draggable_, the type of feedback the _draggable_ elements produce, and the _droppable_ elements.

This overview of HTML Drag and Drop includes a description of the interfaces, basic steps to add drag-and-drop support to an application, and an interoperability summary of the interfaces.

## Concepts and usage

On the surface, Drag and Drop actually has three distinct use cases: [dragging elements within a page](Web-API-HTML_Drag_and_Drop_API-Kanban_board--7157f78973.md), dragging data out of a page, and [dragging data into a page](Web-API-HTML_Drag_and_Drop_API-File_drag_and_drop--2eb02577ea.md). They have subtly different requirements and implementations. However, the Drag and Drop API provides a unified model to think about all these interactions.

At its core, a drag operation involves three things:

- The [item being dragged](#draggable_items)
- The [underlying data to be transferred](#drag_data_store)
- The [drop target](#drop_target)

It's not necessarily true that all three are under your control, or you need to define them yourself:

- When dragging external data into a page, there's no draggable item to be defined (for example, it could be a file in the operating system's file explorer).
- When dragging elements within a page, you often don't need to define any transferred data; you just manipulate the dragged element.
- When dragging out of the page, there's no drop target to be defined.

We'll look at how each one can be defined and used.

### Drag events

HTML drag-and-drop uses the [DOM event model](Web-API-Event--dafe6b375e.md) and _[drag events](Web-API-DragEvent--80a300d580.md)_ inherited from [mouse events](Web-API-MouseEvent--5b838f2f0a.md). During drag operations, several event types are fired, and some events might fire many times, such as the [drag](Web-API-HTMLElement-drag_event--8f8d16b85d.md) and [dragover](Web-API-HTMLElement-dragover_event--51bb05bbd2.md) events.

| Event                                                   | Fires when...                                                                              |
| ------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| [dragstart](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragstart_event) | ...the [draggable item](#draggable_items) starts to be dragged.                            |
| [drag](Web-API-HTMLElement-drag_event--8f8d16b85d.md)           | ...the draggable item is being dragged (fires repeatedly).                                 |
| [dragenter](Web-API-HTMLElement-dragenter_event--1a0f1e906d.md) | ...the element has a draggable item entering it.                                           |
| [dragleave](Web-API-HTMLElement-dragleave_event--9ccc71110b.md) | ...the element has a draggable item leaving it.                                            |
| [dragover](Web-API-HTMLElement-dragover_event--51bb05bbd2.md)   | ...the element has a draggable item being dragged over it (fires repeatedly).              |
| [drop](Web-API-HTMLElement-drop_event--1f422d5a9a.md)           | ...the element is a [drop target](#drop_target) and the draggable item is dropped over it. |
| [dragend](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragend_event)     | ...the draggable item stops being dragged.                                                 |

> [!NOTE]
> The `dragstart`, `drag`, and `dragend` events are fired on the dragged item, and therefore can't fire when dragging a file into the browser from the OS.
>
> Similarly, the `dragenter`, `dragleave`, `dragover`, and `drop` events are fired on elements that are potential drop targets, and therefore can't fire when dragging an item out of the browser.

For more information, see [Drag operations](Web-API-HTML_Drag_and_Drop_API-Drag_operations--fff4e2a15f.md).

### Draggable items

In HTML, images, links, and selections are draggable by default. To make an arbitrary element draggable, set the [`draggable`](../web-html/Web-HTML-Reference-Global_attributes-draggable--3a9c3fe2f7.md) attribute to the value `"true"`.

```html live-sample___draggable_element live-sample___drop_target
<p id="p1" draggable="true">This element is draggable.</p>
```

At this point, the element already has the dragging appearance, although it has no behavior defined yet:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTML_Drag_and_Drop_API)

For images and links, `draggable` defaults to `true`, so you would only set it to `false` to disable dragging of these elements. For non-draggable elements, the "dragging" gesture usually selects the text instead.

> [!NOTE]
> When an element is made draggable, text or other elements within it can no longer be selected in the normal way by clicking and dragging with the mouse. Instead, the user must hold down the <kbd>Alt</kbd> key to select text with the mouse, or use the keyboard.

A selection is also draggable. In this case, the _source node_, or the node on which various events such as `dragstart` and `dragend` are fired, is the text node that the drag started on. The selection can partially or fully contain multiple nodes, including text nodes and element nodes, which are all considered dragged simultaneously.

As aforementioned, the dragged item can also be something not on a webpage—for example, a file in the operating system's file explorer. However, only items on the webpage can cause the [dragstart](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragstart_event) and [dragend](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragend_event) events to fire.

For more information, see the [Drag operations guide](Web-API-HTML_Drag_and_Drop_API-Drag_operations--fff4e2a15f.md).

### Drag data store

You can't transfer JavaScript objects directly to arbitrary webpages, and surely not to external applications, so to transfer data in and out of the webpage, the data must be serialized to a string (or as a [File](Web-API-File--8e419181af.md)). In drag and drop, this string is encapsulated in a [DataTransferItem](Web-API-DataTransferItem--502d6c3a04.md) object, which also defines a particular `type`—typically a MIME type such as `text/html`—that defines how the string should be interpreted.

Each drag and drop operation has an associated _drag data store_, which is a [DataTransfer](Web-API-DataTransfer--cceb46f6c4.md) object accessible via the [DragEvent](Web-API-DragEvent--80a300d580.md)'s [dataTransfer](https://developer.mozilla.org/en-US/docs/Web/API/DragEvent/dataTransfer) property. For the default-draggable items such as images, links, and selections, the drag data is already defined by the browser; for custom draggable elements defined using the `draggable` attribute, you must define the drag data yourself. The only time to make any modifications to the data store is within the [dragstart](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragstart_event) handler—for the `dataTransfer` of any other drag event, the data store is unmodifiable.

The [setData()](Web-API-DataTransfer-setData--e26616ba92.md) method can be used to add an item to the drag data, as shown in the following example.

```js live-sample___drop_target
function dragstartHandler(ev) {
  // Add different types of drag data
  ev.dataTransfer.setData("text/plain", ev.target.innerText);
  ev.dataTransfer.setData("text/html", ev.target.outerHTML);
  ev.dataTransfer.setData(
    "text/uri-list",
    ev.target.ownerDocument.location.href,
  );
}

const p1 = document.getElementById("p1");
p1.addEventListener("dragstart", dragstartHandler);
```

Furthermore, the only time you can _read_ from the data store, apart from the `dragstart` event, is during the `drop` event (allowing the drop target to retrieve the data). For all other events, the data store cannot be accessed.

For more information, read [Working with the drag data store](Web-API-HTML_Drag_and_Drop_API-Drag_data_store--302af9c779.md).

### Drop target

A _drop target_ is an element on which a user can drop a dragged item. By default, most elements are not drop targets, and if you release the drag, a "fly-back" animation displays, indicating that the drag and drop failed. Any element can become a drop target by canceling the [dragover](Web-API-HTMLElement-dragover_event--51bb05bbd2.md) event that fires on it with `preventDefault()`.

The [drop](Web-API-HTMLElement-drop_event--1f422d5a9a.md) event only fires on drop targets, and it is the only time you can read the drag data store.

The following example shows a minimal valid drop target, and also combines the code from the previous examples.

```html live-sample___drop_target
<p id="target">Drop Zone</p>
```

```js live-sample___drop_target
const target = document.getElementById("target");

// Cancel dragover so that drop can fire
target.addEventListener("dragover", (ev) => {
  ev.preventDefault();
});
target.addEventListener("drop", (ev) => {
  ev.preventDefault();
  const data = ev.dataTransfer.getData("text/plain");
  ev.target.append(data);
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTML_Drag_and_Drop_API)

For more information, see [Specifying drop targets](Web-API-HTML_Drag_and_Drop_API-Drag_operations--fff4e2a15f.md).

## Guides

- [Drag operations](Web-API-HTML_Drag_and_Drop_API-Drag_operations--fff4e2a15f.md)
  - : Describes the steps that occur during a drag and drop operation, and what the application is supposed to do within each handler.
- [Working with the drag data store](Web-API-HTML_Drag_and_Drop_API-Drag_data_store--302af9c779.md)
  - : Describes how to read and write to the drag data store during a drag and drop operation.
- [File drag and drop](Web-API-HTML_Drag_and_Drop_API-File_drag_and_drop--2eb02577ea.md)
  - : A hands-on guide implementing a basic interface accepting file drops.
- [Kanban board with drag and drop](Web-API-HTML_Drag_and_Drop_API-Kanban_board--7157f78973.md)
  - : A hands-on guide implementing a Kanban board involving dragging and dropping elements within a webpage.

## Interfaces

- [DragEvent](Web-API-DragEvent--80a300d580.md)
  - : The event object passed to drag event handlers.
- [DataTransfer](Web-API-DataTransfer--cceb46f6c4.md)
  - : Holds any data transferred between contexts, consisting of text items and file items. Initially designed for drag and drop, it is now also used in other contexts such as [Clipboard API](Web-API-Clipboard_API--12be9dc917.md).
- [DataTransferItem](Web-API-DataTransferItem--502d6c3a04.md)
  - : Represents one item in the drag data store, which can be a text item or a file item.
- [DataTransferItemList](Web-API-DataTransferItemList--b272e7752f.md)
  - : Represents the list of [DataTransferItem](Web-API-DataTransferItem--502d6c3a04.md) objects in the drag data store.

## Examples

- [Copying and moving elements with the `DataTransfer` interface](https://mdn.github.io/dom-examples/drag-and-drop/copy-move-DataTransfer.html)
- [Copying and moving elements with the `DataTransferListItem` interface](https://mdn.github.io/dom-examples/drag-and-drop/copy-move-DataTransferItemList.html)

Reference pages for each interface also have individual examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTML_Drag_and_Drop_API)

## See also

- [Drag Operations](Web-API-HTML_Drag_and_Drop_API-Drag_operations--fff4e2a15f.md)
- [Working with the drag data store](Web-API-HTML_Drag_and_Drop_API-Drag_data_store--302af9c779.md)
- [HTML Living Standard: Drag and Drop](https://html.spec.whatwg.org/multipage/interaction.html#dnd)
- [Drag and Drop interoperability data from CanIUse](https://caniuse.com/#search=draganddrop)

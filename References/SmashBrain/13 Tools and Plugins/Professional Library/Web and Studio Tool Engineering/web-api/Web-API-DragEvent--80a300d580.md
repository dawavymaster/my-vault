---
title: MDN — DragEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DragEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3d32c237905a4712e3cab3ca48a0c31763ac3a531d8d469f1d6ebcc25301c4bf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 342
---

# MDN — DragEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DataTransfer](Web-API-DataTransfer--cceb46f6c4.md) · [Event](Web-API-Event--dafe6b375e.md) · [HTMLElement: drag event](Web-API-HTMLElement-drag_event--8f8d16b85d.md) · [HTMLElement: dragenter event](Web-API-HTMLElement-dragenter_event--1a0f1e906d.md) · [HTMLElement: dragleave event](Web-API-HTMLElement-dragleave_event--9ccc71110b.md) · [HTMLElement: dragover event](Web-API-HTMLElement-dragover_event--51bb05bbd2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DragEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dragevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dragevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.DragEvent`

## Reference text

The **`DragEvent`** interface is a [DOM event](Web-API-Event--dafe6b375e.md) that represents a drag and drop interaction. The user initiates a drag by placing a pointer device (such as a mouse) on the touch surface and then dragging the pointer to a new location (such as another DOM element). Applications are free to interpret a drag and drop interaction in an application-specific way.

This interface inherits properties from [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md) and [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DragEvent)

## Instance properties

- [DragEvent.dataTransfer](https://developer.mozilla.org/en-US/docs/Web/API/DragEvent/dataTransfer) *[read-only]*
  - : The data that is transferred during a drag and drop interaction.

## Constructors

Although this interface has a constructor, it is not possible to create a useful DataTransfer object from script, since [DataTransfer](Web-API-DataTransfer--cceb46f6c4.md) objects have a processing and security model that is coordinated by the browser during drag-and-drops.

- [DragEvent()](https://developer.mozilla.org/en-US/docs/Web/API/DragEvent/DragEvent)
  - : Creates a synthetic and untrusted DragEvent.

## Event types

- [drag](Web-API-HTMLElement-drag_event--8f8d16b85d.md)
  - : This event is fired repeatedly when an element or text selection is being dragged. The firing frequency depends on the browser, operating system, and pointer movement; do not rely on a fixed interval.
- [dragend](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragend_event)
  - : This event is fired when a drag operation is being ended (by releasing a mouse button or hitting the escape key).
- [dragenter](Web-API-HTMLElement-dragenter_event--1a0f1e906d.md)
  - : This event is fired when a dragged element or text selection enters a valid drop target.
- [dragleave](Web-API-HTMLElement-dragleave_event--9ccc71110b.md)
  - : This event is fired when a dragged element or text selection leaves a valid drop target.
- [dragover](Web-API-HTMLElement-dragover_event--51bb05bbd2.md)
  - : This event is fired repeatedly while an element or text selection is being dragged over a potential drop target. The firing frequency depends on the browser, operating system, and pointer movement; do not rely on a fixed interval.
- [dragstart](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragstart_event)
  - : This event is fired when the user starts dragging an element or text selection.
- [drop](Web-API-HTMLElement-drop_event--1f422d5a9a.md)
  - : This event is fired when an element or text selection is dropped on a valid drop target.

## Example

An Example of each property, constructor, event type and global event handlers is included in their respective reference page.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DragEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DragEvent)

## See also

- [Drag and drop](Web-API-HTML_Drag_and_Drop_API--71be6696d2.md)
- [Drag Operations](Web-API-HTML_Drag_and_Drop_API-Drag_operations--fff4e2a15f.md)
- [Working with the drag data store](Web-API-HTML_Drag_and_Drop_API-Drag_data_store--302af9c779.md)

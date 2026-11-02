---
title: MDN — `draggable` HTML global attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/draggable
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1042d15d23d940ff899225a13474d2aa9f74e72244c50e5f48165349478096ee
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 230
---

# MDN — `draggable` HTML global attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [HTML Drag and Drop API](../web-api/Web-API-HTML_Drag_and_Drop_API--71be6696d2.md) · [Drag operations](../web-api/Web-API-HTML_Drag_and_Drop_API-Drag_operations--fff4e2a15f.md) · [Global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md) · [SVG: Scalable Vector Graphics](../web-svg/Web-SVG--08f1599d21.md) · [Namespaces crash course](../web-svg/Web-SVG-Guides-Namespaces_crash_course--d993acc4c7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/draggable) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/draggable/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/draggable/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `html.global_attributes.draggable`

## Reference text

The **`draggable`** [global attribute](Web-HTML-Reference-Global_attributes--780384c16d.md) is an [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) attribute that indicates whether the element can be dragged, either with native browser behavior or the [HTML Drag and Drop API](../web-api/Web-API-HTML_Drag_and_Drop_API--71be6696d2.md).

The `draggable` attribute may be applied to elements that strictly fall under the [HTML namespace](https://developer.mozilla.org/en-US/docs/Glossary/Namespace), which means that it cannot be applied to [SVGs](../web-svg/Web-SVG--08f1599d21.md).
For more information about what namespace declarations look like, and what they do, see [Namespace crash course](../web-svg/Web-SVG-Guides-Namespaces_crash_course--d993acc4c7.md).

`draggable` can have the following values:

- `true`: the element can be dragged.
- `false`: the element cannot be dragged.

> [!WARNING]
> This attribute is _[enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md)_ and not _Boolean_. A value of `true` or `false` is mandatory, and shorthand like `<img draggable>` is forbidden. The correct usage is `<img draggable="true">`.

If this attribute is not set, its default value is `auto`, which means drag behavior is the default browser behavior: only text selections, images, and links can be dragged. For other elements, the event [ondragstart](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragstart_event) must be set for drag and drop to work, as shown in this [comprehensive example](../web-api/Web-API-HTML_Drag_and_Drop_API-Drag_operations--fff4e2a15f.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/draggable)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/draggable)

## See also

- All [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

---
title: 'MDN — IntersectionObserver: root property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/root
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e271910c321472927a9b7f0a93543b999762ec80be40a0437bbf0ade1f887e23
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 191
---

# MDN — IntersectionObserver: root property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Viewport](../glossary/Glossary-Viewport--80a2af57d9.md) · [Document](Web-API-Document--50ea3a2869.md) · [Element](Web-API-Element--269bf6482f.md) · [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md) · [IntersectionObserver: IntersectionObserver() constructor](Web-API-IntersectionObserver-IntersectionObserver--c4dd23bb95.md) · [Timing element visibility with the Intersection Observer API](Web-API-Intersection_Observer_API-Timing_element_visibility--4fd5055876.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/root) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/intersectionobserver/root/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/intersectionobserver/root/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.IntersectionObserver.root`

## Reference text

The **`root`** read-only property of the [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md) interface identifies the [Element](Web-API-Element--269bf6482f.md) or [Document](Web-API-Document--50ea3a2869.md) whose bounds are treated as the [bounding box](https://developer.mozilla.org/en-US/docs/Glossary/bounding%20box) of the [viewport](../glossary/Glossary-Viewport--80a2af57d9.md) for the element which is the observer's target.

If the `root` is `null`, then the bounds of the actual document viewport are used.

## Value

An [Element](Web-API-Element--269bf6482f.md) or [Document](Web-API-Document--50ea3a2869.md) object whose bounding box is used as the bounds of the viewport for the purposes of determining how much of the target element is visible.
The intersection of this bounding rectangle, offset by any margins specified in the options passed to the [IntersectionObserver()](Web-API-IntersectionObserver-IntersectionObserver--c4dd23bb95.md) constructor, the target element's bounds, minus the bounds of every element or other object which overlaps the target element, is considered to be the visible area of the target element.

If `root` is `null`, then the owning document is used as the root, and the bounds its viewport (that is, the visible area of the document) are used as the root bounds.

## Examples

This example sets the [border](../web-css/Web-CSS-Reference-Properties-border--0cf5caaf6b.md) of the intersection observer's root element to be a 2-pixel medium green line.

```js
observer.root.style.border = "2px solid #44aa44";
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/root)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/root)

## See also

- [Timing element visibility with the Intersection Observer API](Web-API-Intersection_Observer_API-Timing_element_visibility--4fd5055876.md)

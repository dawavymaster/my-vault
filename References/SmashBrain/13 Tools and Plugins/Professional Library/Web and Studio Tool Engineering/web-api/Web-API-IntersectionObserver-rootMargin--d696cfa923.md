---
title: 'MDN — IntersectionObserver: rootMargin property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/rootMargin
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 006bfaaf516e2dc6b50bc2fa8f73843827cacfdef9f875ebbe718e045a2308c3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 275
---

# MDN — IntersectionObserver: rootMargin property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md) · [IntersectionObserver: root property](Web-API-IntersectionObserver-root--1497119de3.md) · [Intersection Observer API](Web-API-Intersection_Observer_API--1f86403826.md) · [`margin` CSS property](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/rootMargin) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/intersectionobserver/rootmargin/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/intersectionobserver/rootmargin/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.IntersectionObserver.rootMargin`

## Reference text

The **`rootMargin`** read-only property of the [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md) interface is a string with syntax similar to that of the CSS [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md) property.

Each side of the rectangle represented by `rootMargin` is added to the corresponding side in the [root](Web-API-IntersectionObserver-root--1497119de3.md) element's [bounding box](https://developer.mozilla.org/en-US/docs/Glossary/bounding%20box) before the intersection test is performed.
This lets you, for example, adjust the bounds outward so that the target element is considered 100% visible even if a certain number of pixels worth of width or height is clipped away, or treat the target as partially hidden if an edge is too close to the edge of the root's bounding box.

See [how intersections are calculated](Web-API-Intersection_Observer_API--1f86403826.md) for a more in-depth look at the root margin and how it works with the root's bounding box.

## Value

A string, formatted similarly to the CSS [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md) property's value, which contains offsets for one or more sides of the root's bounding box.
These offsets are added to the corresponding values in the root's bounding box before the intersection between the resulting rectangle and the target element's bounds.

The string returned by this property may not match the one specified when the [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md) was instantiated.
For example, the result always contains four components, though the input may have fewer.

If `rootMargin` isn't specified when the object was instantiated, it defaults to the string `"0px 0px 0px 0px"`, meaning that the intersection will be computed between the root element's unmodified bounds rectangle and the target's bounds.
[How intersections are calculated](Web-API-Intersection_Observer_API--1f86403826.md) describes how the `rootMargin` is used in more detail.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/rootMargin)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/rootMargin)

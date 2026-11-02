---
title: 'MDN — IntersectionObserver: trackVisibility property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/trackVisibility
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5aea164de656ef104c5e9fcdf34317dee24fec9c57cf3a6be257d7912d39b92a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 192
upstream_status:
- experimental
---

# MDN — IntersectionObserver: trackVisibility property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md) · [IntersectionObserver: IntersectionObserver() constructor](Web-API-IntersectionObserver-IntersectionObserver--c4dd23bb95.md) · [Timing element visibility with the Intersection Observer API](Web-API-Intersection_Observer_API-Timing_element_visibility--4fd5055876.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/trackVisibility) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/intersectionobserver/trackvisibility/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/intersectionobserver/trackvisibility/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.IntersectionObserver.trackVisibility`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/trackVisibility)

The **`trackVisibility`** read-only property of the [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md) interface indicates whether the observer is tracking target visibility in addition to element intersections.

## Value

`true` if visibility is being tracked for intersection calculations, and `false` otherwise.

The value is set using the [`option.trackVisibility`](Web-API-IntersectionObserver-IntersectionObserver--c4dd23bb95.md) argument to the `IntersectionObserver()` constructor.

## Description

When not tracking visibility, the observer provides notifications when the target element is scrolled into the root element's viewport.
However this doesn't tell you if the target element has compromised visibility — it might be partially covered by another element, have reduced opacity, or be distorted by a filter, transform, or other modification.

When tracking visibility, only elements that the browser considers to be visible are shown as intersecting.
The algorithm is conservative, and may omit elements that are technically visible, such as those with only a slight opacity reduction.

Note that the calculation of visibility is computationally expensive.
To avoid the operation running too often, a [delay](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/delay) is used to limit the minimum reporting period.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/trackVisibility)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/trackVisibility)

## See also

- [Timing element visibility with the Intersection Observer API](Web-API-Intersection_Observer_API-Timing_element_visibility--4fd5055876.md)

---
title: 'MDN — SnapEvent: snapTargetInline property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SnapEvent/snapTargetInline
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 187169eb9e3510b238d7f39472b5ff27b69ea56c61c4d10d8ba279034d81d476
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 219
upstream_status:
- experimental
---

# MDN — SnapEvent: snapTargetInline property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: scrollsnapchange event](Web-API-Element-scrollsnapchange_event--fe58395eb1.md) · [Element: scrollsnapchanging event](Web-API-Element-scrollsnapchanging_event--817be072fd.md) · [Node](Web-API-Node--b814dc1657.md) · [SnapEvent](Web-API-SnapEvent--7a93be6b50.md) · [CSS scroll snap](../web-css/Web-CSS-Guides-Scroll_snap--4f97903a2d.md) · [Using scroll snap events](../web-css/Web-CSS-Guides-Scroll_snap-Using_scroll_snap_events--b5dc4c6e07.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SnapEvent/snapTargetInline) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/snapevent/snaptargetinline/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/snapevent/snaptargetinline/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SnapEvent.snapTargetInline`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/SnapEvent/snapTargetInline)

The **`snapTargetInline`** read-only property of the
[SnapEvent](Web-API-SnapEvent--7a93be6b50.md) interface returns a reference to the element snapped to in the inline direction when the event fired.

Specifically:

- In the case of the [scrollsnapchanging](Web-API-Element-scrollsnapchanging_event--817be072fd.md) event, this refers to a pending inline-direction snap target (i.e., it will be selected when the current scroll gesture ends).
- In the case of the [scrollsnapchange](Web-API-Element-scrollsnapchange_event--fe58395eb1.md) event, this refers to a newly-selected inline-direction snap target.

The property values available on `SnapEvent` correspond directly to the value of the [scroll-snap-type](../web-css/Web-CSS-Reference-Properties-scroll-snap-type--fde7266e02.md) CSS property set on the scroll container. `snapTargetInline` only returns an element reference if the snap axis is specified as `inline` (or a physical axis value that equates to `inline` in the current writing mode) or `both`.

## Value

A [Node](Web-API-Node--b814dc1657.md) representing the snapped element, or `null` if scroll snapping only occurs in the block direction so no element is snapped to in the inline direction.

If the snapped element was a pseudo-element, the returned `Node` will be the owning element of that pseudo-element.

## Examples

See the main [SnapEvent](Web-API-SnapEvent--7a93be6b50.md) page for brief examples, and our [Using scroll snap events](../web-css/Web-CSS-Guides-Scroll_snap-Using_scroll_snap_events--b5dc4c6e07.md) guide for full examples and explanation.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SnapEvent/snapTargetInline)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SnapEvent/snapTargetInline)

## See also

- [scrollsnapchanging](Web-API-Element-scrollsnapchanging_event--817be072fd.md) event
- [scrollsnapchange](Web-API-Element-scrollsnapchange_event--fe58395eb1.md) event
- [CSS scroll snap module](../web-css/Web-CSS-Guides-Scroll_snap--4f97903a2d.md)
- [Scroll Snap Events](https://developer.chrome.com/blog/scroll-snap-events) on developer.chrome.com (2024)

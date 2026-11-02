---
title: MDN — SnapEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SnapEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d764af5fe54da62ad0d7f4c7da8e2b5fdfd99396e2843b4b2b3fceef42d34702
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 424
upstream_status:
- experimental
---

# MDN — SnapEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Scroll container](../glossary/Glossary-Scroll_container--a79b6c362a.md) · [Element: className property](Web-API-Element-className--599118da3e.md) · [Element: scrollsnapchange event](Web-API-Element-scrollsnapchange_event--fe58395eb1.md) · [Element: scrollsnapchanging event](Web-API-Element-scrollsnapchanging_event--817be072fd.md) · [Event](Web-API-Event--dafe6b375e.md) · [SnapEvent: SnapEvent() constructor](Web-API-SnapEvent-SnapEvent--1a3caae6d6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SnapEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/snapevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/snapevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SnapEvent`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/SnapEvent)

The **`SnapEvent`** interface defines the event object for the [scrollsnapchanging](Web-API-Element-scrollsnapchanging_event--817be072fd.md) and [scrollsnapchange](Web-API-Element-scrollsnapchange_event--fe58395eb1.md) events. Respectively, these fire on a [scroll container](../glossary/Glossary-Scroll_container--a79b6c362a.md) when the browser determines that a new scroll snap target is pending (will be selected when the current scroll gesture ends), and when a new snap target is selected.

These events can be used to run code in response to new elements being snapped to; `SnapEvent` exposes references to the element snapped to in the inline and/or block direction. The property values available on `SnapEvent` correspond directly to the value of the [scroll-snap-type](../web-css/Web-CSS-Reference-Properties-scroll-snap-type--fde7266e02.md) CSS property set on the scroll container:

- If the snap axis is specified as `block` (or a physical axis value that equates to `block` in the current writing mode), only [snapTargetBlock](Web-API-SnapEvent-snapTargetBlock--1dc68748bf.md) returns an element reference.
- If the snap axis is specified as `inline` (or a physical axis value that equates to `inline` in the current writing mode), only [snapTargetInline](Web-API-SnapEvent-snapTargetInline--45e2b0c580.md) returns an element reference.
- If the snap axis is specified as `both`, `snapTargetBlock` and `snapTargetInline` return an element reference.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SnapEvent)

## Constructor

- [SnapEvent()](Web-API-SnapEvent-SnapEvent--1a3caae6d6.md) *[experimental]*
  - : Creates a new `SnapEvent` object instance.

## Instance properties

_Inherits properties from its parent, [Event](Web-API-Event--dafe6b375e.md)._

- [snapTargetBlock](Web-API-SnapEvent-snapTargetBlock--1dc68748bf.md) *[read-only]* *[experimental]*
  - : Returns a reference to the element snapped to in the block direction when the event fired, or `null` if scroll snapping only occurs in the inline direction so no element is snapped to in the block direction.
- [snapTargetInline](Web-API-SnapEvent-snapTargetInline--45e2b0c580.md) *[read-only]* *[experimental]*
  - : Returns a reference to the element snapped to in the inline direction when the event fired, or `null` if scroll snapping only occurs in the block direction so no element is snapped to in the inline direction.

## Examples

### `scrollsnapchanging` example

In the following `scrollsnapchanging` handler function snippet, we set the [snapTargetBlock](Web-API-SnapEvent-snapTargetBlock--1dc68748bf.md) element's `class` attribute to `pending` using the [Element.className](Web-API-Element-className--599118da3e.md) property, which could be used to style the element differently when it becomes a pending snap target.

Note that this handler is intended to be set on a block-direction scroll container (vertically-scrolling if the page is set to a horizontal [writing-mode](../web-css/Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md)), therefore only the `snapTargetBlock` element will change between multiple events firing. [SnapEvent.snapTargetInline](Web-API-SnapEvent-snapTargetInline--45e2b0c580.md) will return `null`, because no snapping occurs in the inline direction.

```js
scrollingElem.addEventListener("scrollsnapchanging", (event) => {
  // Set current pending snap target class to "pending"
  event.snapTargetBlock.className = "pending";

  // Logs the new pending block-direction snap target element
  console.log(event.snapTargetBlock);

  // Logs null; no inline snapping occurs
  console.log(event.snapTargetInline);
});
```

### `scrollsnapchange` example

In the following `scrollsnapchange` handler function snippet, we set a `selected` class on the [SnapEvent.snapTargetBlock](Web-API-SnapEvent-snapTargetBlock--1dc68748bf.md) element, which could be used to style a newly-selected snap target to look like it has been selected (for example, with an animation).

```js
scrollingElem.addEventListener("scrollsnapchange", (event) => {
  event.snapTargetBlock.className = "selected";
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SnapEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SnapEvent)

## See also

- [scrollsnapchanging](Web-API-Element-scrollsnapchanging_event--817be072fd.md) event
- [scrollsnapchange](Web-API-Element-scrollsnapchange_event--fe58395eb1.md) event
- [CSS scroll snap module](../web-css/Web-CSS-Guides-Scroll_snap--4f97903a2d.md)
- [Using scroll snap events](../web-css/Web-CSS-Guides-Scroll_snap-Using_scroll_snap_events--b5dc4c6e07.md)
- [Scroll Snap Events](https://developer.chrome.com/blog/scroll-snap-events) on developer.chrome.com (2024)

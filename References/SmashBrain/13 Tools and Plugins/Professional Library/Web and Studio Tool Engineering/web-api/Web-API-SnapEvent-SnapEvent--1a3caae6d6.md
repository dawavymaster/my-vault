---
title: 'MDN — SnapEvent: SnapEvent() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SnapEvent/SnapEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d6bb98adc7d6e71b8759810115f041ced71c2f2e2bbcedd2f32224940f329646
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 167
upstream_status:
- experimental
---

# MDN — SnapEvent: SnapEvent() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: scrollsnapchange event](Web-API-Element-scrollsnapchange_event--fe58395eb1.md) · [Element: scrollsnapchanging event](Web-API-Element-scrollsnapchanging_event--817be072fd.md) · [SnapEvent](Web-API-SnapEvent--7a93be6b50.md) · [CSS scroll snap](../web-css/Web-CSS-Guides-Scroll_snap--4f97903a2d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SnapEvent/SnapEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/snapevent/snapevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/snapevent/snapevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.SnapEvent.SnapEvent`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/SnapEvent/SnapEvent)

The **`SnapEvent()`** constructor creates a new
[SnapEvent](Web-API-SnapEvent--7a93be6b50.md) object instance.

## Syntax

```js-nolint
new SnapEvent(type, init)
```

### Parameters

- `type`
  - : A string representing the type of event. For [scrollsnapchanging](Web-API-Element-scrollsnapchanging_event--817be072fd.md) events, this is `scrollsnapchanging`. For [scrollsnapchange](Web-API-Element-scrollsnapchange_event--fe58395eb1.md) events, this is `scrollsnapchange`.
- `init`
  - : An object containing the following properties:
    - `snapTargetBlock` *[optional]*
      - : Returns a reference to the element snapped to in the block direction when the event fired, or `null` if scroll snapping only occurs in the inline direction so no element is snapped to in the block direction.
    - `snapTargetInline` *[optional]*
      - : Returns a reference to the element snapped to in the inline direction when the event fired, or `null` if scroll snapping only occurs in the block direction so no element is snapped to in the inline direction.

## Examples

A developer would not use this constructor manually. A new `SnapEvent` object is constructed when a handler is invoked as a result of the [scrollsnapchanging](Web-API-Element-scrollsnapchanging_event--817be072fd.md) or [scrollsnapchange](Web-API-Element-scrollsnapchange_event--fe58395eb1.md) events firing.

For example:

```js
mainElem.addEventListener("scrollsnapchange", (event) => {
  // …

  // Log a SnapEvent object instance to the console
  console.log(event);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SnapEvent/SnapEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SnapEvent/SnapEvent)

## See also

- [scrollsnapchanging](Web-API-Element-scrollsnapchanging_event--817be072fd.md) event
- [scrollsnapchange](Web-API-Element-scrollsnapchange_event--fe58395eb1.md) event
- [CSS scroll snap module](../web-css/Web-CSS-Guides-Scroll_snap--4f97903a2d.md)
- [Scroll Snap Events](https://developer.chrome.com/blog/scroll-snap-events) on developer.chrome.com (2024)

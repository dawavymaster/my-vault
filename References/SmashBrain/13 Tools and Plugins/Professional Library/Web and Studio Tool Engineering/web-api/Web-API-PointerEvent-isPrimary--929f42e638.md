---
title: 'MDN — PointerEvent: isPrimary property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/isPrimary
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7e81f0a0e24930e7e8341859ece4bf9dc3364839045edab2b8ea489d7674c857
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 272
---

# MDN — PointerEvent: isPrimary property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: pointerdown event](Web-API-Element-pointerdown_event--c56a6068bc.md) · [PointerEvent](Web-API-PointerEvent--df12ce172a.md) · [Pointer events](Web-API-Pointer_events--0fa76f2be1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/isPrimary) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pointerevent/isprimary/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pointerevent/isprimary/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PointerEvent.isPrimary`

## Reference text

The **`isPrimary`** read-only property of the
[PointerEvent](Web-API-PointerEvent--df12ce172a.md) interface indicates whether or not the pointer device that
created the event is the _primary_ pointer. It returns `true` if the
pointer that caused the event to be fired is the primary one and returns
`false` otherwise.

In a multi-pointer scenario (such as a touch screen that supports more than one touch
point), this property is used to identify a _master pointer_ among the set of
active pointers for each pointer type. Only a primary pointer will produce
_compatibility mouse events_. Authors who desire only single-pointer interaction
can achieve that by ignoring non-primary pointers.

A pointer is considered primary if the pointer represents a mouse device. A pointer
representing pen input is considered the primary pen input if its
[pointerdown](Web-API-Element-pointerdown_event--c56a6068bc.md) event was dispatched when no other active pointers representing
pen input existed. A pointer representing touch input is considered the primary touch
input if its [pointerdown](Web-API-Element-pointerdown_event--c56a6068bc.md) event was dispatched when no other active pointers
representing touch input existed.

When two or more pointer device types are being used concurrently, multiple pointers
(one for each [pointerType](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/pointerType)) are considered
primary. For example, a touch contact and a mouse cursor moved simultaneously will
produce pointers that are both considered primary. If there are multiple primary
pointers, these pointers will all produce _compatibility mouse events_ (see
[Pointer events](Web-API-Pointer_events--0fa76f2be1.md) for more information about pointer, mouse and touch
interaction).

## Value

A boolean, `true` if the pointer for this event is the primary pointer and returns `false` otherwise.

## Examples

This example illustrates using the value of `isPrimary` to call the
appropriate processing function.

```js
target.addEventListener("pointerdown", (event) => {
  if (event.isPrimary) {
    process_primary_pointer(event);
  } else {
    process_secondary_pointer(event);
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/isPrimary)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/isPrimary)

---
title: 'MDN — Element: pointerdown event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerdown_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c16f80be80c189274026b765c68a62e524be1ff59ab759cabf6e5b42197b75ab
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 205
---

# MDN — Element: pointerdown event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: mousedown event](Web-API-Element-mousedown_event--83f9e3e2e2.md) · [Element: pointercancel event](Web-API-Element-pointercancel_event--a6a629fcce.md) · [Element: pointermove event](Web-API-Element-pointermove_event--ffd02d57ee.md) · [Element: pointerrawupdate event](Web-API-Element-pointerrawupdate_event--8e84f868f8.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerdown_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/pointerdown_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/pointerdown_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Element.pointerdown_event`

## Reference text

The `pointerdown` event is fired when a pointer becomes active. For mouse, it is fired when the device transitions from no buttons pressed to at least one button pressed. For touch, it is fired when physical contact is made with the digitizer. For pen, it is fired when the stylus makes physical contact with the digitizer.

This behavior is different from [mousedown](Web-API-Element-mousedown_event--83f9e3e2e2.md) events. When using a physical mouse, `mousedown` events fire whenever any button on a mouse is pressed down. `pointerdown` events fire only upon the first button press; subsequent button presses don't fire `pointerdown` events.

> [!NOTE]
> For touchscreen browsers that allow [direct manipulation](https://w3c.github.io/pointerevents/#dfn-direct-manipulation), a `pointerdown` event triggers [implicit pointer capture](https://w3c.github.io/pointerevents/#dfn-implicit-pointer-capture), which causes the target to capture all subsequent pointer events as if they were occurring over the capturing target. Accordingly, `pointerover`, `pointerenter`, `pointerleave`, and `pointerout` **will not fire** as long as this capture is set. The capture can be released manually by calling [element.releasePointerCapture](https://developer.mozilla.org/en-US/docs/Web/API/element/releasePointerCapture) on the target element, or it will be implicitly released after a `pointerup` or `pointercancel` event.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("pointerdown", (event) => { })

onpointerdown = (event) => { }
```

## Event type

A [PointerEvent](Web-API-PointerEvent--df12ce172a.md). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerdown_event)

## Examples

Using `addEventListener()`:

```js
const para = document.querySelector("p");

para.addEventListener("pointerdown", (event) => {
  console.log("Pointer down event");
});
```

Using the `onpointerdown` event handler property:

```js
const para = document.querySelector("p");

para.onpointerdown = (event) => {
  console.log("Pointer down event");
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerdown_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerdown_event)

## See also

- Related events
  - [gotpointercapture](https://developer.mozilla.org/en-US/docs/Web/API/Element/gotpointercapture_event)
  - [lostpointercapture](https://developer.mozilla.org/en-US/docs/Web/API/Element/lostpointercapture_event)
  - [pointerover](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerover_event)
  - [pointerenter](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerenter_event)
  - [pointermove](Web-API-Element-pointermove_event--ffd02d57ee.md)
  - [pointerup](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerup_event)
  - [pointercancel](Web-API-Element-pointercancel_event--a6a629fcce.md)
  - [pointerout](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerout_event)
  - [pointerleave](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerleave_event)
  - [pointerrawupdate](Web-API-Element-pointerrawupdate_event--8e84f868f8.md)
  - [mousedown](Web-API-Element-mousedown_event--83f9e3e2e2.md)

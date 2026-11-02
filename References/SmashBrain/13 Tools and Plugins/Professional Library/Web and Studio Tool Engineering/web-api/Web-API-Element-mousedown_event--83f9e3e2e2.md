---
title: 'MDN — Element: mousedown event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/mousedown_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4015f764510d91234cd089b837ea93444f23b4451074d5d224aad196fc4d5e41
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 155
---

# MDN — Element: mousedown event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Introduction to events](../learn_web_development/Learn_web_development-Core-Scripting-Events--1d17d0248d.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: click event](Web-API-Element-click_event--d744aafd10.md) · [Element: contextmenu event](Web-API-Element-contextmenu_event--ab532fbd05.md) · [Element: mouseenter event](Web-API-Element-mouseenter_event--810d951d8f.md) · [Element: mouseleave event](Web-API-Element-mouseleave_event--1ecb9a2bd3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/mousedown_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/mousedown_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/mousedown_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Element.mousedown_event`

## Reference text

The **`mousedown`** event is fired at an [Element](Web-API-Element--269bf6482f.md) when a pointing device button is pressed while the pointer is inside the element.

This differs from the [click](Web-API-Element-click_event--d744aafd10.md) event in that `click` is fired after a full click action occurs; that is, the mouse button is pressed and released while the pointer remains inside the same element. `mousedown` is fired the moment the button is initially pressed.

This behavior is different from [pointerdown](Web-API-Element-pointerdown_event--c56a6068bc.md) events. When using a physical mouse, `mousedown` events fire whenever any button on a mouse is pressed down. `pointerdown` events fire only upon the first button press; subsequent button presses don't fire `pointerdown` events.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("mousedown", (event) => { })

onmousedown = (event) => { }
```

## Event type

A [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md). Inherits from [UIEvent](Web-API-UIEvent--e4c2b9104f.md) and [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/mousedown_event)

## Examples

See [`mousemove` event](Web-API-Element-mousemove_event--91b7a9afc4.md) for example code.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/mousedown_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/mousedown_event)

## See also

- [Learn: Introduction to events](../learn_web_development/Learn_web_development-Core-Scripting-Events--1d17d0248d.md)
- [mouseup](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseup_event)
- [mousemove](Web-API-Element-mousemove_event--91b7a9afc4.md)
- [click](Web-API-Element-click_event--d744aafd10.md)
- [dblclick](https://developer.mozilla.org/en-US/docs/Web/API/Element/dblclick_event)
- [mouseover](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseover_event)
- [mouseout](Web-API-Element-mouseout_event--32527dfa98.md)
- [mouseenter](Web-API-Element-mouseenter_event--810d951d8f.md)
- [mouseleave](Web-API-Element-mouseleave_event--1ecb9a2bd3.md)
- [contextmenu](Web-API-Element-contextmenu_event--ab532fbd05.md)
- [pointerdown](Web-API-Element-pointerdown_event--c56a6068bc.md)

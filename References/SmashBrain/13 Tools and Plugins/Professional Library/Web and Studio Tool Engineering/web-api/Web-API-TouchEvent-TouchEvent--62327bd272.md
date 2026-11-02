---
title: 'MDN — TouchEvent: TouchEvent() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TouchEvent/TouchEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 593784fd73416b96b48d8508e8fb801248f958bf37d1056bc9464920abfeac2d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 247
---

# MDN — TouchEvent: TouchEvent() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [TouchEvent](Web-API-TouchEvent--a7e0440887.md) · [TouchList](Web-API-TouchList--2864672eaa.md) · [UIEvent: UIEvent() constructor](Web-API-UIEvent-UIEvent--8b0df38df8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TouchEvent/TouchEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/touchevent/touchevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/touchevent/touchevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.TouchEvent.TouchEvent`

## Reference text

The **`TouchEvent()`** constructor creates a new [TouchEvent](Web-API-TouchEvent--a7e0440887.md) object.

> [!NOTE]
> If you construct a synthetic event using this constructor, that event will not be _trusted_, for security reasons.
> Only browser-generated `TouchEvent` objects are trusted and only trusted events trigger default actions.

## Syntax

```js-nolint
new TouchEvent(type)
new TouchEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers set it to `touchstart`, `touchend`, `touchmove`, `touchcancel`
- `options` *[optional]*
  - : An object that, _in addition of the properties defined in [UIEvent()](Web-API-UIEvent-UIEvent--8b0df38df8.md)_, can have the following properties:
    - `touches` *[optional]*
      - : A [TouchList](Web-API-TouchList--2864672eaa.md), defaulting to an empty one, that is a list of objects for every point of contact currently touching the surface.
    - `targetTouches` *[optional]*
      - : A [TouchList](Web-API-TouchList--2864672eaa.md), defaulting to an empty one, that is a list of objects for every point of contact that is touching the surface
        _and_ started on the element that is the target of the current event.
    - `changedTouches` *[optional]*
      - : and defaulting to `[]`, of type `Touch[]`, that is a list of objects for every point of contact which contributed to the event.
    - `ctrlKey` *[optional]*
      - : A boolean value, defaulting to `false`, indicating if the <kbd>ctrl</kbd> key was simultaneously pressed.
    - `shiftKey` *[optional]*
      - : A boolean value, defaulting to `false`, indicating if the <kbd>shift</kbd> key was simultaneously pressed.
    - `altKey` *[optional]*
      - : A boolean value, defaulting to `false`, indicating if the <kbd>alt</kbd> key was simultaneously pressed.
    - `metaKey` *[optional]*
      - : A boolean value, defaulting to `false`, indicating if the <kbd>meta</kbd> key was simultaneously pressed.

### Return value

A new [TouchEvent](Web-API-TouchEvent--a7e0440887.md) object.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TouchEvent/TouchEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TouchEvent/TouchEvent)

## See also

- [TouchEvent](Web-API-TouchEvent--a7e0440887.md), the interface of the objects it constructs.

---
title: 'MDN — MouseEvent: MouseEvent() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/MouseEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: eeb15448a2b36f9924768904d42b282053f4642d9cca4f0b4d1075ae638d5899
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 435
---

# MDN — MouseEvent: MouseEvent() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: mouseenter event](Web-API-Element-mouseenter_event--810d951d8f.md) · [Element: mouseleave event](Web-API-Element-mouseleave_event--1ecb9a2bd3.md) · [Element: mouseout event](Web-API-Element-mouseout_event--32527dfa98.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md) · [UIEvent: UIEvent() constructor](Web-API-UIEvent-UIEvent--8b0df38df8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/MouseEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mouseevent/mouseevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mouseevent/mouseevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.MouseEvent.MouseEvent`

## Reference text

The **`MouseEvent()`** constructor creates a new [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md) object.

## Syntax

```js-nolint
new MouseEvent(type)
new MouseEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers set it to `click`, `dblclick`, `mousedown`, `mouseenter`, `mouseleave`, `mousemove`, `mouseout`, `mouseover`, or `mouseup`.
- `options` *[optional]*
  - : An object that, _in addition of the properties defined in [UIEvent()](Web-API-UIEvent-UIEvent--8b0df38df8.md)_, can have the following properties:
    - `screenX` *[optional]*
      - : A number, defaulting to `0`, that is the horizontal position of the mouse event on the user's screen;
        setting this value doesn't move the mouse pointer.
    - `screenY` *[optional]*
      - : A number, defaulting to `0`, that is the vertical position of the mouse event on the user's screen;
        setting this value doesn't move the mouse pointer.
    - `clientX` *[optional]*
      - : A number, defaulting to `0`, that is the horizontal position of the mouse event on the client window of user's screen;
        setting this value doesn't move the mouse pointer.
    - `clientY` *[optional]*
      - : A number, defaulting to `0`, that is the vertical position of the mouse event on the client window of the user's screen;
        setting this value doesn't move the mouse pointer.
    - `ctrlKey` *[optional]*
      - : A boolean value indicating if the <kbd>ctrl</kbd> key was simultaneously pressed. It defaults to `false`.
    - `shiftKey` *[optional]*
      - : A boolean value indicating if the <kbd>shift</kbd> key was simultaneously pressed. It defaults to `false`.
    - `altKey` *[optional]*
      - : A boolean value indicating if the <kbd>alt</kbd> key was simultaneously pressed. It defaults to `false`.
    - `metaKey` *[optional]*
      - : A boolean value indicating if the <kbd>meta</kbd> key was simultaneously pressed. It defaults to `false`.
    - `button` *[optional]*
      - : A number, defaulting to `0`, that describes which button is pressed during events related to the press or release of a button:

        | Value | Meaning                                                         |
        | ----- | --------------------------------------------------------------- |
        | `0`   | Main button pressed (usually the left button) or un-initialized |
        | `1`   | Auxiliary button pressed (usually the middle button)            |
        | `2`   | Secondary button pressed (usually the right button)             |

    - `buttons` *[optional]*
      - : A number, defaulting to `0`, that describes which buttons are pressed when the event is launched:

        | Bit-field value | Meaning                                              |
        | --------------- | ---------------------------------------------------- |
        | `0`             | No button pressed                                    |
        | `1`             | Main button pressed (usually the left button)        |
        | `2`             | Secondary button pressed (usually the right button)  |
        | `4`             | Auxiliary button pressed (usually the middle button) |

    - `relatedTarget` *[optional]*
      - : An [EventTarget](Web-API-EventTarget--2559768534.md), defaulting to `null` that is the element just left
        (in case of a [mouseenter](Web-API-Element-mouseenter_event--810d951d8f.md) or [mouseover](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseover_event))
        or is entering (in case of a [mouseout](Web-API-Element-mouseout_event--32527dfa98.md) or [mouseleave](Web-API-Element-mouseleave_event--1ecb9a2bd3.md)).
    - `region` [Upstream template: non-standard_inline] *[optional]*
      - : A string, defaulting to `null`, that is the ID of the hit region affected by the event.
        The absence of any affected hit region is represented with the `null` value.

    In some implementations, passing anything other than a number for the screen and
    client fields will throw a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/MouseEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/MouseEvent)

## See also

- [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md), the interface of the objects it constructs.

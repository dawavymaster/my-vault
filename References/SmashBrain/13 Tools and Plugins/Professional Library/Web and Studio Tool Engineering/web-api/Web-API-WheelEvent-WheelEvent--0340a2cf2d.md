---
title: 'MDN — WheelEvent: WheelEvent() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WheelEvent/WheelEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 92cafdedeb31495922745566b001821c2251ba0ffffac9d097752ab006969a75
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 202
---

# MDN — WheelEvent: WheelEvent() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MouseEvent: MouseEvent() constructor](Web-API-MouseEvent-MouseEvent--67ec2a0c99.md) · [WheelEvent](Web-API-WheelEvent--3e0ea6b3b0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WheelEvent/WheelEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/wheelevent/wheelevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/wheelevent/wheelevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.WheelEvent.WheelEvent`

## Reference text

The **`WheelEvent()`** constructor returns a new [WheelEvent](Web-API-WheelEvent--3e0ea6b3b0.md) object.

> [!NOTE]
> If you construct a synthetic event using this constructor, that event will not be _trusted_, for security reasons.
> Only browser-generated `WheelEvent` objects are trusted and only trusted events trigger default actions.

## Syntax

```js-nolint
new WheelEvent(type)
new WheelEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers always set it to `wheel`.
- `options` *[optional]*
  - : An object that, _in addition of the properties defined in [MouseEvent()](Web-API-MouseEvent-MouseEvent--67ec2a0c99.md)_, can have the following properties:
    - `deltaX` *[optional]*
      - : A floating number representing the horizontal scroll amount in the `deltaMode` unit.
        It defaults to `0.0`.
    - `deltaY` *[optional]*
      - : A floating number representing the vertical scroll amount in the `deltaMode` unit.
        It defaults to `0.0`.
    - `deltaZ` *[optional]*
      - : A floating number representing the scroll amount for the z-axis scroll amount in the `deltaMode` unit.
        It defaults to `0.0`.
    - `deltaMode` *[optional]*
      - : An integer representing the unit of the delta values scroll amount. It defaults to `0x00`. Permitted values are:

        | Constant          | Value  | Description                               |
        | ----------------- | ------ | ----------------------------------------- |
        | `DOM_DELTA_PIXEL` | `0x00` | The delta values are specified in pixels. |
        | `DOM_DELTA_LINE`  | `0x01` | The delta values are specified in lines.  |
        | `DOM_DELTA_PAGE`  | `0x02` | The delta values are specified in pages.  |

### Return value

A new [WheelEvent](Web-API-WheelEvent--3e0ea6b3b0.md) object.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WheelEvent/WheelEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WheelEvent/WheelEvent)

## See also

- The [WheelEvent](Web-API-WheelEvent--3e0ea6b3b0.md) interface it belongs to.

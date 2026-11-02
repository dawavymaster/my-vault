---
title: 'MDN — UIEvent: UIEvent() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/UIEvent/UIEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f9afe8a6c39a07b5587e492f385421be21812698d8ecf994acd3158cbe84cddb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 151
---

# MDN — UIEvent: UIEvent() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [UIEvent](Web-API-UIEvent--e4c2b9104f.md) · [Window](Web-API-Window--0813be973f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/UIEvent/UIEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/uievent/uievent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/uievent/uievent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.UIEvent.UIEvent`

## Reference text

The **`UIEvent()`** constructor creates a new [UIEvent](Web-API-UIEvent--e4c2b9104f.md) object.

> [!NOTE]
> If you construct a synthetic event using this constructor, that event will not be _trusted_, for security reasons.
> Only browser-generated `UIEvent` objects are trusted and only trusted events trigger default actions.

## Syntax

```js-nolint
new UIEvent(type)
new UIEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers set it to `load`, `unload`, `abort`, `error`, or `select`.
- `options` *[optional]*
  - : An object that, _in addition of the properties defined in [Event()](https://developer.mozilla.org/en-US/docs/Web/API/Event/Event)_, can have the following properties:
    - `detail` *[optional]*
      - : A number that is an event-dependent value associated with the event.
        It defaults to `0` and [UIEvent.detail](https://developer.mozilla.org/en-US/docs/Web/API/UIEvent/detail) lists the semantic for standard events.
    - `view` *[optional]*
      - : The [Window](Web-API-Window--0813be973f.md) associated with the event. Its default value is `null`.
    - `sourceCapabilities` *[optional]* [Upstream template: non-standard_inline]
      - : An [InputDeviceCapabilities](https://developer.mozilla.org/en-US/docs/Web/API/InputDeviceCapabilities) object which provides information
        about the physical device responsible for generating a touch event.

### Result value

A new [UIEvent](Web-API-UIEvent--e4c2b9104f.md) object.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/UIEvent/UIEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/UIEvent/UIEvent)

## See also

- [UIEvent](Web-API-UIEvent--e4c2b9104f.md), the interface of the objects it constructs.

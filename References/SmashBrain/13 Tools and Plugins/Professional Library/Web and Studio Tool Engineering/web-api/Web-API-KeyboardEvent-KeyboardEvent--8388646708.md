---
title: 'MDN — KeyboardEvent: KeyboardEvent() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/KeyboardEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4d51c1a2eafe4b44192353ea728ff0e471b2369e29addecc938c920b7a800061
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 207
---

# MDN — KeyboardEvent: KeyboardEvent() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [KeyboardEvent](Web-API-KeyboardEvent--9dc542522d.md) · [KeyboardEvent: code property](Web-API-KeyboardEvent-code--efc9a0a09c.md) · [KeyboardEvent: key property](Web-API-KeyboardEvent-key--1d6348361e.md) · [KeyboardEvent: location property](Web-API-KeyboardEvent-location--ce752576df.md) · [UIEvent: UIEvent() constructor](Web-API-UIEvent-UIEvent--8b0df38df8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/KeyboardEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/keyboardevent/keyboardevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/keyboardevent/keyboardevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.KeyboardEvent.KeyboardEvent`

## Reference text

The **`KeyboardEvent()`** constructor creates a new
[KeyboardEvent](Web-API-KeyboardEvent--9dc542522d.md) object.

## Syntax

```js-nolint
new KeyboardEvent(type)
new KeyboardEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers set it to `keydown`, `keyup`, or `keypress`.
- `options` *[optional]*
  - : An object that, _in addition of the properties defined in [UIEvent()](Web-API-UIEvent-UIEvent--8b0df38df8.md)_, can have the following properties:
    - `key` *[optional]*
      - : A string, defaulting to `""`, that sets the value of [KeyboardEvent.key](Web-API-KeyboardEvent-key--1d6348361e.md).
    - `code` *[optional]*
      - : A string, defaulting to `""`, that sets the value of [KeyboardEvent.code](Web-API-KeyboardEvent-code--efc9a0a09c.md).
    - `location` *[optional]*
      - : A number, defaulting to `0`, that sets the value of [KeyboardEvent.location](Web-API-KeyboardEvent-location--ce752576df.md).
    - `repeat` *[optional]*
      - : A boolean value, defaulting to `false`, that sets the value of [KeyboardEvent.repeat](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/repeat).
    - `isComposing` *[optional]*
      - : A boolean value, defaulting to `false`, that sets the value of [KeyboardEvent.isComposing](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/isComposing).
    - `charCode` *[optional]* *[deprecated]*
      - : A number, defaulting to `0`, that sets the value of the deprecated [KeyboardEvent.charCode](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/charCode).
    - `keyCode` *[optional]* *[deprecated]*
      - : A number, defaulting to `0`, that sets the value of the deprecated [KeyboardEvent.keyCode](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/keyCode).
    - `which` *[optional]* *[deprecated]*
      - : A number, defaulting to `0`, that sets the value of the deprecated [UIEvent.which](https://developer.mozilla.org/en-US/docs/Web/API/UIEvent/which).
    - `ctrlKey` *[optional]*
      - : A boolean value, defaulting to `false`, that sets the value of [KeyboardEvent.ctrlKey](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/ctrlKey).
    - `shiftKey` *[optional]*
      - : A boolean value, defaulting to `false`, that sets the value of [KeyboardEvent.shiftKey](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/shiftKey).
    - `altKey` *[optional]*
      - : A boolean value, defaulting to `false`, that sets the value of [KeyboardEvent.altKey](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/altKey).
    - `metaKey` *[optional]*
      - : A boolean value, defaulting to `false`, that sets the value of [KeyboardEvent.metaKey](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/metaKey).

### Return value

A new [KeyboardEvent](Web-API-KeyboardEvent--9dc542522d.md) object.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/KeyboardEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/KeyboardEvent)

## See also

- [KeyboardEvent](Web-API-KeyboardEvent--9dc542522d.md), the interface of the objects it constructs.

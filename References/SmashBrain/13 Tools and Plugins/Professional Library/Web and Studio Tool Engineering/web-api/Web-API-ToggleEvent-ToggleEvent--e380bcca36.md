---
title: 'MDN — ToggleEvent: ToggleEvent() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ToggleEvent/ToggleEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e6615d5783fb6ef3af2faf5b244040bd5c59d55b5a4749fb17dc01911b45d8d6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 151
---

# MDN — ToggleEvent: ToggleEvent() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](Web-API-Element--269bf6482f.md) · [Popover API](Web-API-Popover_API--416c138a35.md) · [ToggleEvent](Web-API-ToggleEvent--67b61de916.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ToggleEvent/ToggleEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/toggleevent/toggleevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/toggleevent/toggleevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.ToggleEvent.ToggleEvent`

## Reference text

The **`ToggleEvent()`** constructor creates a new [ToggleEvent](Web-API-ToggleEvent--67b61de916.md) object.

## Syntax

```js-nolint
new ToggleEvent(type, init)
```

### Parameters

- `type`
  - : A string representing the type of event. In the case of `ToggleEvent` this is always `beforetoggle` or `toggle`.
- `init` *[optional]*
  - : An object containing the following properties:
    - `newState` *[optional]*
      - : A string representing the state the element is transitioning to. Can be any value, but events fired by the browser set this to `"open"` or `"closed"`. Defaults to `""`.
    - `oldState` *[optional]*
      - : A string representing the state the element is transitioning from. Can be any value, but events fired by the browser set this to `"open"` or `"closed"`. Defaults to `""`.
    - `source` *[optional]*
      - : An [Element](Web-API-Element--269bf6482f.md) representing the HTML popover control element that initiated the toggle. Defaults to `null`.

## Examples

A developer would not use this constructor manually. A new `ToggleEvent` object is constructed when a handler is invoked as a result of a relevant event firing.

For example:

```js
const popover = document.getElementById("mypopover");

// …

popover.addEventListener("beforetoggle", (event) => {
  if (event.newState === "open") {
    console.log("Popover is being shown");
    if (event.source) {
      console.log("Initiated by:", event.source);
    }
  } else {
    console.log("Popover is being hidden");
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ToggleEvent/ToggleEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ToggleEvent/ToggleEvent)

## See also

- [Popover API](Web-API-Popover_API--416c138a35.md)

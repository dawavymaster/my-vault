---
title: MDN — ToggleEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ToggleEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0aa7606d36e77733fc81f461cc5163acf2fc0da1a26ba418818a9d5689f2c388
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 153
---

# MDN — ToggleEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](Web-API-Element--269bf6482f.md) · [Event](Web-API-Event--dafe6b375e.md) · [HTMLElement: beforetoggle event](Web-API-HTMLElement-beforetoggle_event--4c603a107e.md) · [HTMLElement: toggle event](Web-API-HTMLElement-toggle_event--dcf21abbcc.md) · [Popover API](Web-API-Popover_API--416c138a35.md) · [ToggleEvent: ToggleEvent() constructor](Web-API-ToggleEvent-ToggleEvent--e380bcca36.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ToggleEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/toggleevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/toggleevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ToggleEvent`

## Reference text

The **`ToggleEvent`** interface represents an event that fires when a popover element is toggled between being shown and hidden.

This is the event object for the [beforetoggle](Web-API-HTMLElement-beforetoggle_event--4c603a107e.md) and [toggle](Web-API-HTMLElement-toggle_event--dcf21abbcc.md) events, which fire on elements as follows:

- The `beforetoggle` event fires before [popover](Web-API-Popover_API--416c138a35.md) or [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) elements are shown or hidden.
- The `toggle` event fires after popover, `<dialog>`, or [details](../web-html/Web-HTML-Reference-Elements-details--dfab6d31e7.md) elements are shown or hidden.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ToggleEvent)

## Constructor

- [ToggleEvent()](Web-API-ToggleEvent-ToggleEvent--e380bcca36.md)
  - : Creates a `ToggleEvent` object.

## Instance properties

_This interface inherits properties from its parent, [Event](Web-API-Event--dafe6b375e.md)._

- [ToggleEvent.newState](https://developer.mozilla.org/en-US/docs/Web/API/ToggleEvent/newState) *[read-only]*
  - : A string (either `"open"` or `"closed"`), representing the state the element is transitioning to.
- [ToggleEvent.oldState](https://developer.mozilla.org/en-US/docs/Web/API/ToggleEvent/oldState) *[read-only]*
  - : A string (either `"open"` or `"closed"`), representing the state the element is transitioning from.
- [ToggleEvent.source](Web-API-ToggleEvent-source--ffdd2eb1d8.md) *[read-only]*
  - : An [Element](Web-API-Element--269bf6482f.md) object instance representing the HTML control that initiated the toggle.

## Examples

### Basic example

```js
const popover = document.getElementById("mypopover");

// …

popover.addEventListener("beforetoggle", (event) => {
  if (event.newState === "open") {
    console.log("Popover is being shown");
  } else {
    console.log("Popover is being hidden");
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ToggleEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ToggleEvent)

## See also

- [Popover API](Web-API-Popover_API--416c138a35.md)
- [`beforetoggle` event](Web-API-HTMLElement-beforetoggle_event--4c603a107e.md)
- [`toggle` event](Web-API-HTMLElement-toggle_event--dcf21abbcc.md)

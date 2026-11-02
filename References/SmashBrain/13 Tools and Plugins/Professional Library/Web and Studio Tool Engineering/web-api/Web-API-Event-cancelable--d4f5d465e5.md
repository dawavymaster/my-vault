---
title: 'MDN — Event: cancelable property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Event/cancelable
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 71f3821825c27008b504e6a13d816a0b0ac0f092d2f6081f0fc785ed8600c1e5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 203
---

# MDN — Event: cancelable property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: click event](Web-API-Element-click_event--d744aafd10.md) · [Element: wheel event](Web-API-Element-wheel_event--4e1097ed75.md) · [Event](Web-API-Event--dafe6b375e.md) · [Event: preventDefault() method](Web-API-Event-preventDefault--09dc14c50e.md) · [Window: beforeunload event](Web-API-Window-beforeunload_event--10b47428bf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Event/cancelable) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/event/cancelable/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/event/cancelable/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Event.cancelable`

## Reference text

*[worker availability: see upstream page]*

The **`cancelable`** read-only property of the [Event](Web-API-Event--dafe6b375e.md) interface indicates whether the event
can be canceled, and therefore prevented as if the event never happened.

If the event is _not_ cancelable, then its `cancelable` property will be
`false` and the event listener cannot stop the event from occurring.

Most browser-native events that can be canceled are the ones that result from the user
interacting with the page. Canceling the [click](Web-API-Element-click_event--d744aafd10.md),
[wheel](Web-API-Element-wheel_event--4e1097ed75.md), or
[beforeunload](Web-API-Window-beforeunload_event--10b47428bf.md) events would prevent the user
from clicking on something, scrolling the page with the mouse wheel, or
navigating away from the page, respectively.

[Synthetic events](https://developer.mozilla.org/en-US/docs/Web/API/Event/Event) created by other JavaScript
code define if they can be canceled when they are created.

To cancel an event, call the [preventDefault()](Web-API-Event-preventDefault--09dc14c50e.md)
method on the event. This keeps the implementation from executing the default action
that is associated with the event.

Event listeners that handle multiple kinds of events may want to check
`cancelable` before invoking their [preventDefault()](Web-API-Event-preventDefault--09dc14c50e.md) methods.

## Value

A boolean value, which is `true` if the event can be
canceled.

## Example

For example, browser vendors are proposing that the [wheel](Web-API-Element-wheel_event--4e1097ed75.md) event can only be canceled [the first time the listener is called](https://github.com/WICG/interventions/issues/33) — any following `wheel` events cannot be canceled.

```js
function preventScrollWheel(event) {
  if (typeof event.cancelable !== "boolean" || event.cancelable) {
    // The event can be canceled, so we do so.
    event.preventDefault();
  } else {
    // The event cannot be canceled, so it is not safe
    // to call preventDefault() on it.
    console.warn(`The following event couldn't be canceled:`);
    console.dir(event);
  }
}

document.addEventListener("wheel", preventScrollWheel);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Event/cancelable)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Event/cancelable)

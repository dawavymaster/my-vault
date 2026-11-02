---
title: MDN — SubmitEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SubmitEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5c045d47268bce01a1ee472334d2399b21a3582e2ca7d47e9a3c78f1c44f4eba
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 217
---

# MDN — SubmitEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML](../glossary/Glossary-HTML--e5274ed210.md) · [Event](Web-API-Event--dafe6b375e.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLFormElement: submit event](Web-API-HTMLFormElement-submit_event--1aa3eeed06.md) · [SubmitEvent: SubmitEvent() constructor](Web-API-SubmitEvent-SubmitEvent--878da43198.md) · [`<form>` HTML form element](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SubmitEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/submitevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/submitevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SubmitEvent`

## Reference text

The **`SubmitEvent`** interface defines the object used to represent an [HTML](../glossary/Glossary-HTML--e5274ed210.md) form's [submit](Web-API-HTMLFormElement-submit_event--1aa3eeed06.md) event. This event is fired at the [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) when the form's submit action is invoked.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SubmitEvent)

## Constructor

- [SubmitEvent()](Web-API-SubmitEvent-SubmitEvent--878da43198.md)
  - : Creates and returns a new `SubmitEvent` object whose [type](https://developer.mozilla.org/en-US/docs/Web/API/Event/type) and other options are configured as specified. Note that currently the only valid `type` for a `SubmitEvent` is `submit`.

## Instance properties

_In addition to the properties listed below, this interface inherits the properties of its parent interface, [Event](Web-API-Event--dafe6b375e.md)._

- [submitter](https://developer.mozilla.org/en-US/docs/Web/API/SubmitEvent/submitter) *[read-only]*
  - : An [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) object which identifies the button or other element which was invoked to trigger the form being submitted.

## Instance methods

_While `SubmitEvent` offers no methods of its own, it inherits any specified by its parent interface, [Event](Web-API-Event--dafe6b375e.md)._

## Examples

In this example, a shopping cart may have an assortment of different submit buttons depending on factors such as the user's settings, the shop's settings, and any minimum or maximum shopping card totals established by the payment processors. Each of the submit elements' [id](https://developer.mozilla.org/en-US/docs/Web/API/Element/id) is used to identify which payment processor the button corresponds to.

```js
let form = document.querySelector("form");
form.addEventListener("submit", (event) => {
  let submitter = event.submitter;
  let handler = submitter.id;

  if (handler) {
    processOrder(form, handler);
  } else {
    showAlertMessage(
      "An unknown or unaccepted payment type was selected. Please try again.",
      "OK",
    );
  }
});
```

The handler ID is obtained by using the `submit` event's [submitter](https://developer.mozilla.org/en-US/docs/Web/API/SubmitEvent/submitter) property to get the submit button, from which we then get the ID. With that in hand, we can call a `processOrder()` function to handle the order, passing along the form and the handler ID.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SubmitEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SubmitEvent)

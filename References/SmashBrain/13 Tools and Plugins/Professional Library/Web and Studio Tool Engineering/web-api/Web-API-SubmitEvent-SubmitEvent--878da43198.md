---
title: 'MDN — SubmitEvent: SubmitEvent() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SubmitEvent/SubmitEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3a8dfc05fabe03bdaae4b8fb121bb9b01b8895f3be3a99180f17f97ed4795086
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 184
---

# MDN — SubmitEvent: SubmitEvent() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML](../glossary/Glossary-HTML--e5274ed210.md) · [Web forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLFormElement: submit event](Web-API-HTMLFormElement-submit_event--1aa3eeed06.md) · [SubmitEvent](Web-API-SubmitEvent--6bd44615fe.md) · [`<button>` HTML button element](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SubmitEvent/SubmitEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/submitevent/submitevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/submitevent/submitevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.SubmitEvent.SubmitEvent`

## Reference text

The **`SubmitEvent()`** constructor creates and returns a new [SubmitEvent](Web-API-SubmitEvent--6bd44615fe.md) object,
which is used to represent a [submit](Web-API-HTMLFormElement-submit_event--1aa3eeed06.md) event
fired at an [HTML](../glossary/Glossary-HTML--e5274ed210.md) [form](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md).

## Syntax

```js-nolint
new SubmitEvent(type)
new SubmitEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers always set it to `submit`.
- `options` *[optional]*
  - : An object that, _in addition of the properties defined in [Event()](https://developer.mozilla.org/en-US/docs/Web/API/Event/Event)_, can have the following properties:
    - `submitter` *[optional]*
      - : An [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) object that is the submit button that triggered the form submission.

### Return value

A [SubmitEvent](Web-API-SubmitEvent--6bd44615fe.md) object configured using the given inputs.

## Examples

This code snippet locates a form in the current document, and then an HTML
[button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) within the form with the class `submit` on it.
Next, a new [SubmitEvent](Web-API-SubmitEvent--6bd44615fe.md) is created, configured with
its [submitter](https://developer.mozilla.org/en-US/docs/Web/API/SubmitEvent/submitter) set to the identified button
(or `null` if the button wasn't found). Then the event is sent to the form,
telling the form that it's been submitted by the button.

```js
const form = document.querySelector("form");
const formTrigger = form.querySelector("button.submit");
const submitEvent = new SubmitEvent("submit", { submitter: formTrigger });

form.dispatchEvent(submitEvent);
```

This is a somewhat contrived example, as you can do nearly all of this much more
easily, but this gives you deep control over the process that can be useful.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SubmitEvent/SubmitEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SubmitEvent/SubmitEvent)

---
title: 'MDN — HTMLFormElement: submit event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/submit_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b61a5869bf99ea7b5073804e57b624764f813ac6f0fc12f3f17cb6ca7374946f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 370
---

# MDN — HTMLFormElement: submit event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [Event](Web-API-Event--dafe6b375e.md) · [Event: timeStamp property](Web-API-Event-timeStamp--23de4a67ec.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLFormElement: requestSubmit() method](Web-API-HTMLFormElement-requestSubmit--721b53c5cf.md) · [HTMLFormElement: submit() method](Web-API-HTMLFormElement-submit--d8d2b23d62.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/submit_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlformelement/submit_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlformelement/submit_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.HTMLFormElement.submit_event`

## Reference text

The **`submit`** event fires when a [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) is submitted.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("submit", (event) => { })

onsubmit = (event) => { }
```

## Event type

A [SubmitEvent](Web-API-SubmitEvent--6bd44615fe.md). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/submit_event)

## Description

The `submit` event fires on the `<form>` element itself, and not on any [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) or `{{HtmlElement('input/submit', '&lt;input type="submit"&gt;')}}` inside it. However, the [SubmitEvent](Web-API-SubmitEvent--6bd44615fe.md) which is sent to indicate the form's submit action has been triggered includes a [submitter](https://developer.mozilla.org/en-US/docs/Web/API/SubmitEvent/submitter) property, which is the button that was invoked to trigger the submit request.

The `submit` event fires when:

- the user clicks a [submit button](https://developer.mozilla.org/en-US/docs/Glossary/submit%20button),
- the user submits the form [implicitly](#implicit_submission),
- a script calls the [form.requestSubmit()](Web-API-HTMLFormElement-requestSubmit--721b53c5cf.md) method

However, the event is _not_ sent to the form when a script calls the [form.submit()](Web-API-HTMLFormElement-submit--d8d2b23d62.md) method directly.

Trying to submit a form that does not pass [validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) triggers an [invalid](Web-API-HTMLInputElement-invalid_event--fb00159f38.md) event. In this case, the validation prevents form submission, and thus there is no `submit` event.

### Implicit submission

The [HTML specification](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html#implicit-submission) does not formally define what user gestures may trigger implicit submission, because it depends on operating system and device conventions. For example, pressing <kbd>Enter</kbd> while focusing on a text input is a common gesture. However, the browser's reaction to such a gesture is standardized:

- If the form has a non-disabled default submit button, the browser fires a `click` event at that button. The default button is the first submit button in tree order whose [form owner](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/form) is that form. This then triggers the form submission process (as if the button has been pressed by the user), unless the event is canceled.
- If the form has no submit button, it is submitted implicitly only when it has at most one [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element of type `text`, `search`, `tel`, `url`, `email`, `password`, `date`, `month`, `week`, `time`, `datetime-local`, or `number`. [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) and [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) elements do not block implicit submission.
- Otherwise, if the form has a disabled default submit button, or no submit button and more than one input blocking implicit submission, the gesture never triggers implicit submission.

## Examples

This example uses [EventTarget.addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) to listen for form submit, and logs the current [Event.timeStamp](Web-API-Event-timeStamp--23de4a67ec.md) whenever that occurs, then prevents the default action of submitting the form.

### HTML

```html
<form id="form">
  <label>Test field: <input type="text" /></label>
  <br /><br />
  <button type="submit">Submit form</button>
</form>
<p id="log"></p>
```

### JavaScript

```js
const form = document.getElementById("form");
const log = document.getElementById("log");

function logSubmit(event) {
  log.textContent = `Form Submitted! Timestamp: ${event.timeStamp}`;
  event.preventDefault();
}

form.addEventListener("submit", logSubmit);
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/submit_event)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/submit_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/submit_event)

## See also

- HTML [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) element
- Related event: [invalid](Web-API-HTMLInputElement-invalid_event--fb00159f38.md)

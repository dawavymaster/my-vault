---
title: 'MDN — Event: preventDefault() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Event/preventDefault
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 28953e30ec750bb6b3c0beaba68317dbd6fdd93982e738786021d1d63fed5d78
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 236
---

# MDN — Event: preventDefault() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [Event: cancelable property](Web-API-Event-cancelable--d4f5d465e5.md) · [Event: stopImmediatePropagation() method](Web-API-Event-stopImmediatePropagation--18c6c61518.md) · [EventTarget: dispatchEvent() method](Web-API-EventTarget-dispatchEvent--82a8fc5a77.md) · [Using HTML form validation and the Constraint Validation API](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Event/preventDefault) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/event/preventdefault/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/event/preventdefault/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Event.preventDefault`

## Reference text

*[worker availability: see upstream page]*

The **`preventDefault()`** method of the [Event](Web-API-Event--dafe6b375e.md) interface tells the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) that the event is being explicitly handled, so its default action, such as page scrolling, link navigation, or pasting text, should not be taken.

The event continues to propagate as usual,
unless one of its event listeners calls
[stopPropagation()](https://developer.mozilla.org/en-US/docs/Web/API/Event/stopPropagation)
or [stopImmediatePropagation()](Web-API-Event-stopImmediatePropagation--18c6c61518.md),
either of which terminates propagation at once.

As noted below, calling **`preventDefault()`** for a
non-cancelable event, such as one dispatched via
[EventTarget.dispatchEvent()](Web-API-EventTarget-dispatchEvent--82a8fc5a77.md), without specifying
`cancelable: true` has no effect.

If a passive listener calls `preventDefault()`, nothing will happen and a console warning may be generated.

> [!NOTE]
> Look for better alternatives than using `preventDefault()` to block default actions. For example, you can use the `disabled` or `readonly` attribute on a form control to prevent it from being interacted with, use [HTML constraint validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md) to reject invalid input, or use the [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) property to prevent scrolling.

## Syntax

```js-nolint
preventDefault()
```

### Parameters

None.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

### Blocking default click handling

Toggling a checkbox is the default action of clicking on a checkbox. This example
demonstrates how to prevent that from happening:

#### JavaScript

```js
const checkbox = document.querySelector("#id-checkbox");

checkbox.addEventListener("click", checkboxClick);

function checkboxClick(event) {
  const warn = "preventDefault() won't let you check this!\n";
  document.getElementById("output-box").innerText += warn;
  event.preventDefault();
}
```

#### HTML

```html
<p>Please click on the checkbox control.</p>

<form>
  <label for="id-checkbox">Checkbox:</label>
  <input type="checkbox" id="id-checkbox" />
</form>

<div id="output-box"></div>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Event/preventDefault)

## Notes

Calling `preventDefault()` during any stage of event flow cancels the event,
meaning that any default action normally taken by the implementation as a result of the
event will not occur.

You can use [Event.cancelable](Web-API-Event-cancelable--d4f5d465e5.md) to check if the event is cancelable.
Calling `preventDefault()` for a non-cancelable event has no effect.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Event/preventDefault)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Event/preventDefault)

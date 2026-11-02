---
title: 'MDN — Element: blur event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/blur_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1b5020e7eb4aa47fdc54bd73f36738cac8a189a5e747a8264c811bfa0550bfa8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 254
---

# MDN — Element: blur event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: activeElement property](Web-API-Document-activeElement--321982e57d.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [UIEvent](Web-API-UIEvent--e4c2b9104f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/blur_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/blur_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/blur_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Element.blur_event`

## Reference text

The **`blur`** event fires when an element has lost focus. The event does not bubble, but the related [focusout](https://developer.mozilla.org/en-US/docs/Web/API/Element/focusout_event) event that follows does bubble.

An element will lose focus if another element is selected.
An element will also lose focus if a style that does not allow focus is applied, such as `hidden`, or if the element is removed from the document — in both of these cases focus moves to the `body` element (viewport).
Note that browser behavior differs when a focused element is removed from the document. In Chromium-based browsers, removing a focused element triggers a `blur` event, while in Firefox it does not.

<!-- Prior to FF110 elements did not lose focus if the style changed to hidden (say) -->

The opposite of `blur` is the [focus](https://developer.mozilla.org/en-US/docs/Web/API/Element/focus_event) event, which fires when the element has _received_ focus.

The `blur` event is not cancelable.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("blur", (event) => { })

onblur = (event) => { }
```

## Event type

A [FocusEvent](https://developer.mozilla.org/en-US/docs/Web/API/FocusEvent). Inherits from [UIEvent](Web-API-UIEvent--e4c2b9104f.md) and [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/blur_event)

## Examples

### Simple example

#### HTML

```html
<form id="form">
  <label>
    Some text:
    <input type="text" placeholder="text input" />
  </label>
  <label>
    Password:
    <input type="password" placeholder="password" />
  </label>
</form>
```

#### JavaScript

```js
const password = document.querySelector('input[type="password"]');

password.addEventListener("focus", (event) => {
  event.target.style.background = "pink";
});

password.addEventListener("blur", (event) => {
  event.target.style.background = "";
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/blur_event)

### Event delegation

There are two ways of implementing event delegation for this event: by using the [focusout](https://developer.mozilla.org/en-US/docs/Web/API/Element/focusout_event) event, or by setting the `useCapture` parameter of [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) to `true`.

#### HTML

```html
<form id="form">
  <label>
    Some text:
    <input type="text" placeholder="text input" />
  </label>
  <label>
    Password:
    <input type="password" placeholder="password" />
  </label>
</form>
```

#### JavaScript

```js
const form = document.getElementById("form");

form.addEventListener(
  "focus",
  (event) => {
    event.target.style.background = "pink";
  },
  true,
);

form.addEventListener(
  "blur",
  (event) => {
    event.target.style.background = "";
  },
  true,
);
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/blur_event)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/blur_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/blur_event)

The value of [Document.activeElement](Web-API-Document-activeElement--321982e57d.md) varies across browsers while this event is being handled ([Firefox bug 452307](https://bugzil.la/452307)): IE10 sets it to the element that the focus will move to, while Firefox and Chrome often set it to the `body` of the document.

## See also

- The [HTMLElement.blur()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/blur) method
- Related events: [focus](https://developer.mozilla.org/en-US/docs/Web/API/Element/focus_event), [focusin](https://developer.mozilla.org/en-US/docs/Web/API/Element/focusin_event), [focusout](https://developer.mozilla.org/en-US/docs/Web/API/Element/focusout_event)
- This event on `Window` targets: [blur](https://developer.mozilla.org/en-US/docs/Web/API/Window/blur_event) event
- [Focusing: focus/blur](https://javascript.info/focus-blur)

---
title: 'MDN — Element: keydown event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/keydown_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ce520bd0f7458f250db5caf7aaef8c66bdf5beec541e257acc68ce6a803852f0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 396
---

# MDN — Element: keydown event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event bubbling](../learn_web_development/Learn_web_development-Core-Scripting-Event_bubbling--b1228c72ad.md) · [Document](Web-API-Document--50ea3a2869.md) · [Element: input event](Web-API-Element-input_event--250b05ab6d.md) · [Element: keyup event](Web-API-Element-keyup_event--239c5a6572.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/keydown_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/keydown_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/keydown_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Element.keydown_event`

## Reference text

The **`keydown`** event is fired when a key is pressed.

Unlike the deprecated [keypress](https://developer.mozilla.org/en-US/docs/Web/API/Element/keypress_event) event, the `keydown` event is fired for all keys, regardless of whether they produce a character value.

The `keydown` and [`keyup`](Web-API-Element-keyup_event--239c5a6572.md) events provide a code indicating which key is pressed, while `keypress` indicates which character was entered. For example, a lowercase "a" will be reported as 65 by `keydown` and `keyup`, but as 97 by `keypress`. An uppercase "A" is reported as 65 by all events.

The event target of a key event is the currently focused element which is processing the keyboard activity. This includes: [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md), [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md), anything that is [`contentEditable`](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md), and anything else that can be interacted with the keyboard, such as [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md), [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md), and [summary](../web-html/Web-HTML-Reference-Elements-summary--cd700ab5a7.md). If no suitable element is in focus, the event target will be the [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) or the root. The event [bubbles](../learn_web_development/Learn_web_development-Core-Scripting-Event_bubbling--b1228c72ad.md). It can reach [Document](Web-API-Document--50ea3a2869.md) and [Window](Web-API-Window--0813be973f.md).

The event target might change between different key events. For example, the `keydown` target for pressing the <kbd>Tab</kbd> key would be different from the `keyup` target, because the focus has changed.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("keydown", (event) => { })

onkeydown = (event) => { }
```

## Event type

A [KeyboardEvent](Web-API-KeyboardEvent--9dc542522d.md). Inherits from [UIEvent](Web-API-UIEvent--e4c2b9104f.md) and [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/keydown_event)

## Examples

### addEventListener keydown example

This example logs the [KeyboardEvent.code](Web-API-KeyboardEvent-code--efc9a0a09c.md) value whenever you press down a key inside the [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element.

```html
<input placeholder="Click here, then press down a key." size="40" />
<p id="log"></p>
```

```js
const input = document.querySelector("input");
const log = document.getElementById("log");

input.addEventListener("keydown", logKey);

function logKey(e) {
  log.textContent += ` ${e.code}`;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/keydown_event)

### keydown events with IME

Since Firefox 65, the `keydown` and [`keyup`](Web-API-Element-keyup_event--239c5a6572.md) events are now fired during [Input method editor](https://developer.mozilla.org/en-US/docs/Glossary/Input%20method%20editor) composition, to improve cross-browser compatibility for CJKT users ([Firefox bug 354358](https://bugzil.la/354358)). To ignore all `keydown` events that are part of composition, do something like this (229 is a special value set for a `keyCode` relating to an event that has been processed by an IME):

```js
eventTarget.addEventListener("keydown", (event) => {
  if (event.isComposing || event.keyCode === 229) {
    return;
  }
  // do something
});
```

> [!NOTE]
> `compositionstart` may fire _after_ `keydown` when typing the first character that opens up the IME, and `compositionend` may fire _before_ `keydown` when typing the last character that closes the IME. In these cases, `isComposing` is false even when the event is part of composition. However, [KeyboardEvent.keyCode](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/keyCode) is still `229` in these cases, so it's still advisable to check `keyCode` as well, although it's deprecated.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/keydown_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/keydown_event)

## See also

- [`input`](Web-API-Element-input_event--250b05ab6d.md)
- [`keypress`](https://developer.mozilla.org/en-US/docs/Web/API/Element/keypress_event)
- [`keyup`](Web-API-Element-keyup_event--239c5a6572.md)

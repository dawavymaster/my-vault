---
title: 'MDN — Element: beforeinput event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/beforeinput_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4927804e0f755c22a52541ae85041032bb819174e927f7972ae66c1fb8602a59
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 260
---

# MDN — Element: beforeinput event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: input event](Web-API-Element-input_event--250b05ab6d.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [InputEvent](Web-API-InputEvent--bf02e803f9.md) · [UIEvent](Web-API-UIEvent--e4c2b9104f.md) · [`<input>` HTML input element](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) · [`<select>` HTML select element](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/beforeinput_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/beforeinput_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/beforeinput_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Element.beforeinput_event`

## Reference text

The DOM **`beforeinput`** event fires when the value of an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) or [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element is about to be modified. But in contrast to the [input](Web-API-Element-input_event--250b05ab6d.md) event, it does not fire on the [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element. The event also applies to elements with [contenteditable](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/contentEditable) enabled, and to any element when [designMode](https://developer.mozilla.org/en-US/docs/Web/API/Document/designMode) is turned on.

This allows web apps to override text edit behavior before the browser modifies the DOM tree, and provides more control over input events to improve performance.

In the case of `contenteditable` and `designMode`, the event target is the **editing host**. If these properties apply to multiple elements, the editing host is the nearest ancestor element whose parent isn't editable.

> [!NOTE]
> Not every user modification results in `beforeinput` firing. Also the event may fire but be non-cancelable. This may happen when the modification is done by autocomplete, by accepting a correction from a spell checker, by password manager autofill, by [IME](https://developer.mozilla.org/en-US/docs/Glossary/Input%20method%20editor), or in other ways. The details vary by browser and OS. To override the edit behavior in all situations, the code needs to handle the `input` event and possibly revert any modifications that were not handled by the `beforeinput` handler. See bugs [1673558](https://bugzil.la/1673558) and [1763669](https://bugzil.la/1763669).

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("beforeinput", (event) => { })

onbeforeinput = (event) => { }
```

## Event type

An [InputEvent](Web-API-InputEvent--bf02e803f9.md). Inherits from [UIEvent](Web-API-UIEvent--e4c2b9104f.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/beforeinput_event)

## Examples

### Feature Detection

The following function returns true if `beforeinput`, and thus `getTargetRanges`, is supported.

```js
function isBeforeInputEventAvailable() {
  return (
    window.InputEvent &&
    typeof InputEvent.prototype.getTargetRanges === "function"
  );
}
```

### Simple logger

This example logs the current value of the element, immediately before replacing that value with the new one applied to the [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element.

#### HTML

```html
<input placeholder="Enter some text" name="name" />
<p id="values"></p>
```

#### JavaScript

```js
const input = document.querySelector("input");
const log = document.getElementById("values");

input.addEventListener("beforeinput", updateValue);

function updateValue(e) {
  log.textContent = e.target.value;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/beforeinput_event)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/beforeinput_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/beforeinput_event)

## See also

- Related event: [input](Web-API-Element-input_event--250b05ab6d.md)

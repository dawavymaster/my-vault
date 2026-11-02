---
title: 'MDN — Element: input event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/input_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d382a0e5e9490978abf197cccc80117b46607a8680284fd543c4383031c56adb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 464
---

# MDN — Element: input event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: beforeinput event](Web-API-Element-beforeinput_event--12027d4ebf.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLElement: change event](Web-API-HTMLElement-change_event--3e16bb6ca6.md) · [HTMLInputElement: invalid event](Web-API-HTMLInputElement-invalid_event--fb00159f38.md) · [InputEvent](Web-API-InputEvent--bf02e803f9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/input_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/input_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/input_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Element.input_event`

## Reference text

The **`input`** event fires when the `value` of an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md), [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md), or [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element has been changed as a direct result of a user action (such as typing in a textbox or checking a checkbox).

The event also applies to elements with [contenteditable](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/contentEditable) enabled, and to any element when [designMode](https://developer.mozilla.org/en-US/docs/Web/API/Document/designMode) is turned on. In the case of `contenteditable` and `designMode`, the event target is the _editing host_. If these properties apply to multiple elements, the editing host is the nearest ancestor element whose parent isn't editable.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("input", (event) => { })

oninput = (event) => { }
```

## Event type

An [InputEvent](Web-API-InputEvent--bf02e803f9.md). Inherits from [UIEvent](Web-API-UIEvent--e4c2b9104f.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/input_event)

> [!NOTE]
> For [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) and [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) elements that accept text input (`type=text`, `type=tel`, etc.), the interface is [InputEvent](Web-API-InputEvent--bf02e803f9.md); for others, the interface is [Event](Web-API-Event--dafe6b375e.md).

## Description

For `<input>` elements with `type=checkbox` or `type=radio`, the `input` event should fire whenever a user toggles the control. However, historically this has not always been the case. Check compatibility, or use the [change](Web-API-HTMLElement-change_event--3e16bb6ca6.md) event instead for elements of these types.

For text controls, the `input` event is fired as the user edits the value. This is unlike the [change](Web-API-HTMLElement-change_event--3e16bb6ca6.md) event, which only fires when the value is committed, such as when the control loses focus.

For `<select>` elements displayed as listboxes (for example, `<select size="3">`), selecting options with the mouse can change the `value` while the mouse button is still held down. The `input` and `change` events are deferred until the mouse button is released, rather than firing for each intermediate selection. If the user drags to another option and back to the original selection before releasing the button, the selection changes during the drag may or may not be reported; the behavior diverges between browsers.

Generally, only user-initiated value changes, including autofill, are expected to fire `input`. Some changes to a control's value do not fire the `input` event at all, for example:

- Setting the value programmatically, such as by assigning to an element's `value` or a `<select>` element's `selectedIndex`.
- Changing a control's child elements in a way that changes its value, such as removing the selected `<option>` from a `<select>` element.
- Changing a control's attributes in a way that causes the browser to adjust its value, such as changing a range input's `min` or `max` so that its current value falls outside the new bounds.
- Resetting a form, which only fires a [reset](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/reset_event) event.
- The browser restoring saved form values during history navigation. Which controls have their values restored can differ between browsers.
- Chrome clearing unedited, autofilled username and password if the credentials are no longer available, such as when the user signed out of Chrome after autofilling.

## Examples

This example logs the value whenever you change the value of the [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element.

### HTML

```html
<input placeholder="Enter some text" name="name" />
<p id="values"></p>
```

### JavaScript

```js
const input = document.querySelector("input");
const log = document.getElementById("values");

input.addEventListener("input", updateValue);

function updateValue(e) {
  log.textContent = e.target.value;
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/input_event)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/input_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/input_event)

## See also

- Related events
  - [beforeinput](Web-API-Element-beforeinput_event--12027d4ebf.md)
  - [change](Web-API-HTMLElement-change_event--3e16bb6ca6.md)
  - [invalid](Web-API-HTMLInputElement-invalid_event--fb00159f38.md)

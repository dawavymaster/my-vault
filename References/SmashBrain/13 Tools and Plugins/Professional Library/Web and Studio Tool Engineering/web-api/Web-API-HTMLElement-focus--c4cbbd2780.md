---
title: 'MDN — HTMLElement: focus() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/focus
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b3097b6af38332c3b0d83d6ac463635cc4b97f4dde2ed0ea1c50bb34c6ca815d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 608
---

# MDN — HTMLElement: focus() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: activeElement property](Web-API-Document-activeElement--321982e57d.md) · [`tabindex` HTML global attribute](../web-html/Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/focus) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/focus/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/focus/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLElement.focus`

## Reference text

The **`HTMLElement.focus()`** method sets focus on the specified element, if it can be focused.
The focused element is the element that will receive keyboard and similar events by default.

By default the browser will scroll the element into view after focusing it, and it may also provide visible indication of the focused element (typically by displaying a "focus ring" around the element).
Parameter options are provided to disable the default scrolling and force visible indication on elements.

## Syntax

```js-nolint
focus()
focus(options)
```

### Parameters

- `options` *[optional]*
  - : An optional object for controlling aspects of the focusing process.
    This object may contain the following properties:
    - `preventScroll` *[optional]*
      - : A boolean value indicating whether or not the browser should scroll the document to bring the newly-focused element into view.
        A value of `false` for `preventScroll` (the default) means that the browser will scroll the element into view after focusing it.
        If `preventScroll` is set to `true`, no scrolling will occur.
    - `focusVisible` *[optional]* *[experimental]*
      - : A boolean value that should be set to `true` to force, or `false` to prevent visible indication that the element is focused.
        If the property is not specified, a browser will provide visible indication if it determines that this would improve accessibility for users.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

### Focus on a text field

This example uses a button to set the focus on a text field.

#### HTML

```html
<input id="myTextField" value="Text field." />
<button id="focusButton">Click to set focus on the text field</button>
```

#### JavaScript

The code below adds an event handler to set the focus on the text field when the button is pressed.
Note that most browsers will automatically add visible indication (a "focus ring") for a focused text field, so the code does not set `focusVisible` to `true`.

```js
document.getElementById("focusButton").addEventListener("click", () => {
  document.getElementById("myTextField").focus();
});
```

#### Result

Select the button to set focus on the text field.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/focus)

### Focus on a button

This example demonstrates how you can set the focus on a button element.

#### HTML

First we define three buttons.
Both the middle and right button will set focus on the left-most button.
The right-most button will also specify `focusVisible`.

```html
<button id="myButton">Button</button>
<button id="focusButton">Click to set focus on "Button"</button>
<button id="focusButtonVisibleIndication">
  Click to set focus and focusVisible on "Button"
</button>
```

#### JavaScript

The code below sets up handlers for click events on the middle and right buttons.

```js
document.getElementById("focusButton").addEventListener("click", () => {
  document.getElementById("myButton").focus();
});

document
  .getElementById("focusButtonVisibleIndication")
  .addEventListener("click", () => {
    document.getElementById("myButton").focus({ focusVisible: true });
  });
```

#### Result

Select either the middle button or right-most button to set focus on the left-most button.

Browsers do not usually show visible focus indication on button elements when focus is set programmatically, so the effect of selecting the middle button may not be obvious.
However provided the `focusVisible` option is supported on your browser, you should see focus changing on the left-most button when the right-most button is selected.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/focus)

### Focus with and without scrolling

This example shows the effect of setting focus with the option [`preventScroll`](#preventscroll) set `true` and `false` (the default).

#### HTML

The HTML defines two buttons that will be used to set the focus of a third button that is off-screen

```html
<button id="focus_scroll">Click to set focus on off-screen button</button>
<button id="focus_no_scroll">
  Click to set focus on offscreen button without scrolling
</button>

<div id="container">
  <button id="myButton">Button</button>
</div>
```

```css hidden
#myButton {
  margin-top: 500px; /* Push the button off-screen */
}
```

#### JavaScript

This code sets a click event handler on the first and second buttons to set the focus on the last button.
Note that the first handler doesn't specify the `preventScroll` option so scrolling to the focused element will be enabled.

```js
document.getElementById("focus_scroll").addEventListener("click", () => {
  document.getElementById("myButton").focus(); // default: {preventScroll:false}
});

document.getElementById("focus_no_scroll").addEventListener("click", () => {
  document.getElementById("myButton").focus({ preventScroll: true });
});
```

#### Result

Select the first button to set focus and scroll to the off-screen button.
Selecting the second button set's the focus, but scrolling is disabled.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/focus)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/focus)

## Notes

- If you call `HTMLElement.focus()` from a mousedown event handler, you must call `event.preventDefault()` to keep the focus from leaving the `HTMLElement`
- Behavior of the focus in relation to different HTML features like [`tabindex`](../web-html/Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md) or [shadow dom](https://developer.mozilla.org/en-US/docs/Glossary/shadow%20tree), which previously remained under-specified, were updated in October 2019.
  See the [WHATWG blog](https://blog.whatwg.org/focusing-on-focus) for more information.

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/focus)

## See also

- [HTMLElement.blur](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/blur) to remove the focus from an element.
- [document.activeElement](Web-API-Document-activeElement--321982e57d.md) to know which is the currently focused element.

---
title: 'MDN — HTMLInputElement: showPicker() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/showPicker
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 67b048466c5b829dfdee7aa467f6e00db382a5100d2b4ef7a9dc3d45bc1fedd0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 455
---

# MDN — HTMLInputElement: showPicker() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) · [HTMLSelectElement: showPicker() method](Web-API-HTMLSelectElement-showPicker--3c520de46a.md) · [`autocomplete` HTML attribute](../web-html/Web-HTML-Reference-Attributes-autocomplete--34152da029.md) · [`<datalist>` HTML data list element](../web-html/Web-HTML-Reference-Elements-datalist--1a5abb7417.md) · [`<input>` HTML input element](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/showPicker) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/showpicker/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/showpicker/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLInputElement.showPicker`

## Reference text

The **`HTMLInputElement.showPicker()`** method displays the browser picker for an `input` element.

This is the same picker that would normally be displayed when the element is selected, but can be triggered from a button press or other user interaction.

Commonly browsers implement it for inputs of these types: `"date"`, `"month"`, `"week"`, `"time"`, `"datetime-local"`, `"color"`, or `"file"`.
It can also be prepopulated with items from a [datalist](../web-html/Web-HTML-Reference-Elements-datalist--1a5abb7417.md) element or [`autocomplete`](../web-html/Web-HTML-Reference-Attributes-autocomplete--34152da029.md) attribute.

More generally, this method should ideally display the picker for any input element on the platform that has a picker.

## Syntax

```js-nolint
showPicker()
```

### Parameters

None.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the element is not mutable, meaning that the user cannot modify it and/or that it cannot be automatically prefilled.
- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if not explicitly triggered by a user action such as a touch gesture or mouse click (the picker requires [Transient activation](https://developer.mozilla.org/en-US/docs/Glossary/Transient%20activation)).
- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if called in a cross-origin iframe, except for file and color pickers (exempt for historical reasons).

## Security

[Transient user activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md) is required. The user has to interact with the page or a UI element in order for this feature to work.

## Examples

### Feature Detection

The code below shows how to check if `showPicker()` is supported:

```js
if ("showPicker" in HTMLInputElement.prototype) {
  // showPicker() is supported.
}
```

### Normal input pickers

This example shows how this feature can be used for `color` and `file` input pickers.

> [!NOTE]
> Pickers for `date`, `datetime-local`, `month`, `time`, `week` are launched in the same way.
> They cannot be shown here because live examples run in a cross-origin frame, and would cause a [`SecurityError`](#securityerror)

#### HTML

```html
<p>
  <input type="color" />
  <button id="color">Show the color picker</button>
</p>

<p>
  <input type="file" />
  <button id="file">Show the file picker</button>
</p>
```

#### JavaScript

The code simply gets the previous element of the selected button and calls `showPicker()` on it.

```js
document.querySelectorAll("button").forEach((button) => {
  button.addEventListener("click", (event) => {
    const input = event.srcElement.previousElementSibling;
    try {
      input.showPicker();
    } catch (error) {
      console.log(error);
    }
  });
});
```

#### Result

Click the button next to each input type to show its picker.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/showPicker)

### showPicker() for a datalist input

`showPicker()` can launch the picker for a list of options defined in a [`<datalist>`](../web-html/Web-HTML-Reference-Elements-datalist--1a5abb7417.md).

First we define a `<datalist>` in HTML consisting of a number of internet browsers, an input of type `text` that uses it, and a button.

```html
<datalist id="browsers">
  <option value="Chrome"></option>
  <option value="Firefox"></option>
  <option value="Opera"></option>
  <option value="Safari"></option>
  <option value="Microsoft Edge"></option>
</datalist>

<input type="text" list="browsers" />
<button>Select browser</button>
```

The code below adds an event listener that calls `showPicker()` when the button is clicked.

```js
const button = document.querySelector("button");
const browserInput = document.querySelector("input");

button.addEventListener("click", () => {
  try {
    browserInput.showPicker();
  } catch (error) {
    // Fall back to another picker mechanism
  }
});
```

As for the other pickers, we can't show this code running as a live example because it runs in a cross-origin frame, and would cause a [`SecurityError`](#securityerror).

### showPicker() for autocomplete

`showPicker()` can launch a picker for an [`autocomplete`](../web-html/Web-HTML-Reference-Attributes-autocomplete--34152da029.md) input.

Here we define an input that takes an autocomplete option of "name".

```html
<input autocomplete="name" /> <button>Show autocomplete options</button>
```

The code below shows the picker for the input when the button is clicked.

```js
const button = document.querySelector("button");
const browserInput = document.querySelector("input");

button.addEventListener("click", () => {
  try {
    browserInput.showPicker();
  } catch (error) {
    // Fall back to another picker mechanism
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/showPicker)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/showPicker)

## See also

- [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)
- [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md)
- [HTMLSelectElement.showPicker()](Web-API-HTMLSelectElement-showPicker--3c520de46a.md)
- [datalist](../web-html/Web-HTML-Reference-Elements-datalist--1a5abb7417.md)
- [`autocomplete`](../web-html/Web-HTML-Reference-Attributes-autocomplete--34152da029.md)

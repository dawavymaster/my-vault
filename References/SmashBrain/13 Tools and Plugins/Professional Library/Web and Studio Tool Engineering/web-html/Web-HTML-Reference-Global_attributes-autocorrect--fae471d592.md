---
title: MDN — `autocorrect` HTML global attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/autocorrect
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9735f16c24dcedf5ba6f7d66e869267380d4240cb298407002475474dc7274fd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 613
---

# MDN — `autocorrect` HTML global attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [`<button>` HTML button element](Web-HTML-Reference-Elements-button--7f37a65258.md) · [`<fieldset>` HTML field set element](Web-HTML-Reference-Elements-fieldset--ca0fd56182.md) · [`<form>` HTML form element](Web-HTML-Reference-Elements-form--e617bd7006.md) · [`<input>` HTML input element](Web-HTML-Reference-Elements-input--468e218f3a.md) · [`<input type="email">` HTML attribute value](Web-HTML-Reference-Elements-input-email--fecb80ac4a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/autocorrect) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/autocorrect/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/autocorrect/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `html.global_attributes.autocorrect`

## Reference text

The **`autocorrect`** [global attribute](Web-HTML-Reference-Global_attributes--780384c16d.md) is an [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) attribute that controls whether autocorrection of editable text is enabled for spelling and/or punctuation errors.

The specific autocorrection behavior, including which words are substituted, depends on the user agent and the services provided by the underlying device.
For example, on macOS a user agent might rely on [registered replacement text and punctuation](https://support.apple.com/en-vn/guide/mac-help/mh35735/mac).
Other devices and browsers may use a different approach.

Autocorrection is relevant to editable text elements:

- [input](Web-HTML-Reference-Elements-input--468e218f3a.md) elements, except for [`password`](Web-HTML-Reference-Elements-input-password--27217395f4.md), [`email`](Web-HTML-Reference-Elements-input-email--fecb80ac4a.md), and [`url`](Web-HTML-Reference-Elements-input-url--05e02f204a.md), which do not support autocorrection.
- [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) elements.
- Any element that has the [`contenteditable`](Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) attribute set.

Editable elements have auto-correction enabled by default, except for within a [form](Web-HTML-Reference-Elements-form--e617bd7006.md) element, where the default value may be inherited from the form.
Explicitly setting the attribute overrides the default.

## Value

Possible values are:

- `on` or `""` (the empty string)
  - : Enable automatic correction of spelling and punctuation errors.

- `off`
  - : Disable automatic correction of editable text.

The [input](Web-HTML-Reference-Elements-input--468e218f3a.md) element types that don't support auto-correction always have the `off` state: [`password`](Web-HTML-Reference-Elements-input-password--27217395f4.md), [`email`](Web-HTML-Reference-Elements-input-email--fecb80ac4a.md) and [`url`](Web-HTML-Reference-Elements-input-url--05e02f204a.md).

For all other editable elements, setting any other value than those listed above is always treated as `on`.
The default value for elements that are not nested inside a `<form>` is `on`.

When nested in a `<form>`, the following elements inherit their default value of `autocorrect` from the form if it has been set: [button](Web-HTML-Reference-Elements-button--7f37a65258.md), [fieldset](Web-HTML-Reference-Elements-fieldset--ca0fd56182.md), [input](Web-HTML-Reference-Elements-input--468e218f3a.md), [output](Web-HTML-Reference-Elements-output--98bf6df187.md), [select](Web-HTML-Reference-Elements-select--5496a62684.md), and [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md).

## Examples

### Basic example

This example demonstrates basic `autocorrect` attribute usage.

#### HTML

We include two text `<input>` elements with different values for their `autocorrect` attributes:

```html
<label for="vegetable">A vegetable: </label>
<input id="vegetable" name="vegetable" type="text" autocorrect="on" />

<label for="fruit">A fruit: </label>
<input id="fruit" name="fruit" type="text" autocorrect="off" />
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/autocorrect)

Enter invalid text into the fruit and vegetable text entry boxes above.
If auto-correction is supported on your browser, and there is an appropriate substitution provided by the underlying device, a typo in a vegetable name input should be auto-corrected.
Typos should not be corrected in the fruit name field.

### Enabling and disabling autocorrection

This example shows how you can enable and disable autocorrection using the `autocorrect` attribute.

#### HTML

The HTML markup defines a [button](Web-HTML-Reference-Elements-button--7f37a65258.md), a "name" [input](Web-HTML-Reference-Elements-input--468e218f3a.md) element of [`type="text"`](Web-HTML-Reference-Elements-input-text--c1b113d6dd.md), a "bio" [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element, and two [label](Web-HTML-Reference-Elements-label--70bed8b2b6.md) elements.

The "username" element has `autocorrect="off"` set because auto-correcting a name would be annoying!
The bio does not specify a value for `autocorrect`, which means that it is enabled (we could have set any value other than `off`).

```html
<button id="reset">Reset</button>
<label for="username">Name: </label>
<input id="username" name="username" type="text" autocorrect="off" />
<label for="bio">Biography: </label>
<textarea id="bio" name="bio"></textarea>
```

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  height: 75px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}

button,
input,
textarea {
  display: block;
}
```

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

#### JavaScript

The code checks whether the `autocorrect` is supported by checking if it is present on the prototype.
If it is not present this fact is logged.
If it is present then the value of the `autocorrect` property for each of the text-entry elements is logged.

A click handler is added for the button, which allows you to reset the entered text and the log.

```js
const resetButton = document.querySelector("#reset");
const userNameElement = document.querySelector("#username");
const bioElement = document.querySelector("#bio");

if (!("autocorrect" in HTMLElement.prototype)) {
  log("autocorrect not supported");
} else {
  log(`userNameElement.autocorrect: ${userNameElement.autocorrect}`);
  log(`bioElement.autocorrect: ${bioElement.autocorrect}`);
}

resetButton.addEventListener("click", (e) => {
  userNameElement.value = "";
  bioElement.value = "";
});
```

#### Results

If auto-correction is supported by your browser, the log area below the "Biography" and "Name" inputs should show that it is enabled for "Biography" inputs but not "Name" inputs.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/autocorrect)

Enter invalid text into the name and biography text entry boxes.
If the device has a substitute for the entered word, this will be used to autocorrect text in the "Biography" input (only).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/autocorrect)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/autocorrect)

## See also

- All [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).
- [`spellcheck`](Web-HTML-Reference-Global_attributes-spellcheck--d42e0e4764.md).

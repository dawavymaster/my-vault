---
title: MDN — `:indeterminate` CSS pseudo-class
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:indeterminate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 48d108f9e980081afd1853e452af7874a81cc48d665c1b82953417e512d7a5ee
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 233
---

# MDN — `:indeterminate` CSS pseudo-class

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Web forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md) · [Styling web forms](../learn_web_development/Learn_web_development-Extensions-Forms-Styling_web_forms--8ecc4ebd0f.md) · [HTMLInputElement](../web-api/Web-API-HTMLInputElement--598ee3757d.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`:checked` CSS pseudo-class](Web-CSS-Reference-Selectors--checked--8db3775ace.md) · [Pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:indeterminate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_indeterminate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_indeterminate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-class`
- browser-compat: `css.selectors.indeterminate`

## Reference text

The **`:indeterminate`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-class](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) represents any form element whose state is indeterminate, such as checkboxes that have been set to an [`indeterminate`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/indeterminate) state with JavaScript, radio buttons which are members of a group in which all radio buttons are unchecked, and [progress](../web-html/Web-HTML-Reference-Elements-progress--49b10a16ad.md) elements with no `value` attribute.

```css
/* Selects any <input> whose state is indeterminate */
input:indeterminate {
  background: lime;
}
```

Elements targeted by this selector are:

- [`<input type="checkbox">`](../web-html/Web-HTML-Reference-Elements-input-checkbox--64e2970395.md) elements with the [`indeterminate`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/indeterminate) property set to `true`.
- [`<input type="radio">`](../web-html/Web-HTML-Reference-Elements-input-radio--0b301d254c.md) elements with the same `name` value and none of them `checked`.
- [progress](../web-html/Web-HTML-Reference-Elements-progress--49b10a16ad.md) elements with no `value`, placing them in an indeterminate state.

## Syntax

```css
:indeterminate {
  /* ... */
}
```

## Examples

### Checkbox & radio button

This example applies special styles to the labels associated with indeterminate form fields.

#### HTML

```html
<fieldset>
  <legend>Checkbox</legend>
  <div>
    <input type="checkbox" id="checkbox" />
    <label for="checkbox">This checkbox label starts out lime.</label>
  </div>
</fieldset>

<fieldset>
  <legend>Radio</legend>
  <div>
    <input type="radio" id="radio1" name="radioButton" value="val1" />
    <label for="radio1">First radio label starts out lime.</label>
  </div>
  <div>
    <input type="radio" id="radio2" name="radioButton" value="val2" />
    <label for="radio2">Second radio label also starts out lime.</label>
  </div>
</fieldset>
```

#### CSS

```css
input:indeterminate + label {
  background: lime;
}
```

```css hidden
fieldset {
  padding: 1em 0.75em;
}

fieldset:first-of-type {
  margin-bottom: 1.5rem;
}

fieldset:not(:first-of-type) > div:not(:last-child) {
  margin-bottom: 0.5rem;
}
```

#### JavaScript

```js
const inputs = document.getElementsByTagName("input");

for (const input of inputs) {
  input.indeterminate = true;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:indeterminate)

### Progress bar

#### HTML

```html
<progress></progress>
```

#### CSS

```css
progress {
  margin: 4px;
}

progress:indeterminate {
  width: 80vw;
  height: 20px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:indeterminate)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:indeterminate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:indeterminate)

## See also

- [Web forms — Working with user data](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md)
- [Styling web forms](../learn_web_development/Learn_web_development-Extensions-Forms-Styling_web_forms--8ecc4ebd0f.md)
- The [`<input type="checkbox">`](../web-html/Web-HTML-Reference-Elements-input-checkbox--64e2970395.md) element's [`indeterminate`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/indeterminate) property
- [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) and the [HTMLInputElement](../web-api/Web-API-HTMLInputElement--598ee3757d.md) interface which implements it.
- The [:checked](Web-CSS-Reference-Selectors--checked--8db3775ace.md) CSS selector lets you style checkboxes based on whether they're checked or not

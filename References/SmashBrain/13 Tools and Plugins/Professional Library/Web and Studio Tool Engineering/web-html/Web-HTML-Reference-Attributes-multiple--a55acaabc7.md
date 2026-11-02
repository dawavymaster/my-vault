---
title: MDN — `multiple` HTML attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/multiple
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0b3630ff072c272a7e45b43701d678c1441a6fe7be7e438362a43917ad0c6235
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 905
---

# MDN — `multiple` HTML attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Sending form data](../learn_web_development/Learn_web_development-Extensions-Forms-Sending_and_retrieving_for--f8e2ab5b61.md) · [URLSearchParams](../web-api/Web-API-URLSearchParams--796a7aa970.md) · [`:invalid` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) · [`required` HTML attribute](Web-HTML-Reference-Attributes-required--f011ed4fd1.md) · [`<datalist>` HTML data list element](Web-HTML-Reference-Elements-datalist--1a5abb7417.md) · [`<form>` HTML form element](Web-HTML-Reference-Elements-form--e617bd7006.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/multiple) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/multiple/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/multiple/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `['html.elements.input.multiple', 'html.elements.select.multiple']`

## Reference text

The Boolean **`multiple`** attribute, if set, means the form control accepts one or more values. The attribute is valid for the [email](Web-HTML-Reference-Elements-input-email--fecb80ac4a.md) and [file](Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md) input types and the [select](Web-HTML-Reference-Elements-select--5496a62684.md). The manner by which the user opts for multiple values depends on the form control.

[MDN InteractiveExample — HTML Demo: multiple](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/multiple)

```html interactive-example
<label for="recipients">Where should we send the receipt?</label>
<input id="recipients" name="recipients" type="email" multiple />

<label for="shakes">Which shakes would you like to order?</label>
<select id="shakes" name="shakes" multiple>
  <option>Vanilla Shake</option>
  <option>Strawberry Shake</option>
  <option>Chocolate Shake</option>
</select>

<label for="payment">How would you like to pay?</label>
<select id="payment" name="payment">
  <option>Credit card</option>
  <option>Bank Transfer</option>
</select>
```

```css interactive-example
label {
  display: block;
  margin-top: 1em;
}

input,
select {
  width: 100%;
}

input:invalid {
  background-color: lightpink;
}
```

## Overview

Depending on the type, the form control may have a different appearance if the `multiple` attribute is set. For the file input type, the native messaging the browser provides differs. In Firefox, the file input reads "No files selected" when the attribute is present and "No file selected" when it is not. Most browsers display a scrolling list box for a [select](Web-HTML-Reference-Elements-select--5496a62684.md) control with the `multiple` attribute set and a single line dropdown when the attribute is omitted. The [email](Web-HTML-Reference-Elements-input-email--fecb80ac4a.md) input displays the same whether or not the `multiple` attribute is included, but will match the [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) pseudo-class if more than one comma-separated email address is included if the attribute is not present.

When `multiple` is set on the [email](Web-HTML-Reference-Elements-input-email--fecb80ac4a.md) input type, the user can include zero (if not also [`required`](Web-HTML-Reference-Attributes-required--f011ed4fd1.md)), one or more comma-separated email addresses.

```html
<input type="email" multiple name="emails" id="emails" />
```

If and only if the `multiple` attribute is specified, the value can be a list of properly-formed comma-separated email addresses. Any trailing and leading whitespace is removed from each address in the list.

When `multiple` is set on the [file](Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md) input type, the user can select one or more files. The user can choose multiple files from the file picker in any way that their chosen platform allows (e.g., by holding down <kbd>Shift</kbd> or <kbd>Control</kbd>, and then clicking).

```html
<input type="file" multiple name="uploads" id="uploads" />
```

When the attribute is omitted, the user can only select a single file per `<input>`.

The `multiple` attribute on the [select](Web-HTML-Reference-Elements-select--5496a62684.md) element represents a control for selecting zero or more options from the list of options. Otherwise, the [select](Web-HTML-Reference-Elements-select--5496a62684.md) element represents a control for selecting a single [option](Web-HTML-Reference-Elements-option--fc17878b99.md) from the list of options.

```html
<select multiple name="dwarfs" id="dwarfs">
  <option>Grumpy</option>
  <option>Happy</option>
  <option>Sleepy</option>
  <option>Bashful</option>
  <option>Sneezy</option>
  <option>Dopey</option>
  <option>Doc</option>
</select>
```

When `multiple` is specified, most browsers will show a scrolling list box instead of a single line dropdown.

Multiple selected options are submitted using the [URLSearchParams](../web-api/Web-API-URLSearchParams--796a7aa970.md) array convention, i.e., `name=value1&name=value2`.

## Accessibility concerns

Provide instructions to help users understand how to complete the form and use individual form controls. Indicate any required and optional input, data formats, and other relevant information. When using the `multiple` attribute, inform the user that multiple values are allowed and provide directions on how to provide multiple values, such as "separate email addresses with a comma."

Setting `size="1"` on a multiple select (i.e., `<select multiple size="1">`) renders a drop-down that lets users select multiple options. Some browsers don't expand the option list when the control is active, displaying multiple options in a menu list the height of a single-line box. This harms usability. When including a multiple-select, inform users they can select more than one option, even when multiple options are displayed.

## Examples

### email input

```html
<label for="emails">Who do you want to email?</label>
<input
  type="email"
  multiple
  name="emails"
  id="emails"
  list="dwarf-emails"
  required
  size="64" />

<datalist id="dwarf-emails">
  <option value="grumpy@woodworkers.com">Grumpy</option>
  <option value="happy@woodworkers.com">Happy</option>
  <option value="sleepy@woodworkers.com">Sleepy</option>
  <option value="bashful@woodworkers.com">Bashful</option>
  <option value="sneezy@woodworkers.com">Sneezy</option>
  <option value="dopey@woodworkers.com">Dopey</option>
  <option value="doc@woodworkers.com">Doc</option>
</datalist>
```

```css hidden
input:invalid {
  border: red solid 3px;
}
```

If and only if the `multiple` attribute is specified, the value can be a list of properly-formed comma-separated email addresses. Any trailing and leading whitespace is removed from each address in the list. If the [`required`](Web-HTML-Reference-Attributes-required--f011ed4fd1.md) attribute is present, at least one email address is required.

Some browsers support the appearance of the [`list`](Web-HTML-Reference-Elements-input--468e218f3a.md) of options from the associated [datalist](Web-HTML-Reference-Elements-datalist--1a5abb7417.md) for subsequent email addresses when `multiple` is present. Others do not.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/multiple)

### file input

When `multiple` is set on the [file](Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md) input type, the user can select one or more files:

```html
<p>
  <label for="uploads"> Choose the images you want to upload: </label>
  <input
    type="file"
    id="uploads"
    name="uploads"
    accept=".jpg, .jpeg, .png, .svg, .gif"
    multiple />
</p>
<p>
  <label for="text">Pick a text file to upload: </label>
  <input type="file" id="text" name="text" accept=".txt" />
</p>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/multiple)

Note the difference in appearance between the example with `multiple` set and the other `file` input without.

If these inputs are included in a form submitted using [`method="get"`](Web-HTML-Reference-Elements-form--e617bd7006.md), each selected file's name is added to URL parameters as `?uploads=img1.jpg&uploads=img2.svg`. To submit the files as multipart form data, use `method="post"` and `enctype="multipart/form-data"`. See the [form](Web-HTML-Reference-Elements-form--e617bd7006.md) element and [sending form data](../learn_web_development/Learn_web_development-Extensions-Forms-Sending_and_retrieving_for--f8e2ab5b61.md) for more information.

### select

The `multiple` attribute on the [select](Web-HTML-Reference-Elements-select--5496a62684.md) element represents a control for selecting zero or more options from the list of options. Otherwise, the [select](Web-HTML-Reference-Elements-select--5496a62684.md) element represents a control for selecting a single [option](Web-HTML-Reference-Elements-option--fc17878b99.md) from the list of options. The control generally has a different appearance based on the presence of the multiple attribute, with most browsers displaying a scrolling list box instead of a single line dropdown when the attribute is present.

```html
<p>
  <label for="dwarfs">Select the dwarf woodsman you like:</label>
  <select multiple name="dwarfs" id="dwarfs">
    <option>grumpy@woodworkers.com</option>
    <option>happy@woodworkers.com</option>
    <option>sleepy@woodworkers.com</option>
    <option>bashful@woodworkers.com</option>
    <option>sneezy@woodworkers.com</option>
    <option>dopey@woodworkers.com</option>
    <option>doc@woodworkers.com</option>
  </select>
</p>
<p>
  <label for="favoriteOnly">Select your favorite:</label>
  <select name="favoriteOnly" id="favoriteOnly">
    <option>grumpy@woodworkers.com</option>
    <option>happy@woodworkers.com</option>
    <option>sleepy@woodworkers.com</option>
    <option>bashful@woodworkers.com</option>
    <option>sneezy@woodworkers.com</option>
    <option>dopey@woodworkers.com</option>
    <option>doc@woodworkers.com</option>
  </select>
</p>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/multiple)

Note the difference in appearance between the two form controls.

```css
/* uncomment this CSS to make the multiple the same height as the single */

/*
select[multiple] {
  height: 1.5em;
  vertical-align: top;
}
select[multiple]:focus,
select[multiple]:active {
  height: auto;
}
*/
```

There are a few ways to select multiple options in a `<select>` element with a `multiple` attribute. Depending on the operating system, mouse users can hold the <kbd>Ctrl</kbd>, <kbd>Command</kbd>, or <kbd>Shift</kbd> keys and then click multiple options to select/deselect them. Keyboard users can select multiple contiguous items by focusing on the `<select>` element, selecting an item at the top or bottom of the range they want to select using the <kbd>Up</kbd> and <kbd>Down</kbd> cursor keys to go up and down the options. The selection of non-contiguous is not as well-supported: items should be able to be selected and deselected by pressing <kbd>Space</kbd>, but support varies between browsers.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/multiple)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/multiple)

## See also

- [input](Web-HTML-Reference-Elements-input--468e218f3a.md)
- [select](Web-HTML-Reference-Elements-select--5496a62684.md)
- [Allowing multiple email addresses](Web-HTML-Reference-Elements-input-email--fecb80ac4a.md)

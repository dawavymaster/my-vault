---
title: 'MDN — HTMLOptionElement: Option() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionElement/Option
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 27b9922493aa91b8ccbde4db86c8a88dfe3d993852d353b247200bccbf8df3ee
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 204
---

# MDN — HTMLOptionElement: Option() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLOptionElement](Web-API-HTMLOptionElement--4ba0b7c600.md) · [`<option>` HTML option element](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) · [`<select>` HTML select element](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionElement/Option) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmloptionelement/option/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmloptionelement/option/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.HTMLOptionElement.Option`

## Reference text

The **`Option()`** constructor creates a new
[HTMLOptionElement](Web-API-HTMLOptionElement--4ba0b7c600.md).

## Syntax

```js-nolint
new Option()
new Option(text)
new Option(text, value)
new Option(text, value, defaultSelected)
new Option(text, value, defaultSelected, selected)
```

### Parameters

- `text` *[optional]*
  - : A string representing the content of the element, i.e., the
    displayed text. If this is not specified, a default value of "" (empty string) is
    used.
- `value` *[optional]*
  - : A string representing the value of the
    [HTMLOptionElement](Web-API-HTMLOptionElement--4ba0b7c600.md), i.e., the value attribute of the equivalent
    [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md). If this is not specified, the value of text is used as the
    value, e.g., for the associated [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element's value when the form
    is submitted to the server.
- `defaultSelected` *[optional]*
  - : A value of either `true` or `false` that sets the [`selected`](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md)
    attribute value, i.e., so that this [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) will be the default value
    selected in the [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element when the page is first loaded. If
    this is not specified, a default value of false is used. Note that a value of true
    does not set the option to selected if it is not already selected.
- `selected` *[optional]*
  - : A value of either `true` or `false` that sets the option's selected state; the default is false
    (not selected). If omitted, even if the defaultSelected argument is true, the option
    is not selected.

## Examples

### Just add new options

```js
/* assuming we have the following HTML
<select id='s'>

</select>
*/

const s = document.getElementById("s");
const options = [Four, Five, Six];

options.forEach((element, key) => {
  s[key] = new Option(element, key);
});
```

### Append options with different parameters

```html
<select id="s"></select>
```

```js
const s = document.getElementById("s");
const options = ["zero", "one", "two"];

options.forEach((element, key) => {
  if (element === "zero") {
    s[key] = new Option(element, s.options.length, false, false);
  }
  if (element === "one") {
    s[key] = new Option(element, s.options.length, true, false); // Will add the "selected" attribute
  }
  if (element === "two") {
    s[key] = new Option(element, s.options.length, false, true); // Will actually be selected in the view
  }
});
```

Result:

```html
<select id="s">
  <option value="0">zero</option>
  <option value="1" selected>one</option>
  <option value="2">two</option>
  <!-- User will see two as 'selected' -->
</select>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionElement/Option)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionElement/Option)

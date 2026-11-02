---
title: 'MDN — HTMLElement: autocapitalize property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/autocapitalize
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1e571f6a8706e6b26cb640948cbf2148440998a38f90b157b2fe2d5401f5d495
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 232
---

# MDN — HTMLElement: autocapitalize property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [`<input>` HTML input element](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) · [`<textarea>` HTML textarea element](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) · [`autocapitalize` HTML global attribute](../web-html/Web-HTML-Reference-Global_attributes-autocapitalize--e7be1c530e.md) · [`contenteditable` HTML global attribute](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/autocapitalize) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/autocapitalize/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/autocapitalize/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLElement.autocapitalize`

## Reference text

The **`autocapitalize`** property of the [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface represents the element's capitalization behavior for user input. It is available on all HTML elements, though it doesn't affect all of them, including:

- [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) and [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) elements.
- Any element with [`contenteditable`](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) set on it.

`autocapitalize` doesn't affect behavior when typing on a physical keyboard. It affects the behavior of other input mechanisms such as virtual keyboards on mobile devices and voice input. This can assist users by making data entry quicker and easier, for example by automatically capitalizing the first letter of each sentence.

It reflects the value of the [`autocapitalize`](../web-html/Web-HTML-Reference-Global_attributes-autocapitalize--e7be1c530e.md) HTML global attribute.

## Value

A string that represents the element's capitalization behavior for user input. Valid values are as follows:

- `none` or `off`
  - : No autocapitalization should be applied, that is, all letters should default to lowercase.
- `sentences` or `on`
  - : The first letter of each sentence should default to a capital letter; all other letters should default to lowercase.
- `words`
  - : The first letter of each word should default to a capital letter; all other letters should default to lowercase.
- `characters`
  - : All letters should default to uppercase.

## Examples

The following example shows how to control capitalization behavior for user input via script:

```html
<div>Current capitalization behavior is: <span id="ac-label"></span></div>
<div id="ac-element" contenteditable="true" autocapitalize="default">
  input here
</div>
<select id="ac-controller" type="checkbox" checked>
  <option value="default">default</option>
  <option value="none">none</option>
  <option value="sentences">sentences</option>
  <option value="words">words</option>
  <option value="characters">characters</option></select
>Select the capitalization behavior
```

```js
const label = document.getElementById("ac-label");
const element = document.getElementById("ac-element");
const controller = document.getElementById("ac-controller");

controller.addEventListener("input", (e) => {
  const behavior = e.target.value;
  label.textContent = behavior;
  element.autocapitalize = behavior;
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/autocapitalize)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/autocapitalize)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/autocapitalize)

## See also

- [`autocapitalize`](../web-html/Web-HTML-Reference-Global_attributes-autocapitalize--e7be1c530e.md) HTML global attribute

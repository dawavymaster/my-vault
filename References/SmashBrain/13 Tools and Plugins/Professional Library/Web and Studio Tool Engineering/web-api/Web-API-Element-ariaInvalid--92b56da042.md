---
title: 'MDN — Element: ariaInvalid property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaInvalid
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 96cfa49bc3833ca71d69b7f258cb072729dbdeb78f300b3056a0dc33bba85470
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 341
---

# MDN — Element: ariaInvalid property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: ariaErrorMessageElements property](Web-API-Element-ariaErrorMessageElements--13b795ead9.md) · [ARIA: aria-errormessage attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-errormessage--f73e8c1eda.md) · [ARIA: aria-invalid attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-invalid--077202b8e7.md) · [ARIA: aria-required attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-required--0c20288172.md) · [ARIA: application role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-application_role--5ff7d5b83b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaInvalid) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/ariainvalid/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/ariainvalid/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Element.ariaInvalid`

## Reference text

The **`ariaInvalid`** property of the [Element](Web-API-Element--269bf6482f.md) interface reflects the value of the [`aria-invalid`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-invalid--077202b8e7.md) attribute. Relevant for the [`application`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-application_role--5ff7d5b83b.md), [`checkbox`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-checkbox_role--e91c323527.md), [`combobox`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md), [`gridcell`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md), [`listbox`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md), [`radiogroup`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-radiogroup_role--bfd82541fa.md), [`slider`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-slider_role--cf5304adf0.md), [`spinbutton`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-spinbutton_role--f1e1c4dd5c.md), [`textbox`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md), and [`tree`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-tree_role--3049698292.md) roles, it indicates to the accessibility API whether the entered value does not conform to the format expected by the application.

If the attribute is not present, or is set to the empty string, assistive technology will treat the value as if it were set to `false`. If the attribute is present but set to a value other than `false`, `grammar`, `spelling` or the empty string (`""`), assistive technology treats the value as `true`. The property reflects the attribute value as set, not as handled by assistive technology.

## Value

A string with one of the following values:

- `"true"`
  - : The element is invalid.
- `"false"` (default)
  - : The element is not in an invalid state.
- `"grammar"`
  - : The element is in an invalid state because grammatical error was detected.
- `"spelling"`
  - : The element is in an invalid state because spelling error was detected.

## Examples

In this example the [`aria-invalid`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-invalid--077202b8e7.md) attribute on the element with an ID of `quote` is omitted, returning `null` and treated as `false`. Using `ariaInvalid` we update the value to `grammar` (because there are two errors).

```html
<div id="quote" role="textbox" contenteditable>you are your best thing..</div>
```

```html hidden
<hr />
<pre id="log"></pre>
```

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

```js
const el = document.getElementById("quote");
log(`Initial value: ${el.ariaInvalid}`);
el.ariaInvalid = "grammar";
log(`Updated value: ${el.ariaInvalid}`);
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaInvalid)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaInvalid)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaInvalid)

## See also

- [Element.ariaRequired](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaRequired)
- [`aria-required`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-required--0c20288172.md)
- [`aria-errormessage`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-errormessage--f73e8c1eda.md)
- [Element.ariaErrorMessageElements](Web-API-Element-ariaErrorMessageElements--13b795ead9.md)

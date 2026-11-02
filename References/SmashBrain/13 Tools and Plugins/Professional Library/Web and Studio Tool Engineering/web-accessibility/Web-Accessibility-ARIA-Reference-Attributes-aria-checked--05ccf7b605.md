---
title: 'MDN — ARIA: aria-checked attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-checked
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8da88279b61b64ad1a55eb6964c684cc10ba2a720a3490d1998bb52f0b2dd72c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 458
---

# MDN — ARIA: aria-checked attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [Element: ariaChecked property](../web-api/Web-API-Element-ariaChecked--24b866a9e2.md) · [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) · [ElementInternals: ariaChecked property](../web-api/Web-API-ElementInternals-ariaChecked--782d7b05d0.md) · [ARIA: aria-pressed attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-pressed--61ad4942c4.md) · [ARIA: aria-selected attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-checked) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-checked/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-checked/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `['https://w3c.github.io/aria/#aria-checked', 'https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/examples/checkbox/']`

## Reference text

The `aria-checked` attribute indicates the current "checked" state of checkboxes, radio buttons, and other widgets.

> [!NOTE]
> Where possible use an HTML [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element with `type="checkbox"` and `type="radio"` as these have built-in semantics and do not require ARIA attributes.

## Description

The `aria-checked` attribute indicates whether the element is checked (`true`), unchecked (`false`), or if the checked status is indeterminate (`mixed`), meaning it is neither checked nor unchecked. The `mixed` value is supported by the tri-state input roles of [`checkbox`](Web-Accessibility-ARIA-Reference-Roles-checkbox_role--e91c323527.md) and [`menuitemcheckbox`](Web-Accessibility-ARIA-Reference-Roles-menuitemcheckbox_role--07e2a85613.md).

The `mixed` value is not supported on [`radio`](Web-Accessibility-ARIA-Reference-Roles-radio_role--8452827f81.md), [`menuitemradio`](Web-Accessibility-ARIA-Reference-Roles-menuitemradio_role--40aea6c813.md), or [`switch`](Web-Accessibility-ARIA-Reference-Roles-switch_role--8c06bf9bc3.md) and elements that inherits from these. The value will be false if `mixed` is set when not supported.

```html
<span
  role="checkbox"
  id="checkBoxInput"
  aria-checked="false"
  tabindex="0"
  aria-labelledby="chk15-label"></span>
<label id="chk15-label">Subscribe to the newsletter</label>
```

The `tabindex` attribute is required to enable focus. JavaScript is required to toggle the `aria-checked` state. And, if this checkbox is part of a submittable form, more JavaScript is required to set a name and a value.

The above could have been written as:

```html
<input type="checkbox" id="chk15-label" name="Subscribe" />
<label for="chk15-label">Subscribe to the newsletter</label>
```

By using the [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element with `type="checkbox"` instead of ARIA, there is no need for any JavaScript.

## Values

- false
  - : The element supports being checked but is not currently checked.
- true
  - : The element is checked.
- mixed
  - : for [`checkbox`](Web-Accessibility-ARIA-Reference-Roles-checkbox_role--e91c323527.md) and [`menuitemcheckbox`](Web-Accessibility-ARIA-Reference-Roles-menuitemcheckbox_role--07e2a85613.md) only, equivalent to `indeterminate`, indicating a mixed mode value of neither checked nor unchecked.
- undefined (default)
  - : The element does not support being checked.

## Associated roles

Used in roles:

- [`checkbox`](Web-Accessibility-ARIA-Reference-Roles-checkbox_role--e91c323527.md)
- [`menuitemcheckbox`](Web-Accessibility-ARIA-Reference-Roles-menuitemcheckbox_role--07e2a85613.md)
- [`menuitemradio`](Web-Accessibility-ARIA-Reference-Roles-menuitemradio_role--40aea6c813.md)
- [`option`](Web-Accessibility-ARIA-Reference-Roles-option_role--069252ed5b.md)
- [`radio`](Web-Accessibility-ARIA-Reference-Roles-radio_role--8452827f81.md)
- [`switch`](Web-Accessibility-ARIA-Reference-Roles-switch_role--8c06bf9bc3.md)

## Associated interfaces

- [Element.ariaChecked](../web-api/Web-API-Element-ariaChecked--24b866a9e2.md)
  - : The [`ariaChecked`](../web-api/Web-API-Element-ariaChecked--24b866a9e2.md) property, part of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface, reflects the value of the `aria-checked` attribute.
- [ElementInternals.ariaChecked](../web-api/Web-API-ElementInternals-ariaChecked--782d7b05d0.md)
  - : The [`ariaChecked`](../web-api/Web-API-ElementInternals-ariaChecked--782d7b05d0.md) property, part of the [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) interface, reflects the value of the `aria-checked` attribute.

```js
myHTMLElement.ariaChecked = true;
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-checked)

## See also

- [`<input type="checkbox">`](../web-html/Web-HTML-Reference-Elements-input-checkbox--64e2970395.md)
- [`<input type="radio">`](../web-html/Web-HTML-Reference-Elements-input-radio--0b301d254c.md)
- [`aria-pressed`](Web-Accessibility-ARIA-Reference-Attributes-aria-pressed--61ad4942c4.md)
- [`aria-selected`](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md)
- [Two state checkbox example](https://www.w3.org/WAI/ARIA/apg/example-index/checkbox/checkbox.html) - w3.org
- [Mix-state checkbox example](https://www.w3.org/WAI/ARIA/apg/example-index/checkbox/checkbox-mixed.html) - w3.org

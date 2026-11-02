---
title: 'MDN — Element: ariaChecked property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaChecked
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a3fa82af306393c2dee17be1b917529cf1120ab6df21ec2ea312ee87235b79c4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 163
---

# MDN — Element: ariaChecked property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](Web-API-Element--269bf6482f.md) · [ARIA: aria-checked attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-checked--05ccf7b605.md) · [ARIA: checkbox role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-checkbox_role--e91c323527.md) · [`<input>` HTML input element](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaChecked) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/ariachecked/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/ariachecked/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Element.ariaChecked`

## Reference text

The **`ariaChecked`** property of the [Element](Web-API-Element--269bf6482f.md) interface reflects the value of the [`aria-checked`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-checked--05ccf7b605.md) attribute, which indicates the current "checked" state of checkboxes, radio buttons, and other widgets that have a checked state.

> [!NOTE]
> Where possible use an HTML [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element with `type="checkbox"` as this element has built-in semantics and does not require ARIA attributes.

## Value

A string with one of the following values:

- `"true"`
  - : The element is checked.
- `"mixed"`
  - : Indicates a mixed mode value for a tri-state checkbox or menuitemcheckbox.
- `"false"`
  - : The element supports being checked but is not currently checked.
- `"undefined"`
  - : The element does not support being checked.

## Examples

In this example the `aria-checked` attribute on the element with an ID of `checkBoxInput` is set to "false" indicating that this input is currently unchecked. Using `ariaChecked` we update the value to "true".

```html
<span
  role="checkbox"
  id="checkBoxInput"
  aria-checked="false"
  tabindex="0"
  aria-labelledby="chk1-label">
</span>
<label id="chk1-label">Remember my preferences</label>
```

```js
let el = document.getElementById("checkBoxInput");
console.log(el.ariaChecked); // "false"
el.ariaChecked = "true";
console.log(el.ariaChecked); // "true"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaChecked)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaChecked)

## See also

- [ARIA: checkbox role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-checkbox_role--e91c323527.md)

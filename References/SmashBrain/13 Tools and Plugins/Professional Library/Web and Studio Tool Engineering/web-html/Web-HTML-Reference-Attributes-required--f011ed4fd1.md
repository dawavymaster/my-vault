---
title: MDN — `required` HTML attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/required
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b3698441bf8ed0b2c38c7658dc1274be593cf1c784cef767f8c074e47f767cdc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 481
---

# MDN — `required` HTML attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Boolean attribute (HTML)](../glossary/Glossary-Boolean-HTML--f99b777725.md) · [ValidityState: valueMissing property](../web-api/Web-API-ValidityState-valueMissing--3b9c8bfbd9.md) · [ARIA: aria-required attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-required--0c20288172.md) · [`:invalid` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) · [`:optional` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--optional--ff5fa96fbc.md) · [`:required` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--required--e7e4df0149.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/required) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/required/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/required/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `['html.elements.input.required', 'html.elements.select.required', 'html.elements.textarea.required']`

## Reference text

The [Boolean](../glossary/Glossary-Boolean-HTML--f99b777725.md) **`required`** attribute, if present, indicates that the user must specify a value for the input before the owning form can be submitted.

The `required` attribute is supported by `{{HTMLElement("input/text","text")}}`, `{{HTMLElement("input/search","search")}}`, `{{HTMLElement("input/url","url")}}`, `{{HTMLElement("input/tel","tel")}}`, `{{HTMLElement("input/email","email")}}`, `{{HTMLElement("input/password","password")}}`, `{{HTMLElement("input/date","date")}}`, `{{HTMLElement("input/month","month")}}`, `{{HTMLElement("input/week","week")}}`, `{{HTMLElement("input/time","time")}}`, `{{HTMLElement("input/datetime-local","datetime-local")}}`, `{{HTMLElement("input/number","number")}}`, `{{HTMLElement("input/checkbox","checkbox")}}`, `{{HTMLElement("input/radio","radio")}}`, `{{HTMLElement("input/file","file")}}`, [input](Web-HTML-Reference-Elements-input--468e218f3a.md) types along with the [select](Web-HTML-Reference-Elements-select--5496a62684.md) and [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) form control elements. If present on any of these input types and elements, the [:required](../web-css/Web-CSS-Reference-Selectors--required--e7e4df0149.md) pseudo class will match. If the attribute is not included, the [:optional](../web-css/Web-CSS-Reference-Selectors--optional--ff5fa96fbc.md) pseudo class will match.

The attribute is not supported on, or relevant to, [range](Web-HTML-Reference-Elements-input-range--60f4d792b3.md) and [color](Web-HTML-Reference-Elements-input-color--1d5881e49e.md) input types, as both have default values. Type `color` defaults to `#000000`. Type `range` defaults to the midpoint between `min` and `max` — with `min` and `max` defaulting to 0 and 100 respectively in most browsers if not declared. `required` is also not supported on the [hidden](Web-HTML-Reference-Elements-input-hidden--c1a2e13ecb.md) input type — users cannot be expected to fill out a hidden form field. Finally, `required` is not supported on any button input types, including [image](Web-HTML-Reference-Elements-input-image--550bb35701.md).

In the case of a same named group of [radio](Web-HTML-Reference-Elements-input-radio--0b301d254c.md) buttons, if a single radio button in the group has the `required` attribute, a radio button in that group must be checked, although it doesn't have to be the one on which the attribute is applied. To improve code maintenance, it is recommended to either include the `required` attribute in every same-named radio button in the group, or else in none.

In the case of a same named group of [checkbox](Web-HTML-Reference-Elements-input-checkbox--64e2970395.md) input types, only the checkboxes with the `required` attribute are required.

> [!NOTE]
> Setting [`aria-required="true"`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-required--0c20288172.md) tells a screen reader that an element (any element) is required, but has no bearing on the optionality of the element.

## Description

### Attribute interactions

Because a read-only field cannot be changed, `required` does not have any effect on inputs with the [`readonly`](Web-HTML-Reference-Attributes-readonly--0590d48c6e.md) attribute also specified.

### Usability

When including the `required` attribute, provide a visible indication near the control informing the user that the [input](Web-HTML-Reference-Elements-input--468e218f3a.md), [select](Web-HTML-Reference-Elements-select--5496a62684.md) or [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) is required. In addition, target required form controls with the [:required](../web-css/Web-CSS-Reference-Selectors--required--e7e4df0149.md) pseudo-class, styling them in a way to indicate they are required. This improves usability for sighted users. Assistive technology should inform the user that the form control is mandatory based on the required attribute, but adding `aria-required="true"` doesn't hurt, in case the browser / screen reader combination does not support `required` yet.

### Constraint validation

If the element is required and the element's value is the empty string, then the element is suffering from [valueMissing](../web-api/Web-API-ValidityState-valueMissing--3b9c8bfbd9.md) and the element will match the [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) pseudo class.

## Accessibility concerns

Provide an indication to users informing them the form control is required. Ensure the messaging is multi-faceted, such as through text, color, markings, and attribute, so that all users understand the requirements whether they have color blindness, cognitive differences, or are using a screen reader.

## Example

### HTML

```html
<form>
  <div class="group">
    <input type="text" />
    <label>Normal</label>
  </div>
  <div class="group">
    <input type="text" required />
    <label>Required</label>
  </div>
  <input type="submit" />
</form>
```

```js hidden
document.querySelector("form").addEventListener("submit", (event) => {
  event.preventDefault();
});
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/required)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/required)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/required)

## See also

- [validityState.valueMissing](../web-api/Web-API-ValidityState-valueMissing--3b9c8bfbd9.md)
- [:required](../web-css/Web-CSS-Reference-Selectors--required--e7e4df0149.md) and [:optional](../web-css/Web-CSS-Reference-Selectors--optional--ff5fa96fbc.md)
- [input](Web-HTML-Reference-Elements-input--468e218f3a.md)
- [select](Web-HTML-Reference-Elements-select--5496a62684.md)

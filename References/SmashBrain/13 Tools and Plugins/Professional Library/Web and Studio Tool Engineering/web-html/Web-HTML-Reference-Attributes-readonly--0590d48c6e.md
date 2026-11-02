---
title: MDN — `readonly` HTML attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/readonly
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f766cac79caa33fec6514a5e510db2c2fe177398c191d62608f8ef6116b28154
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 262
---

# MDN — `readonly` HTML attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`:read-only` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--read-only--5adfe63738.md) · [`:read-write` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--read-write--29cfbadbdf.md) · [`disabled` HTML attribute](Web-HTML-Reference-Attributes-disabled--91db9ec82b.md) · [`required` HTML attribute](Web-HTML-Reference-Attributes-required--f011ed4fd1.md) · [`<button>` HTML button element](Web-HTML-Reference-Elements-button--7f37a65258.md) · [`<input>` HTML input element](Web-HTML-Reference-Elements-input--468e218f3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/readonly) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/readonly/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/readonly/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `['html.elements.input.readonly', 'html.elements.textarea.readonly']`

## Reference text

The Boolean **`readonly`** attribute, when present, makes the element not mutable, meaning the user cannot edit the control.

[MDN InteractiveExample — HTML Demo: readonly](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/readonly)

```html interactive-example
<label for="firstName">First Name:</label>
<input id="firstName" name="firstName" type="text" value="Adam" />

<label for="age">Age:</label>
<input id="age" name="age" type="number" value="42" readonly />

<label for="hobbies">Hobbies:</label>
<textarea id="hobbies" name="hobbies" readonly>Baseball</textarea>
```

```css interactive-example
label {
  display: block;
  margin-top: 1em;
}

input:read-only,
textarea:read-only {
  background-color: silver;
}
```

## Overview

If the `readonly` attribute is specified on an input element, because the user cannot edit the input, the element does not participate in constraint validation.

The `readonly` attribute is supported by textual form controls, including:

- [input](Web-HTML-Reference-Elements-input--468e218f3a.md) elements of type:
  - `{{HTMLElement("input/text","text")}}`
  - `{{HTMLElement("input/search","search")}}`
  - `{{HTMLElement("input/tel","tel")}}`
  - `{{HTMLElement("input/url","url")}}`
  - `{{HTMLElement("input/email","email")}}`
  - `{{HTMLElement("input/password","password")}}`
  - `{{HTMLElement("input/date","date")}}`
  - `{{HTMLElement("input/month","month")}}`
  - `{{HTMLElement("input/week","week")}}`
  - `{{HTMLElement("input/time","time")}}`
  - `{{HTMLElement("input/datetime-local","datetime-local")}}`
  - `{{HTMLElement("input/number","number")}}`
- [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)

The attribute is not relevant to all other elements, including [select](Web-HTML-Reference-Elements-select--5496a62684.md) and [button](Web-HTML-Reference-Elements-button--7f37a65258.md). It also does not apply to non-textual input elements, including:

- `{{HTMLElement("input/hidden","hidden")}}`
- `{{HTMLElement("input/range","range")}}`
- `{{HTMLElement("input/color","color")}}`
- `{{HTMLElement("input/checkbox","checkbox")}}`
- `{{HTMLElement("input/radio","radio")}}`
- `{{HTMLElement("input/file","file")}}`
- `{{HTMLElement("input/submit","submit")}}`
- `{{HTMLElement("input/image","image")}}`
- `{{HTMLElement("input/reset","reset")}}`
- `{{HTMLElement("input/button","button")}}`

Inputs that support the `readonly` attribute but don't have the attribute set match the [:read-write](../web-css/Web-CSS-Reference-Selectors--read-write--29cfbadbdf.md) pseudo-class. All other elements match the [:read-only](../web-css/Web-CSS-Reference-Selectors--read-only--5adfe63738.md) pseudo-class.

### Attribute interactions

The difference between [`disabled`](Web-HTML-Reference-Attributes-disabled--91db9ec82b.md) and `readonly` is that read-only controls can still function and are still focusable, whereas disabled controls cannot receive focus and are not submitted with the form and generally do not function as controls until they are enabled.

Because a read-only field cannot have its value changed by a user interaction, [`required`](Web-HTML-Reference-Attributes-required--f011ed4fd1.md) does not have any effect on inputs with the `readonly` attribute also specified.

The only way to modify dynamically the value of the readonly attribute is through a script.

> [!NOTE]
> The `required` attribute is not permitted on inputs with the `readonly` attribute specified.

### Usability

Browsers display the `readonly` attribute.

### Constraint validation

If the element is read-only, then the element's value cannot be updated by the user, and does not participate in constraint validation.

## Example

### HTML

```html
<div class="group">
  <input type="text" value="Some value" readonly id="text" />
  <label for="text">Text box</label>
</div>
<div class="group">
  <input type="date" value="2020-01-01" readonly id="date" />
  <label for="date">Date</label>
</div>
<div class="group">
  <input type="email" value="Some value" readonly id="email" />
  <label for="email">Email</label>
</div>
<div class="group">
  <input type="password" value="Some value" readonly id="pwd" />
  <label for="pwd">Password</label>
</div>
<div class="group">
  <textarea readonly id="ta">Some value</textarea>
  <label for="ta">Message</label>
</div>
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/readonly)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/readonly)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/readonly)

## See also

- [:read-only](../web-css/Web-CSS-Reference-Selectors--read-only--5adfe63738.md) and [:read-write](../web-css/Web-CSS-Reference-Selectors--read-write--29cfbadbdf.md)
- [input](Web-HTML-Reference-Elements-input--468e218f3a.md)
- [select](Web-HTML-Reference-Elements-select--5496a62684.md)

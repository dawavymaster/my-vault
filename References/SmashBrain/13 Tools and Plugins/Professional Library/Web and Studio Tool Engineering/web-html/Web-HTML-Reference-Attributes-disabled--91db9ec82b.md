---
title: MDN — `disabled` HTML attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/disabled
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 56dbdc102d84824fa4cc25b5641c5868631eec08b0db461b68067fcf1a4cae30
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 616
---

# MDN — `disabled` HTML attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`autocomplete` HTML attribute](Web-HTML-Reference-Attributes-autocomplete--34152da029.md) · [`pattern` HTML attribute](Web-HTML-Reference-Attributes-pattern--3d919a1cda.md) · [`readonly` HTML attribute](Web-HTML-Reference-Attributes-readonly--0590d48c6e.md) · [`required` HTML attribute](Web-HTML-Reference-Attributes-required--f011ed4fd1.md) · [`<button>` HTML button element](Web-HTML-Reference-Elements-button--7f37a65258.md) · [`<fieldset>` HTML field set element](Web-HTML-Reference-Elements-fieldset--ca0fd56182.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/disabled) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/disabled/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/disabled/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `['html.elements.button.disabled', 'html.elements.fieldset.disabled', 'html.elements.input.disabled', 'html.elements.optgroup.disabled', 'html.elements.option.disabled', 'html.elements.select.disabled', 'html.elements.textarea.disabled']`

## Reference text

The Boolean **`disabled`** attribute, when present, makes the element not mutable, focusable, or even submitted with the form. The user can neither edit nor focus on the control, nor its form control descendants.

[MDN InteractiveExample — HTML Demo: disabled](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/disabled)

```html interactive-example
<form>
  <label for="name">Name:</label>
  <input id="name" name="name" type="text" />

  <label for="emp">Employed:</label>
  <select id="emp" name="emp" disabled>
    <option>No</option>
    <option>Yes</option>
  </select>

  <label for="empDate">Employment Date:</label>
  <input id="empDate" name="empDate" type="date" disabled />

  <label for="resume">Resume:</label>
  <input id="resume" name="resume" type="file" />
</form>
```

```css interactive-example
label {
  display: block;
  margin-top: 1em;
}

*:disabled {
  background-color: dimgrey;
  color: linen;
  opacity: 1;
}
```

## Overview

If the `disabled` attribute is specified on a form control, the element and its form control descendants do not participate in constraint validation. Often browsers gray out such controls and it won't receive any browsing events, like mouse clicks or focus-related ones.

The `disabled` attribute is supported by [button](Web-HTML-Reference-Elements-button--7f37a65258.md), [fieldset](Web-HTML-Reference-Elements-fieldset--ca0fd56182.md), [optgroup](Web-HTML-Reference-Elements-optgroup--e7688841d8.md), [option](Web-HTML-Reference-Elements-option--fc17878b99.md), [select](Web-HTML-Reference-Elements-select--5496a62684.md), [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) and [input](Web-HTML-Reference-Elements-input--468e218f3a.md).

This Boolean disabled attribute indicates that the user cannot interact with the control or its descendant controls. If this attribute is not specified, the control inherits its setting from the containing element, for example `fieldset`; if there is no containing element with the `disabled` attribute set, and the control itself does not have the attribute, then the control is enabled. If declared on an [optgroup](Web-HTML-Reference-Elements-optgroup--e7688841d8.md), the select is still interactive (unless otherwise disabled), but none of the items in the option group are selectable.

> [!NOTE]
> If a [fieldset](Web-HTML-Reference-Elements-fieldset--ca0fd56182.md) is disabled, the descendant form controls are all disabled, with the exception of form controls within the [legend](Web-HTML-Reference-Elements-legend--d0798a6b1c.md).

When a supporting element has the `disabled` attribute applied, the [:disabled](https://developer.mozilla.org/en-US/docs/Web/CSS/:disabled) pseudo-class also applies to it. Conversely, elements that support the `disabled` attribute but don't have the attribute set match the [:enabled](https://developer.mozilla.org/en-US/docs/Web/CSS/:enabled) pseudo-class.

This Boolean attribute prevents the user from interacting with the button. If this attribute isn't set, the button can still be disabled from a containing element, for example [fieldset](Web-HTML-Reference-Elements-fieldset--ca0fd56182.md); if there is no containing element with the `disabled` attribute set, then the button is enabled.

Firefox will, unlike other browsers, persist the dynamic disabled state of a [button](Web-HTML-Reference-Elements-button--7f37a65258.md) across page loads. Use the [`autocomplete`](Web-HTML-Reference-Attributes-autocomplete--34152da029.md) attribute to control this feature.

### Attribute interactions

The difference between `disabled` and [`readonly`](Web-HTML-Reference-Attributes-readonly--0590d48c6e.md) is that read-only controls can still function and are still focusable, whereas disabled controls cannot receive focus and are not submitted with the form and generally do not function as controls until they are enabled.

Because a disabled field cannot have its value changed, [`required`](Web-HTML-Reference-Attributes-required--f011ed4fd1.md) does not have any effect on inputs with the `disabled` attribute also specified. Additionally, since the elements become immutable, most other attributes, such as [`pattern`](Web-HTML-Reference-Attributes-pattern--3d919a1cda.md), have no effect, until the control is enabled.

> [!NOTE]
> The `required` attribute is not permitted on inputs with the `disabled` attribute specified.

### Usability

Browsers display disabled form controls grayed as disabled form controls are immutable, won't receive focus or any browsing events, like mouse clicks or focus-related ones, and aren't submitted with the form.

If present on a supporting elements, the [:disabled](https://developer.mozilla.org/en-US/docs/Web/CSS/:disabled) pseudo class will match. If the attribute is not included, the [:enabled](https://developer.mozilla.org/en-US/docs/Web/CSS/:enabled) pseudo class will match. If the element doesn't support the disabled attribute, the attribute will have no effect, including not leading to being matched by the `:disabled` and `:enabled` pseudo classes.

### Constraint validation

If the element is `disabled`, then the element's value cannot receive focus and cannot be updated by the user, and does not participate in constraint validation.

## Examples

When form controls are disabled, many browsers will display them in a lighter, grayed-out color by default. Here are examples of a disabled checkbox, radio button, [option](Web-HTML-Reference-Elements-option--fc17878b99.md) and [optgroup](Web-HTML-Reference-Elements-optgroup--e7688841d8.md), as well as some form controls that are disabled via the disabled attribute set on the ancestor `{{ HTMLElement("fieldset")}}` element. The [option](Web-HTML-Reference-Elements-option--fc17878b99.md)s are disabled, but the [select](Web-HTML-Reference-Elements-select--5496a62684.md) itself is not. We could have disable the entire [select](Web-HTML-Reference-Elements-select--5496a62684.md) by adding the attribute to that element rather than its descendants.

```html
<fieldset>
  <legend>Checkboxes</legend>
  <p>
    <label>
      <input type="checkbox" name="ch-box" value="regular" /> Regular
    </label>
  </p>
  <p>
    <label>
      <input type="checkbox" name="ch-box" value="disabled" disabled /> disabled
    </label>
  </p>
</fieldset>

<fieldset>
  <legend>Radio buttons</legend>
  <p>
    <label> <input type="radio" name="radio" value="regular" /> Regular </label>
  </p>
  <p>
    <label>
      <input type="radio" name="radio" value="disabled" disabled /> disabled
    </label>
  </p>
</fieldset>

<p>
  <label
    >Select an option:
    <select>
      <optgroup label="Group 1">
        <option>Option 1.1</option>
      </optgroup>
      <optgroup label="Group 2">
        <option>Option 2.1</option>
        <option disabled>Option 2.2</option>
        <option>Option 2.3</option>
      </optgroup>
      <optgroup label="Group 3" disabled>
        <option>Disabled 3.1</option>
        <option>Disabled 3.2</option>
        <option>Disabled 3.3</option>
      </optgroup>
    </select>
  </label>
</p>

<fieldset disabled>
  <legend>Disabled fieldset</legend>
  <p>
    <label>
      Name: <input type="radio" name="radio" value="regular" /> Regular
    </label>
  </p>
  <p>
    <label>Number: <input type="number" /></label>
  </p>
</fieldset>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/disabled)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/disabled)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/disabled)

## See also

- [:disabled](https://developer.mozilla.org/en-US/docs/Web/CSS/:disabled) and [:enabled](https://developer.mozilla.org/en-US/docs/Web/CSS/:enabled)

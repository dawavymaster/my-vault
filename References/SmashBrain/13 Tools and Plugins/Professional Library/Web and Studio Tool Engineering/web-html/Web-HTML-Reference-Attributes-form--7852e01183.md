---
title: MDN — `form` HTML attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/form
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f149a5264f9781fb0cf25646e45babfedcb70f3e34e97c1bbba446ce07c0cf2b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 671
---

# MDN — `form` HTML attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLFormControlsCollection](../web-api/Web-API-HTMLFormControlsCollection--5bcae25e55.md) · [HTMLFormElement: elements property](../web-api/Web-API-HTMLFormElement-elements--332b002d7b.md) · [`<button>` HTML button element](Web-HTML-Reference-Elements-button--7f37a65258.md) · [`<fieldset>` HTML field set element](Web-HTML-Reference-Elements-fieldset--ca0fd56182.md) · [`<form>` HTML form element](Web-HTML-Reference-Elements-form--e617bd7006.md) · [`<input>` HTML input element](Web-HTML-Reference-Elements-input--468e218f3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/form) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/form/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/form/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `['html.elements.button.form', 'html.elements.fieldset.form', 'html.elements.input.form', 'html.elements.object.form', 'html.elements.output.form', 'html.elements.select.form', 'html.elements.textarea.form']`

## Reference text

The `form` HTML attribute associates a form-associated element with a [form](Web-HTML-Reference-Elements-form--e617bd7006.md) element within the same document. This attribute applies to the [button](Web-HTML-Reference-Elements-button--7f37a65258.md), [fieldset](Web-HTML-Reference-Elements-fieldset--ca0fd56182.md), [input](Web-HTML-Reference-Elements-input--468e218f3a.md), [object](Web-HTML-Reference-Elements-object--5b33bf4c84.md), [output](Web-HTML-Reference-Elements-output--98bf6df187.md), [select](Web-HTML-Reference-Elements-select--5496a62684.md), and [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) elements.

## Values

The `id` of the `<form>` element that the element should be associated with.

## Usage notes

By default, form controls are associated with their nearest ancestor [form](Web-HTML-Reference-Elements-form--e617bd7006.md) element, while form controls that are not nested within a `<form>` are not associated with any form. The `form` attribute enables overriding these default behaviors.

The `form` attribute of the [button](Web-HTML-Reference-Elements-button--7f37a65258.md), [fieldset](Web-HTML-Reference-Elements-fieldset--ca0fd56182.md), [input](Web-HTML-Reference-Elements-input--468e218f3a.md), [object](Web-HTML-Reference-Elements-object--5b33bf4c84.md), [output](Web-HTML-Reference-Elements-output--98bf6df187.md), [select](Web-HTML-Reference-Elements-select--5496a62684.md), and [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) elements allows you to specify an explicit form owner, enabling you to associate form controls located anywhere within a document with any `<form>` element located in the same document.

When a form is submitted, the names and values of the `<form>` element's associated controls are submitted, whether or not they are physically nested within that `<form>`, and even if they are nested in a different `<form>`.

A control's `form` attribute takes as its value the `id` of the `<form>` element you want to associate the control with. All other values set for the `form` attribute are ignored.

While setting the attribute value to the `id` of the nearest ancestor `<form>` isn't necessary, explicitly defining the association between a form control and its nearest ancestor form ensures the form control will not be disassociated from its form if scripts or malformed HTML result in that specific `<form>` not being the nearest form ancestor of the control.

### Associating with a non-ancestor form

The `form` attribute can be used to associate a form control nested in one `<form>` with another `<form>`.

In this code example, the username `<input>` is nested within the `internalForm`, but the `form` attribute disassociates the control from its ancestor form in which it is nested, and associates it with the `externalForm` instead:

```html
<form id="externalForm"></form>
<form id="internalForm">
  <label for="username">Username:</label>
  <input form="externalForm" type="text" name="username" id="username" />
</form>
```

In this case, the username will be submitted when the `externalForm` is submitted, while the `internalForm` has no associated form controls.

### Non-inheritance of the `form` attribute

The `form` attribute only associates the element on which it is set. The attribute behavior is not inherited. For example, when the `form` attribute is set on a `<fieldset>` element, it only associates the `<fieldset>`; it does **not** automatically associate the form controls nested within that `<fieldset>`.

In this example, the `<fieldset>` and `username` `<input>` are associated with the `exampleForm`, and included in the [HTMLFormControlsCollection](../web-api/Web-API-HTMLFormControlsCollection--5bcae25e55.md) of the [HTMLFormElement.elements](../web-api/Web-API-HTMLFormElement-elements--332b002d7b.md) property, but the `password` is not. Only the `username` will be included when the `exampleForm` is submitted:

```html
<form id="exampleForm"></form>

<fieldset form="exampleForm">
  <legend>Login information</legend>
  <label
    >Username: <input form="exampleForm" type="text" name="username"
  /></label>
  <label>Password: <input type="password" name="password" /></label>
</fieldset>
```

Each nested element needs its own `form` attribute or must be nested inside the form. You can check which elements are associated with a form via JavaScript, using [HTMLFormElement.elements](../web-api/Web-API-HTMLFormElement-elements--332b002d7b.md).

### Form submission

Including the `form` attribute does not mean the element will be submitted with the form. Only submittable elements, including `<button>`, `<input>`, `<select>`, and `<textarea>`, have their name and values submitted when their associated `<form>` is submitted.

In this case, even though the `<output>` is implicitly then explicitly associated with the `calcForm`, the `result` is not submitted along with `a` and `b` when `calcForm` is submitted. It is, however, part of the form's `HTMLFormControlsCollection`.

```html
<form id="calcForm">
  <label>First number: <input id="a" value="2" type="number" /></label>
  <label>Second number: <input id="b" value="3" type="number" /></label>
  <label>Sum: <output name="result" for="a b" form="calcForm">5</output></label>
</form>
```

## Examples

### Basic example

This example demonstrates how form-associated elements can be associated with a `<form>` element using the `form` attribute, even if they are not explicitly nested inside it. All of the form-associated elements shown in this example are associated with the `loginForm` either implicitly (by being directly nested inside the form), or explicitly via the `form` attribute. When the login form is submitted, the names and values of each submittable element will be included.

```html
<form id="loginForm">
  <label>Username: <input type="text" name="username" /></label>
</form>

<label
  >Password: <input form="loginForm" type="password" name="password"
/></label>
<label>
  Choose an option:
  <select form="loginForm" name="options">
    <option value="A">A</option>
    <option value="B">B</option>
  </select>
</label>
<label
  >Description:
  <textarea form="loginForm" rows="4" name="description">
Hello, World!</textarea>
</label>
<button form="loginForm" type="submit" name="submitLogin" value="Login">
  Submit
</button>
```

### Element associated with a different form

In this example, we have two `<form>` elements: `parentForm` and `targetForm`. The `<button>` inside `parentForm` has its `form` attribute set to `targetForm`, disassociating it from its nearest ancestor `parentForm`, while associating it with the `targetForm`. When the submit button is activated, it submits the `targetForm`, not its `parentForm` ancestor.

```html
<form id="targetForm">
  <input type="text" name="targetInput" />
</form>
<form id="parentForm">
  <button form="targetForm" type="submit" name="submitTarget" value="Target">
    Submit target form
  </button>
</form>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/form)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/form)

## See also

- [Overriding default form behaviors](Web-HTML-Reference-Elements-input-image--550bb35701.md)

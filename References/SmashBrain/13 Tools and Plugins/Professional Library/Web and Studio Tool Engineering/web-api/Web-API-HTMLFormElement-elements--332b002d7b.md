---
title: 'MDN — HTMLFormElement: elements property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/elements
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 07b2dc1775afc6ea6e8b8767c3a8e2cb1a570537f9a5bfa57d64be7795610882
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 417
---

# MDN — HTMLFormElement: elements property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: forms property](Web-API-Document-forms--e5a5a790e6.md) · [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) · [HTMLFormControlsCollection](Web-API-HTMLFormControlsCollection--5bcae25e55.md) · [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) · [`<button>` HTML button element](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) · [`<fieldset>` HTML field set element](../web-html/Web-HTML-Reference-Elements-fieldset--ca0fd56182.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/elements) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlformelement/elements/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlformelement/elements/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLFormElement.elements`

## Reference text

The **`elements`** property of the [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) interface returns an [HTMLFormControlsCollection](Web-API-HTMLFormControlsCollection--5bcae25e55.md) listing all the listed form controls associated with the [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) element.

You can access a particular form control in the returned collection by using either an index or the element's `name` or `id` attributes.

Prior to HTML 5, the returned object was an [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md), on which `HTMLFormControlsCollection` is based.

Independently, you can obtain just the number of associated form controls using the [length](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/length) property. You can get a list of all of the forms contained within a given document using the document's [forms](Web-API-Document-forms--e5a5a790e6.md) property.

## Value

An [HTMLFormControlsCollection](Web-API-HTMLFormControlsCollection--5bcae25e55.md) containing all non-image controls associated with the form.
This is a live collection; if form controls are associated with or disassociated from the form, this collection will update to reflect the change.

The form controls in the returned collection are in the same order in which they appear in the document by following a preorder, depth-first traversal of the tree.
This is called **tree order**.

Only the following form controls are returned:

- [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md)
- [fieldset](../web-html/Web-HTML-Reference-Elements-fieldset--ca0fd56182.md)
- [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) (with the exception that any whose [`type`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) is `"image"` are omitted for historical reasons)
- [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md)
- [output](../web-html/Web-HTML-Reference-Elements-output--98bf6df187.md)
- [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md)
- [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)
- [form-associated custom elements](https://html.spec.whatwg.org/multipage/custom-elements.html#form-associated-custom-element)

## Examples

### Quick syntax example

In this example, we see how to obtain the list of form controls as well as how to access its members by index and by name or ID.

```html
<form id="my-form">
  <label>
    Username:
    <input type="text" name="username" />
  </label>
  <label>
    Full name:
    <input type="text" name="full-name" />
  </label>
  <label>
    Password:
    <input type="password" name="password" />
  </label>
</form>
```

```js
const inputs = document.getElementById("my-form").elements;
const inputByIndex = inputs[0];
const inputByName = inputs["username"];
```

### Associated form controls

This example demonstrates how the [HTMLFormControlsCollection](Web-API-HTMLFormControlsCollection--5bcae25e55.md) contains the form controls associated with the form, rather than the controls physically nested in the `<form>`.

The first form is full, with four form controls: one [fieldset](../web-html/Web-HTML-Reference-Elements-fieldset--ca0fd56182.md) and three [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) elements. The [legend](../web-html/Web-HTML-Reference-Elements-legend--d0798a6b1c.md) and [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) elements are not listed form controls. The second form is sparse, with only one nested form control: a single [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) element. All the form controls in the full form are associated with the sparse form via their `form` attribute.

```html
<form id="fullForm">
  This form looks full, but it has no associated form controls
  <fieldset form="sparseForm">
    <legend>This is a legend</legend>
    <label>A form control: <input form="sparseForm" /></label>
    <label>Another form control: <input form="sparseForm" /></label>
    <label>Yet another form control: <input form="sparseForm" /></label>
  </fieldset>
</form>

<form id="sparseForm">
  <object data="lone-form-control.jpg">Lone form control</object>
</form>
```

We use the `elements` property to get the `HTMLFormControlsCollection` for each form.

```js
const sparse = document.getElementById("sparseForm").elements;
const full = document.getElementById("fullForm").elements;
```

The collection includes the form element's associated form controls, meaning all the [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md), [fieldset](../web-html/Web-HTML-Reference-Elements-fieldset--ca0fd56182.md), [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md), [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md), [output](../web-html/Web-HTML-Reference-Elements-output--98bf6df187.md), [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md), [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md), and form-associated custom elements associated with the form, even if those elements are nested in another form, or not nested in any form.

```js
console.log(`sparse form: ${sparse.length}`); // sparse form: 5
console.log(`full form: ${full.length}`); // full form: 0
```

The collection's form controls are in the same order in which they appear in the document.

```js
console.log(`first member: ${sparse[0].tagName}`); // first member: FIELDSET
console.log(`last member: ${sparse[sparse.length - 1].tagName}`); // last member: OBJECT
```

### Accessing form controls

This example gets the form's element list, then iterates over the list, looking for [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) elements of type [`"text"`](../web-html/Web-HTML-Reference-Elements-input-text--c1b113d6dd.md) so that some form of processing can be performed on them.

```js
const inputs = document.getElementById("my-form").elements;

// Iterate over the form controls
for (const input of inputs) {
  if (input.nodeName === "INPUT" && input.type === "text") {
    // Update text input
    input.value = input.value.toLocaleUpperCase();
  }
}
```

### Disabling form controls

```js
const inputs = document.getElementById("my-form").elements;

// Iterate over the form controls
for (const input of inputs) {
  // Disable all form controls
  input.setAttribute("disabled", "");
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/elements)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/elements)

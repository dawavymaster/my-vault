---
title: 'MDN — FormData: FormData() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FormData/FormData
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fa73141088c79d2868d85c1e5208f11062f146ebbce82061e37738a6eb14ab84
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 263
---

# MDN — FormData: FormData() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Submit button](../glossary/Glossary-Submit_button--ce9ed6e1c8.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [FormData](Web-API-FormData--8065b9d797.md) · [FormData: append() method](Web-API-FormData-append--d9f080dcad.md) · [Using FormData Objects](Web-API-XMLHttpRequest_API-Using_FormData_Objects--0ed3fab177.md) · [`<form>` HTML form element](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FormData/FormData) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/formdata/formdata/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/formdata/formdata/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.FormData.FormData`

## Reference text

*[worker availability: see upstream page]*

The **`FormData()`** constructor creates a new [FormData](Web-API-FormData--8065b9d797.md) object.

## Syntax

```js-nolint
new FormData()
new FormData(form)
new FormData(form, submitter)
```

### Parameters

- `form` *[optional]*
  - : An HTML [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) element — when specified, the [FormData](Web-API-FormData--8065b9d797.md) object will be populated with the `form`'s current keys/values using the name property of each element for the keys and their submitted value for the values. It will also encode file input content. A [formdata](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/formdata_event) event is fired on the form when the `FormData` object is created, allowing the form to modify the formdata if necessary.
- `submitter` *[optional]*
  - : A [submit button](https://developer.mozilla.org/en-US/docs/Glossary/submit%20button) that is a member of the `form`. If the `submitter` has a `name` attribute or is an `{{HtmlElement('input/image', '&lt;input type="image"&gt;')}}`, its data [will be included](../glossary/Glossary-Submit_button--ce9ed6e1c8.md) in the [FormData](Web-API-FormData--8065b9d797.md) object (e.g., `btnName=btnValue`).

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the specified `submitter` is not a [submit button](https://developer.mozilla.org/en-US/docs/Glossary/submit%20button).
- `NotFoundError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the specified `submitter` isn't a member of the `form`. The `submitter` must be either a
    descendant of the form element or must have a [`form`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)
    attribute referring to the form.

## Examples

### Creating an empty FormData

The following line creates an empty [FormData](Web-API-FormData--8065b9d797.md) object:

```js
const formData = new FormData();
```

You could add a key/value pair to this using [append()](Web-API-FormData-append--d9f080dcad.md):

```js
formData.append("username", "Chris");
```

### Prepopulating from an HTML form element

You can specify the optional `form` and `submitter` arguments when creating the `FormData` object, to prepopulate it with values from the specified form.

> [!NOTE]
> Only successful form controls are included in a FormData object, i.e., those with a name and not in a disabled state.

#### HTML

```html
<form id="form">
  <input type="text" name="text1" value="foo" />
  <input type="text" name="text2" value="bar" />
  <input type="text" name="text3" value="baz" />
  <input type="checkbox" name="check" checked disabled />
  <button name="intent" value="save">Save</button>
  <button name="intent" value="saveAsCopy">Save As Copy</button>
</form>

<output id="output"></output>
```

```css hidden
form {
  display: none;
}

output {
  display: block;
  white-space: pre-wrap;
}
```

#### JavaScript

```js
const form = document.getElementById("form");
const submitter = document.querySelector("button[value=save]");
const formData = new FormData(form, submitter);

const output = document.getElementById("output");

for (const [key, value] of formData) {
  output.textContent += `${key}: ${value}\n`;
}
```

#### Result

For brevity, the `<form>` element is hidden from view.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FormData/FormData)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FormData/FormData)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FormData/FormData)

## See also

- [Using FormData objects](Web-API-XMLHttpRequest_API-Using_FormData_Objects--0ed3fab177.md)
- [Form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md)
